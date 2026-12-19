#!/usr/bin/env python3
"""Check the built site in public/ (run after build_pages.py). Python 3 stdlib only.

Every generated page (listed in scripts/generated_files.txt) must have: exactly one <h1>, a
canonical link equal to its own URL, hreflang alternates (including itself and x-default) that
point at existing pages and are reciprocal, a meta description, and JSON-LD that parses.
Every HTML file in public/ is checked for broken internal links (href/src to "/...").
Sitemaps must parse and list only existing URLs.
Pages in content/google_closed.json (closed to Google) must exist, carry <meta name="googlebot" content="noindex">,
have no hreflang, be nobody's hreflang alternate and be listed only in sitemap-closed.xml; no other page may
carry the tag, and no page may carry a robots noindex. Exit code 1 on any error.
"""
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC = os.path.join(ROOT, "public")
SITE = "https://screentimehistory.com"
SKIP_DIRS = {"download"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.h1 = 0
        self.canonical = []
        self.alternates = {}
        self.description = None
        self.googlebot, self.robots = [], []
        self.links = []
        self.ld, self._in_ld, self._buf = [], False, []
        self.lang = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "h1":
            self.h1 += 1
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical.append(a.get("href"))
        if tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            self.alternates[a["hreflang"]] = a.get("href")
        if tag == "meta" and a.get("name") == "description":
            self.description = a.get("content")
        if tag == "meta" and (a.get("name") or "").lower() in ("googlebot", "robots"):
            getattr(self, a["name"].lower()).append((a.get("content") or "").lower())
        if tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld, self._buf = True, []
        for k in ("href", "src"):
            if a.get(k) and tag in ("a", "link", "img", "script"):
                self.links.append(a[k])

    def handle_data(self, data):
        if self._in_ld:
            self._buf.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._in_ld:
            self._in_ld = False
            self.ld.append("".join(self._buf))


def url_to_file(path):
    """Mirror Cloudflare assets with html_handling auto-trailing-slash. None if nothing is served."""
    path = unquote(path)
    fp = os.path.join(PUBLIC, path.lstrip("/"))
    if path.endswith("/"):
        f = os.path.join(fp, "index.html")
        return f if os.path.isfile(f) else None
    if os.path.isfile(fp):
        return fp
    if os.path.isfile(fp + ".html"):
        return fp + ".html"
    if os.path.isfile(os.path.join(fp, "index.html")):
        return os.path.join(fp, "index.html")  # served after a redirect to path + "/"
    return None


def file_to_url(fp):
    rel = os.path.relpath(fp, PUBLIC).replace(os.sep, "/")
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[:-len("index.html")]
    if rel.endswith(".html"):
        return "/" + rel[:-5]
    return "/" + rel


def load_closed(errors):
    """URL paths of the pages closed to Google."""
    p = os.path.join(ROOT, "content", "google_closed.json")
    if not os.path.exists(p):
        return set()
    with open(p, encoding="utf-8") as f:
        d = json.load(f)
    paths = set()
    for lang, slugs in d.get("closed", {}).items():
        for slug in slugs:
            path = ("/" if lang == "en" else "/%s/" % lang) + slug + "/"
            if slug == "faq" or not os.path.isfile(os.path.join(ROOT, "content", lang, slug + ".md")) or not url_to_file(path):
                errors.append("google_closed.json: %s/%s is not a page" % (lang, slug))
            paths.add(path)
    return paths


def main():
    errors, warnings = [], []
    err = lambda f, m: errors.append("%s: %s" % (os.path.relpath(f, PUBLIC), m))

    manifest = os.path.join(ROOT, "scripts", "generated_files.txt")
    generated = set()
    if os.path.exists(manifest):
        with open(manifest, encoding="utf-8") as f:
            generated = {os.path.join(PUBLIC, x) for x in f.read().split() if x.endswith(".html")}
    else:
        errors.append("no scripts/generated_files.txt: run scripts/build_pages.py first")

    html_files = []
    for d, dirs, files in os.walk(PUBLIC):
        dirs[:] = [x for x in dirs if os.path.relpath(os.path.join(d, x), PUBLIC) not in SKIP_DIRS]
        html_files += [os.path.join(d, x) for x in files if x.endswith(".html")]

    closed = load_closed(errors)
    parsed, ld_count, link_count, tagged = {}, 0, 0, 0
    for fp in sorted(html_files):
        p = Page()
        with open(fp, encoding="utf-8") as f:
            p.feed(f.read())
        parsed[fp] = p
        tagged += p.googlebot == ["noindex"]
        if file_to_url(fp) in closed:
            if p.googlebot != ["noindex"]:
                err(fp, "closed to Google but googlebot tag is %r" % p.googlebot)
        elif p.googlebot:
            err(fp, "open page carries a googlebot tag %r" % p.googlebot)
        if any("noindex" in x or "none" in x for x in p.robots):
            err(fp, "robots noindex (would close the page to every engine)")
        for hl, href in p.alternates.items():
            if urlsplit(href).path in closed:
                err(fp, "hreflang %s -> closed page %s" % (hl, href))
        for raw in p.links:
            u = urlsplit(raw)
            if u.scheme or u.netloc:
                if u.netloc == "screentimehistory.com" and u.path and not url_to_file(u.path):
                    err(fp, "broken absolute link %s" % raw)
                continue
            if not u.path or u.path.startswith(("#", "mailto:")) or raw.startswith(("#", "mailto:", "tel:")):
                continue
            if not u.path.startswith("/"):
                warnings.append("%s: relative link %s" % (os.path.relpath(fp, PUBLIC), raw))
                continue
            if u.path.startswith("/api/") or u.path == "/download/latest":
                continue  # worker routes (download redirects to the latest GitHub release)
            link_count += 1
            if not url_to_file(u.path):
                err(fp, "broken internal link %s" % raw)
        for block in p.ld:
            try:
                json.loads(block)
                ld_count += 1
            except ValueError as e:
                err(fp, "JSON-LD does not parse: %s" % e)

    for fp in sorted(generated):
        if fp not in parsed:
            err(fp, "listed in generated_files.txt but missing")
            continue
        p, own = parsed[fp], SITE + file_to_url(fp)
        if p.h1 != 1:
            err(fp, "%d <h1> elements" % p.h1)
        if p.canonical != [own]:
            err(fp, "canonical %r, expected %s" % (p.canonical, own))
        if not p.description:
            err(fp, "no meta description")
        if not p.ld:
            err(fp, "no JSON-LD")
        if not p.lang:
            err(fp, "no <html lang>")
        if file_to_url(fp) in closed:
            if p.alternates:
                err(fp, "closed page has hreflang alternates")
        elif not p.alternates:
            err(fp, "no hreflang alternates")
        else:
            if own not in p.alternates.values():
                err(fp, "hreflang alternates do not include the page itself")
            if p.alternates.get(p.lang) != own:
                err(fp, "hreflang %s does not point to the page itself" % p.lang)
            # x-default is the English version; it is left out only when that one is closed
            en_path = re.sub(r"^/%s/" % re.escape(os.path.relpath(fp, PUBLIC).split(os.sep)[0]), "/", file_to_url(fp))
            if "x-default" not in p.alternates and en_path not in closed:
                err(fp, "no hreflang x-default")
            for hl, href in p.alternates.items():
                target = url_to_file(urlsplit(href).path)
                if not target:
                    err(fp, "hreflang %s -> missing %s" % (hl, href))
                elif hl != "x-default" and target in parsed and own not in parsed[target].alternates.values():
                    err(fp, "hreflang %s -> %s does not link back" % (hl, href))

    sitemap_urls, closed_listed = 0, set()
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
    try:
        idx = ET.parse(os.path.join(PUBLIC, "sitemap.xml")).getroot()
        for loc in idx.findall("s:sitemap/s:loc", ns):
            sm = os.path.join(PUBLIC, urlsplit(loc.text).path.lstrip("/"))
            if not os.path.isfile(sm):
                errors.append("sitemap.xml lists missing %s" % loc.text)
                continue
            root, is_closed_map = ET.parse(sm).getroot(), os.path.basename(sm) == "sitemap-closed.xml"
            for link in root.findall("s:url/x:link", ns):
                if urlsplit(link.get("href")).path in closed:
                    errors.append("%s: hreflang -> closed page %s" % (os.path.basename(sm), link.get("href")))
            for u in root.findall("s:url/s:loc", ns):
                sitemap_urls += 1
                path = urlsplit(u.text).path
                if is_closed_map:
                    closed_listed.add(path)
                if (path in closed) != is_closed_map:
                    errors.append("%s lists %s page %s" % (os.path.basename(sm), "closed" if path in closed else "open", u.text))
                if not url_to_file(urlsplit(u.text).path):
                    errors.append("%s lists missing %s" % (os.path.basename(sm), u.text))
    except (ET.ParseError, OSError) as e:
        errors.append("sitemap: %s" % e)
    for path in sorted(closed - closed_listed):
        errors.append("sitemap-closed.xml does not list %s" % path)

    langs = sorted({os.path.relpath(f, PUBLIC).split(os.sep)[0] if os.path.relpath(f, PUBLIC).count(os.sep) == 2 else "en"
                    for f in generated})
    print("HTML files checked: %d (generated: %d)" % (len(parsed), len(generated)))
    print("languages: %s" % " ".join(langs))
    print("closed to Google: %d listed, %d pages with the googlebot tag, %d in sitemap-closed.xml" % (
        len(closed), tagged, len(closed_listed)))
    print("URLs in sitemaps: %d" % sitemap_urls)
    print("internal links checked: %d, JSON-LD blocks parsed: %d" % (link_count, ld_count))
    for w in warnings:
        print("warning: " + w)
    for e in errors:
        print("ERROR: " + e)
    print("OK" if not errors else "%d error(s)" % len(errors))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
