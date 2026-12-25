// Serves the static site and:
//  - POST /api/feedback: the site's feedback form, emailed through Cloudflare Email Routing
//    (destination is the FEEDBACK_TO secret, not in this repo).
//  - Content pages (question pages in 26 languages, sitemaps, llms.txt) live in D1 table `pages`
//    and are served when no static asset matches. They are published with POST /api/_ingest
//    (header X-Ingest-Key = INGEST_KEY secret) by scripts/publish_pages.py, so thousands of pages
//    don't need an asset deploy.
//  - The Mac app's releases live on GitHub (github.com/screentimehistory/app/releases), not here.
//    /appcast.xml (the update feed the app reads, on every domain) is appcast.xml on the app repo's main branch;
//    /download/latest and every old /download/ScreenTimeHistory-*.dmg link send you to
//    the latest DMG; the landing page shows the latest version. Cached for five minutes.
//  - Visit counting for backlink attribution: each page view and download writes one row to
//    D1 (database "sth-visits", table visits): source (?ref= tag or referring host), path,
//    country, device. No cookies, no IP addresses. uah = 12 hex chars of SHA-256(User-Agent + country),
//    only to spot bursts from one client; the User-Agent itself is not stored.
//    device='bot': bot User-Agent, no Accept-Language (every real browser sends one) on a view or download,
//    a Referer with no path (forged; browsers always send at least "/"), a download from a client already tagged bot, 3+ hits from one
//    client in the same second (link previews), or 8+ referer-less views from one client within a
//    minute or 15+ within six hours (crawls), or 5+ different referer-less pages within a day and no click from one of our pages
//    (slow crawls that run JS); then that client's rows from the last day are re-tagged too.
//    js=1: the page's script called POST /api/_seen, so a real browser rendered it. Rotating-proxy
//    crawlers (a new IP and User-Agent per request, one page each) never do; count humans as js=1.
//    js is NULL on rows from before 2026-12-10, 0 until the beacon arrives.
//    kind='update': a DMG fetched by the app itself (no "Mozilla" in the User-Agent: Sparkle/CFNetwork),
//    so kind='download' counts people downloading from a browser.
import { EmailMessage } from "cloudflare:email";

// Sender must be on a zone with Email Routing on; rsemihkoca.com has it (only the inbox sees this address).
const FROM = "screentimehistory-feedback@rsemihkoca.com";
const KINDS = { feature: "Feature request", problem: "Problem", works: "Works on my Mac", other: "Feedback" };
const BOT = /bot|crawl|spider|slurp|facebookexternalhit|preview|fetch|curl|wget|python|httpclient|headless|lighthouse|monitor/i;
const OWN = /(^|\.)screentimehistory\.(com|rsemihkoca\.com)$/;

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === "/api/feedback") {
      const res = await feedback(request, env, url);
      ctx.waitUntil(track(env, request, url, "feedback", res.status));
      return res;
    }
    if (url.pathname === "/api/_ingest") return ingest(request, env);
    if (url.pathname === "/api/_seen") {
      // the body must be read before the response goes out
      if (request.method === "POST") { const body = await request.text().catch(() => ""); ctx.waitUntil(seen(env, request, body)); }
      return new Response(null, { status: 204 });
    }
    if (url.pathname === "/appcast.xml") return appcast(ctx);
    if (url.pathname === "/download/latest" || /^\/download\/ScreenTimeHistory-[\d.]+\.dmg$/.test(url.pathname)) {
      const rel = await latest(ctx);
      const res = Response.redirect(rel ? rel.dmg : RELEASES + "/latest", 302);
      if (request.method === "GET") ctx.waitUntil(track(env, request, url, "download", res.status));
      return res;
    }
    // D1 holds the current content pages, sitemaps and llms.txt; older copies may also sit in static assets, so D1 wins.
    let res = null;
    if ((request.method === "GET" || request.method === "HEAD") && !url.pathname.startsWith("/download/")) res = await fromD1(env, url, request);
    if (!res) res = await env.ASSETS.fetch(request);
    // the landing page and its translations (/ja/, /pt-br/ ...) name the latest version
    if (url.pathname === "/" || url.pathname === "/index.html" || /^\/[a-z]{2,3}(-[a-z]+)?\/$/.test(url.pathname)) res = await withVersion(res, ctx, env);
    else res = await withSize(res, ctx);
    const type = res.headers.get("Content-Type") || "";
    if (res.status === 200 && type.includes("text/html")) res = withSeen(res);
    if (request.method === "GET" && (type.includes("text/html") || url.pathname.startsWith("/download/"))) {
      ctx.waitUntil(track(env, request, url, url.pathname.startsWith("/download/") ? "download" : "view", res.status));
    }
    return res;
  },
};

const RELEASES = "https://github.com/screentimehistory/app/releases";

/// The update feed. Read from the app repo's main branch (raw.githubusercontent.com), so these reads don't add to the
/// release download counts the GitHub downloads badge shows; the latest release's appcast.xml asset is only a fallback
/// (releases no longer get one). Kept five minutes in the edge cache.
const APPCAST_SRC = "https://raw.githubusercontent.com/screentimehistory/app/main/appcast.xml";
async function latestAppcast(ctx) {
  const cache = caches.default;
  const key = new Request("https://screentimehistory.com/_latest/appcast.xml");
  const hit = await cache.match(key);
  if (hit) return hit.text();
  let body = null;
  for (const src of [APPCAST_SRC, RELEASES + "/latest/download/appcast.xml"]) {
    const res = await fetch(src, { headers: { "User-Agent": "screentimehistory.com" } }).catch(() => null);
    if (!res || !res.ok) continue;
    const text = await res.text();
    if (text.includes("<enclosure")) { body = text; break; }
  }
  if (!body) return null;
  ctx.waitUntil(cache.put(key, new Response(body, { headers: { "Cache-Control": "public, max-age=300" } })));
  return body;
}

async function latest(ctx) {
  const xml = await latestAppcast(ctx).catch(() => null);
  if (!xml) return null;
  const version = (xml.match(/<sparkle:shortVersionString>([^<]+)</) || [])[1];
  const dmg = (xml.match(/<enclosure[^>]*\surl="([^"]+)"/) || [])[1];
  const bytes = +((xml.match(/<enclosure[^>]*\slength="(\d+)"/) || [])[1] || 0);
  const size = bytes ? (bytes / 1e6).toFixed(1) + " MB" : "";
  return version && dmg ? { xml, version, dmg, size } : null;
}

async function appcast(ctx) {
  const rel = await latest(ctx);
  if (!rel) return new Response("Update feed unavailable, try again later.", { status: 503, headers: { "Retry-After": "600" } });
  return new Response(rel.xml, { headers: { "Content-Type": "application/xml; charset=utf-8", "Cache-Control": "public, max-age=300" } });
}

/// Total DMG downloads across the GitHub releases (what the landing page's count pill shows), kept an hour in the edge cache.
async function downloadsTotal(ctx) {
  const cache = caches.default;
  const key = new Request("https://screentimehistory.com/_latest/downloads");
  const hit = await cache.match(key);
  if (hit) return +(await hit.text()) || null;
  const res = await fetch("https://api.github.com/repos/screentimehistory/app/releases?per_page=100",
    { headers: { "User-Agent": "screentimehistory.com", "Accept": "application/vnd.github+json" } }).catch(() => null);
  if (!res || !res.ok) return null;
  const rels = await res.json().catch(() => null);
  if (!Array.isArray(rels)) return null;
  let n = 0;
  for (const r of rels) for (const a of r.assets || []) if (/\.dmg$/.test(a.name)) n += a.download_count || 0;
  if (!n) return null;
  ctx.waitUntil(cache.put(key, new Response(String(n), { headers: { "Cache-Control": "public, max-age=3600" } })));
  return n;
}

/// Mac downloads by country from the visit log (bots left out): the top ten, each with today's (UTC) count, plus the
/// day's total over all countries; kept ten minutes in the edge cache. The partial index visits_downloads means it
/// reads only download rows.
async function topCountries(env, ctx) {
  const cache = caches.default;
  const key = new Request("https://screentimehistory.com/_latest/countries-v2");
  const hit = await cache.match(key);
  if (hit) return hit.json();
  const r = await env.DB.prepare(
    "SELECT country, count(*) AS n, sum(ts >= strftime('%Y-%m-%d', 'now')) AS today FROM visits " +
    "WHERE kind = 'download' AND device != 'bot' GROUP BY country ORDER BY n DESC, country").all().catch(() => null);
  const all = (r && r.results) || [];
  if (!all.length) return null;
  const out = {
    rows: all.filter((x) => /^[A-Z]{2}$/.test(x.country) && x.country !== "XX" && x.country !== "T1").slice(0, 10),
    n: all.reduce((a, x) => a + x.n, 0),
    today: all.reduce((a, x) => a + (x.today || 0), 0),
  };
  ctx.waitUntil(cache.put(key, new Response(JSON.stringify(out), { headers: { "Cache-Control": "public, max-age=600" } })));
  return out;
}

/// The sideways table: country codes, then "all" (the GitHub total when known); rows are all-time and today.
function geoTable(geo, total, labels) {
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const head = geo.rows.map((x) => `<th>${x.country}</th>`).join("");
  const all = geo.rows.map((x) => `<td>${x.n}</td>`).join("");
  const today = geo.rows.map((x) => `<td>${x.today || 0}</td>`).join("");
  return `<tr><th></th>${head}<th>${esc(labels.all)}</th></tr>` +
    `<tr><td>${esc(labels.total)}</td>${all}<td>${total || geo.n}</td></tr>` +
    `<tr><td>${esc(labels.today)}</td>${today}<td>${geo.today}</td></tr>`;
}

/// The landing page names the latest version: [data-mac-version], its DMG size [data-mac-size], the JSON-LD softwareVersion
/// and the download count [data-mac-downloads] (left as built when GitHub can't be reached).
async function withVersion(res, ctx, env) {
  if (!(res.headers.get("Content-Type") || "").includes("text/html")) return res;
  const [rel, dls, geo] = await Promise.all([latest(ctx), downloadsTotal(ctx), env ? topCountries(env, ctx).catch(() => null) : null]);
  if (!rel) return res;
  let ld = "";
  return new HTMLRewriter()
    .on("[data-mac-downloads]", { element(el) { if (dls) el.setInnerContent(String(dls)); } })
    .on("table[data-geo]", { element(el) {
      if (!geo || !geo.rows.length) return;
      const label = (k, d) => el.getAttribute("data-" + k) || d;
      el.setInnerContent(geoTable(geo, dls || +label("downloads", 0), { all: label("all", "all"), total: label("total", "total"), today: label("today", "today") }), { html: true });
      el.removeAttribute("hidden");
    } })
    .on("[data-mac-version]", { element(el) { el.setInnerContent(rel.version); } })
    .on("[data-mac-size]", { element(el) { if (rel.size) el.setInnerContent(rel.size); } })
    .on('script[type="application/ld+json"]', { text(t) {
      ld += t.text; t.remove();
      if (t.lastInTextNode) t.after(ld.replace(/"softwareVersion":\s*"[^"]*"/, `"softwareVersion": "${rel.version}"`), { html: true });
    } })
    .transform(res);
}

// one beacon per page view, sent as soon as the end of <body> runs (not on load, so quick bounces count); the worker matches it to the view row by client hash + path
const SEEN = "<script>(function(p){try{if(navigator.sendBeacon&&navigator.sendBeacon('/api/_seen',p))return}catch(e){}try{fetch('/api/_seen',{method:'POST',body:p,keepalive:true})}catch(e){}})(location.pathname)</script>";
function withSeen(res) {
  return new HTMLRewriter().on("body", { element(el) { el.append(SEEN, { html: true }); } }).transform(res);
}

async function uahOf(request) {
  const h = new Uint8Array(await crypto.subtle.digest("SHA-256",
    new TextEncoder().encode((request.headers.get("User-Agent") || "") + "|" + (request.cf?.country || ""))));
  return [...h.slice(0, 6)].map(b => b.toString(16).padStart(2, "0")).join("");
}

async function seen(env, request, body) {
  if (!env.DB) return;
  try {
    const path = String(body || "").slice(0, 200);
    if (!path.startsWith("/")) return;
    await env.DB.prepare("UPDATE visits SET js = 1 WHERE rowid = (SELECT rowid FROM visits WHERE uah = ? AND path = ? AND kind = 'view' " +
      "AND ts >= strftime('%Y-%m-%dT%H:%M:%SZ','now','-30 minutes') ORDER BY ts DESC LIMIT 1)").bind(await uahOf(request), path).run();
  } catch {}
}

/// Content pages name the DMG size in their download pop-up: [data-mac-size].
async function withSize(res, ctx) {
  if (res.status !== 200 || !(res.headers.get("Content-Type") || "").includes("text/html")) return res;
  const rel = await latest(ctx);
  if (!rel || !rel.size) return res;
  return new HTMLRewriter().on("[data-mac-size]", { element(el) { el.setInnerContent(rel.size); } }).transform(res);
}

async function fromD1(env, url, request) {
  if (!env.DB) return null;
  let path = url.pathname;
  // /slug -> /slug/ (pages are stored with a trailing slash, like the static html_handling)
  const last = path.split("/").pop();
  if (!path.endsWith("/") && !last.includes(".")) {
    const row = await env.DB.prepare("SELECT ctype, body FROM pages WHERE path = ?").bind(path + "/").first();
    if (!row) return null;
    // merged pages are stored as ctype "redirect" with the target path as body: one hop, straight to the target
    return Response.redirect(new URL((row.ctype === "redirect" ? row.body : path + "/") + url.search, url), 301);
  }
  const cache = caches.default;
  const key = new Request(url.origin + path, { method: "GET" });
  let hit = await cache.match(key);
  if (hit) return request.method === "HEAD" ? new Response(null, hit) : hit;
  const row = await env.DB.prepare("SELECT ctype, body, updated FROM pages WHERE path = ?").bind(path).first();
  if (!row) return null;
  if (row.ctype === "redirect") return Response.redirect(new URL(row.body + url.search, url), 301);
  const res = new Response(row.body, { headers: {
    "Content-Type": row.ctype, "Cache-Control": "public, max-age=600", "Last-Modified": new Date(row.updated).toUTCString() } });
  await cache.put(key, res.clone());
  return request.method === "HEAD" ? new Response(null, res) : res;
}

async function ingest(request, env) {
  if (request.method !== "POST") return new Response("Method not allowed", { status: 405 });
  if (!env.INGEST_KEY || request.headers.get("X-Ingest-Key") !== env.INGEST_KEY) return new Response("Forbidden", { status: 403 });
  const { pages = [], remove = [] } = await request.json();
  const now = new Date().toISOString();
  const stmts = pages.map(p => env.DB.prepare(
    "INSERT INTO pages (path, ctype, body, updated) VALUES (?,?,?,?) ON CONFLICT(path) DO UPDATE SET ctype=excluded.ctype, body=excluded.body, updated=excluded.updated"
  ).bind(p.path, p.ctype || "text/html; charset=utf-8", p.body, now));
  for (const path of remove) stmts.push(env.DB.prepare("DELETE FROM pages WHERE path = ?").bind(path));
  if (stmts.length) await env.DB.batch(stmts);
  // Cache API calls count toward the free plan's 50 subrequests per request, so only the first 40 paths are cleared
  // here; the rest refresh within the 10-minute edge cache.
  const cache = caches.default, origin = new URL(request.url).origin;
  const paths = [...pages.map(p => p.path), ...remove];
  await Promise.all(paths.slice(0, 40).map(p => cache.delete(new Request(origin + p)).catch(() => false)));
  return Response.json({ ok: true, upserted: pages.length, removed: remove.length, cache_cleared: Math.min(paths.length, 40) });
}

async function track(env, request, url, kind, status) {
  if (!env.DB) return;
  try {
    const ua = request.headers.get("User-Agent") || "";
    const refererRaw = request.headers.get("Referer") || "";
    let refHost = "", refTag = url.searchParams.get("ref") || "";
    try {
      const r = new URL(refererRaw);
      refHost = r.hostname.replace(/^www\./, "");
      // a download clicked on our own page inherits that page's ?ref= tag
      if (OWN.test(r.hostname)) { refTag = refTag || r.searchParams.get("ref") || ""; refHost = "(self)"; }
    } catch {}
    const source = refTag ? "ref:" + refTag : refHost || "(direct)";
    const country = request.cf?.country || "";
    const lang = (request.headers.get("Accept-Language") || "").slice(0, 2);
    let device = BOT.test(ua) ? "bot" : /iPhone|iPad|Android|Mobile/i.test(ua) ? "mobile" : /Macintosh/i.test(ua) ? "mac" : "desktop";
    if (kind === "download" && device !== "bot" && !/Mozilla/.test(ua)) { kind = "update"; device = "app"; }
    else if (device !== "bot" && (kind === "view" || kind === "download") && !lang) device = "bot";
    // browsers always send a path in Referer (at least "/"); a bare "http://screentimehistory.com" is forged
    if (device !== "bot" && /^https?:\/\/[^\/]+$/.test(refererRaw)) device = "bot";
    const uah = await uahOf(request);
    // a view or download from a client already tagged bot in the last six hours is a bot too
    // (indexed lookup; it also skips the burst check below, so a crawl costs one write per hit)
    if ((kind === "view" || kind === "download") && device !== "bot" && await env.DB.prepare("SELECT 1 FROM visits WHERE uah = ? AND device = 'bot' AND ts >= strftime('%Y-%m-%dT%H:%M:%SZ','now','-6 hours') LIMIT 1").bind(uah).first()) device = "bot";
    await env.DB.prepare("INSERT INTO visits (kind, source, path, ref_host, ref_tag, country, device, lang, referer, status, uah, js) VALUES (?,?,?,?,?,?,?,?,?,?,?,0)")
      .bind(kind, source.slice(0, 200), url.pathname.slice(0, 200), refHost.slice(0, 100), refTag.slice(0, 100),
            country, device, lang, refererRaw.slice(0, 300), status, uah).run();
    if (device === "bot" || kind !== "view") return;
    // bursts from one client: link previews (same second), crawls (many referer-less pages in a minute or six hours),
    // and slow crawls that run JS: 5+ different pages opened directly within a day without ever clicking a link on the site
    const b = await env.DB.prepare(
      "SELECT sum(ts >= strftime('%Y-%m-%dT%H:%M:%SZ','now')) AS same_sec, " +
      "sum(referer = '' AND ts >= strftime('%Y-%m-%dT%H:%M:%SZ','now','-60 seconds')) AS no_ref_min, " +
      "sum(referer = '' AND ts >= strftime('%Y-%m-%dT%H:%M:%SZ','now','-6 hours')) AS no_ref_6h, " +
      "count(DISTINCT CASE WHEN referer = '' THEN path END) AS no_ref_paths, " +
      "sum(referer LIKE 'http%://screentimehistory.com/%' OR referer LIKE 'http%://www.screentimehistory.com/%') AS self_ref " +
      "FROM visits WHERE uah = ? AND kind = 'view' AND ts >= strftime('%Y-%m-%dT%H:%M:%SZ','now','-24 hours')").bind(uah).first();
    if ((b?.same_sec || 0) >= 3 || (b?.no_ref_min || 0) >= 8 || (b?.no_ref_6h || 0) >= 15 || ((b?.no_ref_paths || 0) >= 5 && !(b?.self_ref)))
      await env.DB.prepare("UPDATE visits SET device = 'bot' WHERE uah = ? AND device != 'bot' AND ts >= strftime('%Y-%m-%dT%H:%M:%SZ','now','-24 hours')").bind(uah).run();
  } catch {}
}

async function feedback(request, env, url) {
  if (request.method !== "POST") return new Response("Method not allowed", { status: 405 });
  const wantsJson = (request.headers.get("Accept") || "").includes("application/json");
  const done = (ok, status) => wantsJson
    ? Response.json({ ok }, { status })
    : Response.redirect(new URL(ok ? "/?sent=1#feedback" : "/?sent=0#feedback", url), 303);

  let form;
  try { form = await request.formData(); } catch { return done(false, 400); }
  const get = (k, max) => String(form.get(k) || "").slice(0, max).trim();
  if (get("website", 200)) return done(true, 200); // honeypot: bots fill it, pretend success
  const message = get("message", 4000);
  if (!message) return done(false, 400);
  const kind = KINDS[get("kind", 20)] || KINDS.other;
  const email = get("email", 200);
  const replyTo = /^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]+$/.test(email) ? email : "";

  const body = [
    message, "", "---",
    `Type: ${kind}`,
    `Reply to: ${replyTo || "(not given)"}`,
    `Country: ${request.cf?.country || "?"}`,
    `Browser: ${(request.headers.get("User-Agent") || "?").slice(0, 300)}`,
  ].join("\n");

  const raw = [
    `From: Screen Time History <${FROM}>`,
    `To: ${env.FEEDBACK_TO}`,
    ...(replyTo ? [`Reply-To: ${replyTo}`] : []),
    `Subject: [Screen Time History] ${kind}`,
    `Message-ID: <${crypto.randomUUID()}@screentimehistory.com>`,
    `Date: ${new Date().toUTCString()}`,
    "MIME-Version: 1.0",
    "Content-Type: text/plain; charset=utf-8",
    "Content-Transfer-Encoding: base64",
    "",
    btoa(String.fromCharCode(...new TextEncoder().encode(body))).replace(/.{76}/g, "$&\r\n"),
  ].join("\r\n");

  try {
    await env.FEEDBACK.send(new EmailMessage(FROM, env.FEEDBACK_TO, raw));
    return done(true, 200);
  } catch (e) {
    console.log("feedback send failed", e && e.message);
    return done(false, 502);
  }
}
