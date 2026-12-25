#!/usr/bin/env python3
"""Build the question pages, /faq hubs, sitemaps and the llms.txt page list.

Input:  content/<lang>/<slug>.md   (front matter + a small Markdown subset)
        content/<lang>/_ui.json    (interface strings; falls back to English)
        content/themes.json        (hub grouping, shared by all languages)
Output: public/<slug>/index.html             English  -> https://screentimehistory.com/<slug>/
        public/<lang>/<slug>/index.html      others   -> https://screentimehistory.com/<lang>/<slug>/
        public/faq/index.html, public/<lang>/faq/index.html
        public/sitemap.xml (index) + public/sitemap-<lang>.xml
        public/llms.txt (section "## Answers to common Screen Time questions", rewritten each run)

Python 3 standard library only. Run from anywhere: python3 scripts/build_pages.py   (--check: validate only, write nothing;
--langs en,tr: only these languages; --slugs-from FILE: only these slugs)
Front matter (between --- lines, "key: value" per line):
  title        H1 and <title> (required)
  description  meta description, 120-160 chars (required)
  question     the search question the page answers (required; used in JSON-LD)
  updated      YYYY-MM-DD (required)
  related      comma-separated slugs (3-6)
  schema       optional: "howto" -> HowTo JSON-LD built from the first numbered list
  faq          optional: "true" -> FAQPage JSON-LD from the "### ...?" headings and the text under them
Markdown subset: ## and ### headings (no #), paragraphs, - lists, 1. lists, ``` code blocks,
pipe tables, **bold**, *italic*, `code`, [text](url). Raw HTML is escaped.
Images, on a line of their own: ![alt text](/assets/shot-month-light.webp "optional caption")
  Local /assets/ files only (webp, png, jpg); alt text is required; width and height are read from the file.
  For a *-light.* file, a matching *-dark.* file is served in dark mode. The first image is the JSON-LD image.
"""
import html
import json
import os
import re
import sys
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
PUBLIC = os.path.join(ROOT, "public")
MANIFEST = os.path.join(ROOT, "scripts", "generated_files.txt")
SITE = "https://screentimehistory.com"

# code (URL prefix and folder name), hreflang, native name, text direction
LANGS = [
    ("en", "en", "English", "ltr"),
    ("ar", "ar", "العربية", "rtl"),
    ("cs", "cs", "Čeština", "ltr"),
    ("de", "de", "Deutsch", "ltr"),
    ("de-ch", "de-CH", "Deutsch (Schweiz)", "ltr"),
    ("es", "es", "Español", "ltr"),
    ("fil", "fil", "Filipino", "ltr"),
    ("fr", "fr", "Français", "ltr"),
    ("hi", "hi", "हिन्दी", "ltr"),
    ("id", "id", "Bahasa Indonesia", "ltr"),
    ("it", "it", "Italiano", "ltr"),
    ("ja", "ja", "日本語", "ltr"),
    ("ko", "ko", "한국어", "ltr"),
    ("ms", "ms", "Bahasa Melayu", "ltr"),
    ("nl", "nl", "Nederlands", "ltr"),
    ("pl", "pl", "Polski", "ltr"),
    ("pt-br", "pt-BR", "Português (Brasil)", "ltr"),
    ("ro", "ro", "Română", "ltr"),
    ("ru", "ru", "Русский", "ltr"),
    ("sv", "sv", "Svenska", "ltr"),
    ("th", "th", "ไทย", "ltr"),
    ("tr", "tr", "Türkçe", "ltr"),
    ("uk", "uk", "Українська", "ltr"),
    ("vi", "vi", "Tiếng Việt", "ltr"),
    ("zh-hans", "zh-Hans", "简体中文", "ltr"),
    ("zh-hant", "zh-Hant", "繁體中文", "ltr"),
]
LANG = {c: {"code": c, "hreflang": h, "name": n, "dir": d} for c, h, n, d in LANGS}
# names that already exist at the site root (or are reserved), so no slug may use them
RESERVED = {"faq", "assets", "download", "privacy", "index", "api", "sitemap", "llms", "robots",
            "appcast", "favicon", "apple-touch-icon"} | set(LANG)
# English pages merged into a sibling (EN 301s to it); their translations stay live where that language has no sibling
MERGED_EN = {"share-across-devices-not-working", "screen-time-wrong", "weekly-screen-time-report", "screen-time-not-showing"}
KNOWN_SLUGS = set()  # every concept id in content/themes.json (filled in main)
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED = ("title", "description", "question", "updated")


def die(msg):
    sys.exit("build_pages: " + msg)


# ---------------------------------------------------------------- URLs

def page_path(lang, slug):
    return ("/" if lang == "en" else "/%s/" % lang) + slug + "/"


def hub_path(lang):
    return page_path(lang, "faq")


def home_path(lang):
    return "/" if lang == "en" else "/%s/" % lang


# Pages that stay live for people and other search engines but are closed to Google (googlebot noindex).
# content/google_closed.json: {"closed": {"<lang>": ["slug", ...]}, "closed_on": {"default": "YYYY-MM-DD", "<lang>/<slug>": "YYYY-MM-DD"}}
# ("closed_on" is optional; it only sets lastmod in sitemap-closed.xml). No file or no slugs: nothing is closed.
CLOSED_DEFAULT_DATE = "2026-12-19"
MIN_RELATED = 3  # a closed page is linked under "Related" only while there are fewer open ones than this
CLOSED, CLOSED_ON = set(), {}


def load_closed():
    p = os.path.join(CONTENT, "google_closed.json")
    if not os.path.exists(p):
        return
    with open(p, encoding="utf-8") as f:
        d = json.load(f)
    CLOSED.update((lang, slug) for lang, slugs in d.get("closed", {}).items() for slug in slugs)
    CLOSED_ON.update(d.get("closed_on", {}))


def is_closed(lang, slug):
    return (lang, slug) in CLOSED


def closed_date(lang, slug):
    return CLOSED_ON.get("%s/%s" % (lang, slug)) or CLOSED_ON.get("default") or CLOSED_DEFAULT_DATE


def out_file(path):
    return os.path.join(PUBLIC, path.strip("/"), "index.html")


# ---------------------------------------------------------------- input

def read_front_matter(path):
    with open(path, encoding="utf-8") as f:
        text = f.read().replace("\r\n", "\n")
    if not text.startswith("---\n"):
        die("%s: missing front matter" % path)
    end = text.find("\n---\n", 4)
    if end < 0:
        die("%s: front matter not closed" % path)
    meta = {}
    for line in text[4:end].split("\n"):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            die("%s: bad front matter line: %r" % (path, line))
        k, v = line.split(":", 1)
        v = v.strip()
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
            v = v[1:-1]
        meta[k.strip()] = v
    for k in REQUIRED:
        if not meta.get(k):
            die("%s: front matter needs %r" % (path, k))
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", meta["updated"]):
        die("%s: updated must be YYYY-MM-DD" % path)
    meta["related"] = [s.strip() for s in meta.get("related", "").split(",") if s.strip()]
    return meta, text[end + 5:]


LOCAL_UI_KEYS = {}


def load_ui(lang):
    with open(os.path.join(CONTENT, "en", "_ui.json"), encoding="utf-8") as f:
        ui = json.load(f)
    p = os.path.join(CONTENT, lang, "_ui.json")
    if lang != "en" and os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            local = json.load(f)
        LOCAL_UI_KEYS[lang] = set(local)
        themes = dict(ui["themes"])
        themes.update(local.get("themes", {}))
        ui.update(local)
        ui["themes"] = themes
    return ui


def load_pages():
    pages = {}  # lang -> slug -> page
    for lang in LANG:
        d = os.path.join(CONTENT, lang)
        if not os.path.isdir(d):
            continue
        for name in sorted(os.listdir(d)):
            if not name.endswith(".md") or name.startswith("_"):
                continue
            slug = name[:-3]
            if not SLUG_RE.match(slug) or slug in RESERVED:
                die("%s/%s: bad or reserved slug" % (lang, name))
            meta, body = read_front_matter(os.path.join(d, name))
            pages.setdefault(lang, {})[slug] = {"lang": lang, "slug": slug, "meta": meta, "body": body}
    for lang in pages:
        if lang != "en":
            for slug in pages[lang]:
                if slug not in pages.get("en", {}) and slug not in MERGED_EN:
                    die("%s/%s.md has no English original (slugs are shared concept ids)" % (lang, slug))
    return pages


def download_url():
    with open(os.path.join(PUBLIC, "index.html"), encoding="utf-8") as f:
        # /download/latest (the worker sends it to the newest release on GitHub)
        m = re.search(r'href="(/download/(?:latest|ScreenTimeHistory-([\d.]+)\.dmg))"', f.read())
    if not m:
        die("no download link found in public/index.html")
    return m.group(1), m.group(2)


# ---------------------------------------------------------------- markdown

# set by render_page: (lang, set of slugs translated in that lang, set of English slugs)
LINK_CTX = {"lang": "en", "have": set(), "en": set()}


def local_link(url):
    """Body links are written as English paths (/slug/). In other languages they point to the
    translated page when it exists, otherwise they stay on the English page."""
    m = re.match(r"^/([a-z0-9-]+)/?(#.*)?$", url)
    lang = LINK_CTX["lang"]
    if lang != "en" and m and (m.group(1) in LINK_CTX["en"] or m.group(1) in LINK_CTX["have"]):
        if m.group(1) in LINK_CTX["have"]:
            return page_path(lang, m.group(1)) + (m.group(2) or "")
        return page_path("en", m.group(1)) + (m.group(2) or "")
    if m and m.group(1) == "faq":
        return hub_path(lang) + (m.group(2) or "")
    return url


def inline(s):
    out, pos = [], 0
    pat = re.compile(r"`([^`]+)`|\*\*(.+?)\*\*|\*(.+?)\*|\[([^\]]+)\]\(([^)\s]+)\)")
    for m in pat.finditer(s):
        out.append(html.escape(s[pos:m.start()], quote=False))
        if m.group(1) is not None:
            out.append("<code>%s</code>" % html.escape(m.group(1), quote=False))
        elif m.group(2) is not None:
            out.append("<b>%s</b>" % inline(m.group(2)))
        elif m.group(3) is not None:
            out.append("<i>%s</i>" % inline(m.group(3)))
        else:
            url = local_link(m.group(5))
            ext = url.startswith("http") and not url.startswith(SITE)
            out.append('<a href="%s"%s>%s</a>' % (html.escape(url), ' rel="nofollow noopener"' if ext else "",
                                                  inline(m.group(4))))
        pos = m.end()
    out.append(html.escape(s[pos:], quote=False))
    return "".join(out)


IMG_LINE = re.compile(r'^!\[([^\]]*)\]\((\S+?)(?:\s+"(.*)")?\)$')


def image_size(fp, where):
    """(width, height) of a webp, png or jpg file."""
    with open(fp, "rb") as f:
        b = f.read()
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")
    if b[:4] == b"RIFF" and b[8:12] == b"WEBP":
        if b[12:16] == b"VP8X":
            return int.from_bytes(b[24:27], "little") + 1, int.from_bytes(b[27:30], "little") + 1
        if b[12:16] == b"VP8L":
            n = int.from_bytes(b[21:25], "little")
            return (n & 0x3FFF) + 1, (n >> 14 & 0x3FFF) + 1
        if b[12:16] == b"VP8 ":
            return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
    if b[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(b) and b[i] == 0xFF:
            if b[i + 1] == 0xFF:  # fill byte
                i += 1
                continue
            if 0xC0 <= b[i + 1] <= 0xCF and b[i + 1] not in (0xC4, 0xC8, 0xCC):
                return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")
            i += 2 + int.from_bytes(b[i + 2:i + 4], "big")
    die("%s: cannot read the size of %s (webp, png or jpg only)" % (where, os.path.basename(fp)))


def figure(line, where):
    """(html, path) for an image line. Styles are inline so pages without images stay unchanged."""
    m = IMG_LINE.match(line)
    if not m:
        die("%s: an image needs its own line, ![alt](/assets/file.webp \"caption\"): %r" % (where, line))
    alt, src, caption = m.group(1).strip(), m.group(2), (m.group(3) or "").strip()
    if not alt:
        die("%s: image without alt text: %r" % (where, line))
    if not re.match(r"^/assets/[A-Za-z0-9_-][A-Za-z0-9._-]*$", src):
        die("%s: images must be local /assets/ files: %r" % (where, src))
    fp = os.path.join(PUBLIC, src.lstrip("/"))
    if not os.path.isfile(fp):
        die("%s: image not found in public/assets: %s" % (where, src))
    size = image_size(fp, where)
    img = ('<img src="%s" width="%d" height="%d" alt="%s" loading="lazy" decoding="async" '
           'style="max-width:100%%;height:auto;border-radius:8px">' % (src, size[0], size[1], html.escape(alt)))
    dark = re.sub(r"-light(\.\w+)$", r"-dark\1", src)
    dark_fp = os.path.join(PUBLIC, dark.lstrip("/"))
    if dark != src and os.path.isfile(dark_fp):
        if image_size(dark_fp, where) != size:
            die("%s: %s and %s differ in size" % (where, src, dark))
        img = '<picture><source srcset="%s" media="(prefers-color-scheme: dark)">%s</picture>' % (dark, img)
    cap = "\n<figcaption><small>%s</small></figcaption>" % inline(caption) if caption else ""
    return '<figure style="margin:1em 0">\n%s%s\n</figure>' % (img, cap), src


def markdown(src, where):
    """Returns (html, blocks); blocks is a list of (kind, data) used for JSON-LD extraction."""
    lines = src.split("\n")
    out, blocks, i = [], [], 0
    para = []

    def flush():
        if para:
            text = " ".join(x.strip() for x in para)
            out.append("<p>%s</p>" % inline(text))
            blocks.append(("p", text))
            para.clear()

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            flush(); i += 1; continue
        if s.startswith("```"):
            flush()
            j = i + 1
            code = []
            while j < len(lines) and not lines[j].strip().startswith("```"):
                code.append(lines[j]); j += 1
            out.append("<pre><code>%s</code></pre>" % html.escape("\n".join(code), quote=False))
            blocks.append(("code", "\n".join(code)))
            i = j + 1; continue
        if "![" in re.sub(r"`[^`]*`", "", s):
            flush()
            fig, img = figure(s, where)
            out.append(fig)
            blocks.append(("img", img))
            i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            flush()
            level = len(m.group(1))
            if level < 2 or level > 3:
                die("%s: only ## and ### headings are allowed (the title is the h1): %r" % (where, s))
            text = m.group(2).strip()
            out.append("<h%d>%s</h%d>" % (level, inline(text), level))
            blocks.append(("h%d" % level, text))
            i += 1; continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|?\s*:?-{2,}", lines[i + 1].strip()):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], rows[2:]
            t = ["<table>", "<tr>" + "".join("<th>%s</th>" % inline(c) for c in head) + "</tr>"]
            for r in body:
                t.append("<tr>" + "".join("<td>%s</td>" % inline(c) for c in r) + "</tr>")
            t.append("</table>")
            out.append("\n".join(t))
            blocks.append(("table", rows))
            continue
        lm = re.match(r"^(\d+)[.)]\s+(.*)$", s) or re.match(r"^([-*])\s+(.*)$", s)
        if lm and line == line.lstrip():
            flush()
            ordered = lm.group(1)[0].isdigit()
            items = []
            while i < len(lines):
                ln = lines[i]
                st = ln.strip()
                im = re.match(r"^(\d+)[.)]\s+(.*)$", st) if ordered else re.match(r"^[-*]\s+(.*)$", st)
                if im and ln == ln.lstrip():
                    items.append(im.group(im.lastindex))
                elif st and ln != ln.lstrip() and items:
                    items[-1] += " " + st  # continuation line (indented)
                else:
                    break
                i += 1
            tag = "ol" if ordered else "ul"
            out.append("<%s>\n%s\n</%s>" % (tag, "\n".join("<li>%s</li>" % inline(x) for x in items), tag))
            blocks.append((tag, items))
            continue
        if s.startswith(">"):
            flush()
            q = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                q.append(lines[i].strip()[1:].strip()); i += 1
            out.append("<blockquote><p>%s</p></blockquote>" % inline(" ".join(q)))
            blocks.append(("p", " ".join(q)))
            continue
        para.append(line)
        i += 1
    flush()
    for kind, data in blocks:
        if kind not in ("img", "code") and "![" in re.sub(r"`[^`]*`", "", str(data)):
            die("%s: an image needs its own line (not inside a list, table or quote)" % where)
    return "\n".join(out), blocks


def plain(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return re.sub(r"[*`]", "", s).strip()


# ---------------------------------------------------------------- rendering

STYLE = """/* layout only; everything else is the browser's own look */
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body { max-width: 860px; margin: 0 auto; padding: 8px 16px; line-height: 1.45; }
hr { margin: 6px 0; }
h1 { font-size: 1.5em; margin: 12px 0 2px; }
h2 { font-size: 1.2em; margin: 20px 0 4px; }
h3 { font-size: 1.05em; margin: 14px 0 2px; }
p { margin: 6px 0; }
li { margin: 2px 0; }
table { border-collapse: collapse; }
th, td { border: 1px solid #ccc; padding: 3px 8px; text-align: start; vertical-align: top; }
pre { overflow-x: auto; }
nav.crumbs { font-size: small; }
.box { border: 1px solid #ccc; padding: 4px 14px 8px; margin: 22px 0 8px; }
.box h2 { margin-top: 6px; }
.box img { float: left; margin: 4px 10px 0 0; }
.cta { border: 1px solid #ccc; padding: 6px 12px; margin: 12px 0; }
.cta img { vertical-align: middle; margin-inline-end: 8px; }
/* the landing page's story + monkey + big Download button, in a modal in the middle of the screen */
#pop { position: fixed; inset: 0; z-index: 10; display: flex; align-items: center; justify-content: center; background: rgba(0,0,0,.55); padding: 12px; }
#pop[hidden] { display: none; }
#pop .in { position: relative; box-sizing: border-box; width: 100%; max-width: 560px; max-height: 100%; overflow: auto;
  background: Canvas; color: CanvasText; border-radius: 12px; padding: 22px 20px 20px; box-shadow: 0 8px 40px rgba(0,0,0,.5); }
#pop .x { position: absolute; top: 6px; right: 10px; border: 0; background: none; color: inherit; font-size: 26px; line-height: 1; cursor: pointer; }
#pop .story { display: flex; align-items: center; justify-content: space-between; gap: 12px; font-size: 1.1em; }
#pop .story ul { margin: 0; padding-left: 20px; }
#pop .story li { margin: 7px 0; white-space: nowrap; }
#pop .story img { width: 190px; height: auto; border-radius: 6px; }
#pop .noline { justify-content: center; }
#pop .dl { display: flex; align-items: center; justify-content: center; gap: 10px; margin-top: 16px; background: #4644c0; color: #fff; white-space: nowrap;
  font-size: clamp(1em, 4.4vw, 1.2em); font-weight: bold; padding: 20px 10px; border-radius: 10px; text-decoration: none; box-shadow: 0 2px 6px rgba(0,0,0,.2); }
#pop .dl svg { width: 1.1em; height: 1.1em; fill: currentColor; flex: none; margin-top: -.15em; }
#pop .dl .size { font-weight: normal; opacity: .9; }
#pop .sub { margin: 6px 0 0; text-align: center; }
@media (max-width: 600px) { #pop .in { padding: 30px 14px 14px; } #pop .story { font-size: 4.1vw; gap: 8px; } #pop .story ul { padding-left: 4.5vw; } #pop .story img { width: 28vw; } #pop .dl { font-size: 4.4vw; } #pop .sub small { font-size: 3vw; white-space: nowrap; } }"""



def cta_line(ui, lang, dl, attrs=' class="cta"'):
    """One-line download prompt; only where cta_short is written in that language (None elsewhere)."""
    if lang != "en" and "cta_short" not in LOCAL_UI_KEYS.get(lang, set()):
        return None
    e = html.escape
    return ('<p%s><img src="/assets/icon-256.png" width="24" height="24" alt=""><b>%s</b>: %s &middot; '
            '<a href="%s" data-dl><b>%s</b></a> <small>(%s)</small></p>' % (
                attrs, e(ui["box_title"]), e(ui["cta_short"]), dl[0], e(ui["box_download"]), e(ui["box_requires"])))


def top_cta(body_html, ui, lang, dl):
    """The download line after the first paragraph (the answer)."""
    cta = cta_line(ui, lang, dl)
    k = body_html.find("</p>")
    if cta is None or k < 0:
        return body_html
    return body_html[:k + 4] + "\n" + cta + body_html[k + 4:]


MAC_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"/></svg>')
STORY_EN = ["Too much screen time?", "Me too. &#128546;", "How do I cut it down? &#8594;", "Gotta measure it first.", "So here we are."]


def pop_modal(ui, lang, dl):
    """The landing page's top block as a modal: story (English only for now) + thinking monkey + big Download button."""
    e = html.escape
    story = "<ul>\n%s\n</ul>\n" % "\n".join("<li>%s</li>" % x for x in STORY_EN) if lang == "en" else ""
    sub = "FREE / no account / no subscription / macOS 14+" if lang == "en" else e(ui["box_requires"])
    label = e(ui["box_download"])
    return ('<div id="pop" hidden data-send="%s" role="dialog" aria-modal="true" aria-label="Screen Time History">\n<div class="in">\n'
            '<button type="button" class="x" aria-label="Close">&times;</button>\n'
            '<div class="story%s">\n%s<img src="/assets/thinking-monkey.jpg" width="360" height="357" alt="" loading="lazy">\n</div>\n'
            '<a class="dl" href="%s" data-dl aria-label="%s">%s<b>%s</b> <span class="size">(<span data-mac-size>15.7 MB</span>)</span></a>\n<p class="sub"><small>%s</small></p>\n</div>\n</div>\n') % (
                e(ui["send_to_mac"]), "" if story else " noline", story, dl[0], e(ui["box_download"]), MAC_ICON, label, sub)


# Modal shown once the reader is past 60% of the page; x / backdrop / Esc closes it for this page; every page shows it again.
# Phones get "Send it to your Mac" (ui send_to_mac) (share sheet, mail fallback) instead of a download they can't use.
POP_JS = """<script>
(function () {
  var pop = document.getElementById('pop');
  if (!pop) return;
  var mobile = /iPhone|iPad|iPod|Android/i.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Macintosh/.test(navigator.userAgent));
  var send = pop.getAttribute('data-send');
  if (mobile && send) {
    var link = 'https://screentimehistory.com/?ref=send-to-mac';
    document.querySelectorAll('a[data-dl]').forEach(function (a) {
      var b = a.querySelector('b'); if (b) b.textContent = send;
      var sz = a.querySelector('.size'); if (sz) sz.remove();
      if (a.hasAttribute('aria-label')) a.setAttribute('aria-label', send);
      a.href = 'mailto:?subject=' + encodeURIComponent('Screen Time History for Mac') + '&body=' + encodeURIComponent(link);
      a.addEventListener('click', function (e) {
        if (!navigator.share) return;
        e.preventDefault();
        navigator.share({ title: 'Screen Time History for Mac', url: link }).catch(function () {});
      });
    });
  }
  function check() {
    var d = document.documentElement;
    if (window.scrollY + window.innerHeight >= 0.6 * d.scrollHeight) { pop.hidden = false; window.removeEventListener('scroll', check); }
  }
  window.addEventListener('scroll', check, { passive: true });
  function close() {
    pop.hidden = true;
  }
  pop.querySelector('.x').addEventListener('click', close);
  pop.addEventListener('click', function (e) { if (e.target === pop) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pop.hidden) close(); });
})();
</script>
"""


def head(lang, title, description, canonical, alternates, ld, og_type, closed=False, x_default=True):
    L = LANG[lang]
    alt = "\n".join('<link rel="alternate" hreflang="%s" href="%s">' % (LANG[c]["hreflang"], SITE + p)
                    for c, p in alternates)
    if alternates and x_default:
        alt += '\n<link rel="alternate" hreflang="x-default" href="%s">' % (SITE + dict(alternates).get("en", alternates[0][1]))
    if closed:  # Google only: never name="robots", and never block these URLs in robots.txt (Google must see the tag)
        alt = '<meta name="googlebot" content="noindex">'
    lds = "\n".join('<script type="application/ld+json">\n%s\n</script>' % json.dumps(x, ensure_ascii=False, indent=1)
                    for x in ld)
    e = lambda s: html.escape(s, quote=True)
    return """<!doctype html>
<html lang="{hl}"{dir}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{c}">
{alt}
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{c}">
<meta property="og:image" content="{site}/assets/icon-512.png">
<meta property="og:type" content="{og}">
<meta property="og:site_name" content="Screen Time History">
<meta property="og:locale" content="{loc}">
<meta name="twitter:card" content="summary">
{lds}
<style>
{style}
</style>
</head>
<body>
""".format(hl=L["hreflang"], dir=' dir="rtl"' if L["dir"] == "rtl" else "", t=e(title), d=e(description),
           c=SITE + canonical, alt=alt, site=SITE, og=og_type, loc=L["hreflang"].replace("-", "_"),
           lds=lds, style=STYLE)


def header(ui, lang, crumbs):
    """crumbs: list of (label, path or None)."""
    parts = []
    for label, path in crumbs:
        parts.append('<a href="%s">%s</a>' % (path, html.escape(label)) if path else html.escape(label))
    return '<nav class="crumbs" aria-label="Breadcrumb">%s</nav>\n<hr>\n' % " &rsaquo; ".join(parts)


def footer(ui, lang="en"):
    return ('<hr>\n<small><a href="%s">Screen Time History</a> &middot; <a href="/privacy">%s</a> &middot; %s</small>\n'
            '</body>\n</html>\n' % (home_link(lang), html.escape(ui["privacy"]), html.escape(ui["not_affiliated"])))


def breadcrumb_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": n + 1, "name": name, "item": SITE + path}
                                for n, (name, path) in enumerate(items)]}


def lang_links(ui, lang, alternates):
    others = [(c, p) for c, p in alternates if c != lang]
    if not others:
        return ""
    links = " &middot; ".join('<a href="%s" hreflang="%s" lang="%s">%s</a>' % (
        p, LANG[c]["hreflang"], LANG[c]["hreflang"], html.escape(LANG[c]["name"])) for c, p in others)
    return "<p><small>%s: %s</small></p>\n" % (html.escape(ui["languages"]), links)


def render_page(page, pages, ui, dl):
    lang, slug, meta = page["lang"], page["slug"], page["meta"]
    where = "%s/%s.md" % (lang, slug)
    LINK_CTX.update(lang=lang, have=set(pages.get(lang, {})), en=set(pages["en"]))
    body_html, blocks = markdown(page["body"], where)
    path = page_path(lang, slug)
    versions = [c for c in LANG if slug in pages.get(c, {})]
    alternates = [(c, page_path(c, slug)) for c in versions if not is_closed(c, slug)]  # hreflang: open pages only
    visible = alternates + [(c, page_path(c, slug)) for c in versions if is_closed(c, slug)]  # links for people
    closed = is_closed(lang, slug)
    url = SITE + path

    ld = [{
        "@context": "https://schema.org", "@type": "Article", "headline": meta["title"],
        "description": meta["description"], "inLanguage": LANG[lang]["hreflang"], "url": url,
        "mainEntityOfPage": url, "dateModified": meta["updated"],
        "datePublished": meta.get("published", meta["updated"]),
        "about": meta["question"], "image": SITE + "/assets/icon-512.png",
        "author": {"@type": "Organization", "name": "Screen Time History", "url": SITE + "/"},
        "publisher": {"@type": "Organization", "name": "Screen Time History", "url": SITE + "/",
                      "logo": {"@type": "ImageObject", "url": SITE + "/assets/icon-512.png"}},
    }]
    if meta.get("schema") == "howto":
        steps = next((b[1] for b in blocks if b[0] == "ol"), None)
        if not steps:
            die("%s: schema: howto but no numbered list" % where)
        ld[0] = {"@context": "https://schema.org", "@type": "HowTo", "name": meta["title"],
                 "description": meta["description"], "inLanguage": LANG[lang]["hreflang"], "url": url,
                 "dateModified": meta["updated"],
                 "step": [{"@type": "HowToStep", "position": n + 1, "text": plain(s)} for n, s in enumerate(steps)]}
    first_image = next((b[1] for b in blocks if b[0] == "img"), None)
    if first_image:
        ld[0]["image"] = SITE + first_image
    if meta.get("faq") == "true":
        qa, cur = [], None
        for kind, data in blocks:
            if kind == "img":
                continue
            if kind in ("h2", "h3"):
                cur = {"q": data, "a": []} if kind == "h3" and data.rstrip().endswith(("?", "？", "؟")) else None
                if cur:
                    qa.append(cur)
            elif cur is not None:
                cur["a"].append(plain(data) if isinstance(data, str) else
                                " ".join(plain(x) if isinstance(x, str) else " ".join(map(plain, x)) for x in data))
        qa = [x for x in qa if x["a"]]
        if len(qa) < 2:
            die("%s: faq: true needs at least two '### ...?' headings with answers" % where)
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": LANG[lang]["hreflang"],
                   "mainEntity": [{"@type": "Question", "name": plain(x["q"]),
                                   "acceptedAnswer": {"@type": "Answer", "text": " ".join(x["a"])}} for x in qa]})
    crumbs = [(ui["home"], home_link(lang)), (ui["faq"], hub_path(lang)), (meta["title"], path)]
    ld.append(breadcrumb_ld(crumbs))

    related, related_closed = [], []
    for r in meta["related"]:
        if r == slug:
            continue
        rp = pages.get(lang, {}).get(r)
        if rp is None:
            if r not in pages.get("en", {}) and r not in KNOWN_SLUGS:
                die("%s: related slug %r is neither a page nor listed in content/themes.json" % (where, r))
            continue  # not written / not translated yet: skip in this language
        (related_closed if is_closed(lang, r) else related).append(
            '<li><a href="%s">%s</a></li>' % (page_path(lang, r), html.escape(rp["meta"]["title"])))
    related += related_closed[:max(0, MIN_RELATED - len(related))]

    e = html.escape
    parts = [head(lang, meta["title"] + " · Screen Time History", meta["description"], path, alternates, ld, "article",
                  closed=closed, x_default=not is_closed("en", slug)),
             header(ui, lang, crumbs[:2] + [(meta["title"], None)]),
             "<main>\n<article>\n<h1>%s</h1>\n" % e(meta["title"]),
             '<p><small>%s <time datetime="%s">%s</time></small></p>\n' % (e(ui["updated"]), meta["updated"], meta["updated"]),
             top_cta(body_html, ui, lang, dl), "\n</article>\n"]
    line = cta_line(ui, lang, dl)
    if line:  # bottom = the same line as the top, plus the closable modal
        parts.append(line + "\n")
        parts.append(pop_modal(ui, lang, dl) + POP_JS)
    else:  # languages without cta_short yet keep the longer box
        parts.append(
            '<aside class="box">\n<h2>%s</h2>\n<p><img src="/assets/icon-256.png" width="40" height="40" alt="">%s</p>\n'
            '<p><a href="%s"><b>%s</b></a> &middot; <a href="%s">%s</a> <small>(%s)</small></p>\n</aside>\n' % (
                e(ui["box_title"]), e(ui["box_text"]), home_link(lang), e(ui["box_more"]), dl[0], e(ui["box_download"]), e(ui["box_requires"])))
    if related:
        parts.append("<nav>\n<h2>%s</h2>\n<ul>\n%s\n</ul>\n</nav>\n" % (e(ui["related"]), "\n".join(related)))
    parts.append("</main>\n")
    parts.append(lang_links(ui, lang, visible))
    parts.append(footer(ui, lang))
    return path, "".join(parts)


def render_hub(lang, pages, ui, themes):
    path = hub_path(lang)
    mine = pages[lang]
    alternates = [(c, hub_path(c)) for c in LANG if pages.get(c)]
    grouped, seen = [], set()
    for t in themes:
        slugs = [s for s in t["slugs"] if s in mine]
        seen.update(t["slugs"])
        if slugs:
            grouped.append((t["id"], slugs))
    rest = sorted(s for s in mine if s not in seen)
    if rest:
        grouped.append(("other", rest))
    # open pages first in each theme; themes with no open page last
    grouped = [(tid, sorted(slugs, key=lambda x: is_closed(lang, x))) for tid, slugs in grouped]
    grouped.sort(key=lambda g: is_closed(lang, g[1][0]))
    e = html.escape
    items = []
    for tid, slugs in grouped:
        items.append({"@type": "ListItem", "position": len(items) + 1, "url": SITE + page_path(lang, slugs[0])})
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": ui["faq_title"],
           "description": ui["faq_description"], "inLanguage": LANG[lang]["hreflang"], "url": SITE + path,
           "hasPart": [{"@type": "Article", "headline": mine[s]["meta"]["title"], "url": SITE + page_path(lang, s)}
                       for _, slugs in grouped for s in slugs]},
          breadcrumb_ld([(ui["home"], home_link(lang)), (ui["faq"], path)])]
    parts = [head(lang, ui["faq_title"] + " · Screen Time History", ui["faq_description"], path, alternates, ld, "website"),
             header(ui, lang, [(ui["home"], home_link(lang)), (ui["faq"], None)]),
             "<main>\n<h1>%s</h1>\n<p>%s</p>\n" % (e(ui["faq_title"]), e(ui["faq_intro"]))]
    for tid, slugs in grouped:
        parts.append("<h2>%s</h2>\n<ul>\n" % e(ui["themes"].get(tid, tid)))
        for s in slugs:
            parts.append('<li><a href="%s">%s</a></li>\n' % (page_path(lang, s), e(mine[s]["meta"]["title"])))
        parts.append("</ul>\n")
    parts.append("</main>\n")
    parts.append(lang_links(ui, lang, alternates))
    parts.append(footer(ui, lang))
    lastmod = max(p["meta"]["updated"] for p in mine.values())
    return path, "".join(parts), lastmod


# ---------------------------------------------------------------- localized homepages

HOME_TEMPLATE = os.path.join(ROOT, "scripts", "home_template.html")
HOME_KEYS = None  # every home_* key in content/en/_ui.json; a language gets /<lang>/ once all are translated
# the sample week on the landing page: per day the bar widths (Social, Entertainment, Productivity, Other) and the total
SAMPLE_WEEK = [((75, 37, 20, 13), 3, 17), ((55, 58, 32, 12), 3, 31), ((43, 26, 43, 9), 2, 44), ((63, 32, 17, 14), 2, 52),
               ((37, 29, 37, 9), 2, 32), ((86, 75, 12, 17), 4, 18), ((69, 49, 9, 13), 3, 9)]
SAMPLE_AVG = (3, 12)
CAT_COLORS = ("#2a78d6", "#eb6834", "#1baf7a", "#b9b8b2")


def home_keys():
    global HOME_KEYS
    if HOME_KEYS is None:
        with open(os.path.join(CONTENT, "en", "_ui.json"), encoding="utf-8") as f:
            HOME_KEYS = {k for k in json.load(f) if k.startswith("home_")}
    return HOME_KEYS


def has_home(lang):
    """English always; another language once its _ui.json translates every home_* key (load_ui(lang) must have run)."""
    return lang == "en" or home_keys() <= LOCAL_UI_KEYS.get(lang, set())


def home_link(lang):
    """Where Home / the logo goes from a page in this language."""
    return home_path(lang) if has_home(lang) else "/"


DOWNLOADS = None


def downloads_count():
    """Total DMG downloads of the Mac app on GitHub (the worker refreshes it live; this is the static fallback).
    Falls back to the number already in public/index.html when GitHub can't be reached."""
    global DOWNLOADS
    if DOWNLOADS is None:
        import urllib.request
        try:
            req = urllib.request.Request("https://api.github.com/repos/screentimehistory/app/releases?per_page=100",
                                         headers={"User-Agent": "screentimehistory.com build"})
            with urllib.request.urlopen(req, timeout=10) as r:
                rels = json.load(r)
            DOWNLOADS = str(sum(a["download_count"] for rel in rels for a in rel["assets"] if a["name"].endswith(".dmg")))
        except Exception:
            try:
                with open(os.path.join(PUBLIC, "index.html"), encoding="utf-8") as f:
                    DOWNLOADS = re.search(r"data-mac-downloads>(\d+)<", f.read()).group(1)
            except Exception:
                DOWNLOADS = "100+"
    return DOWNLOADS


def render_home(lang, ui, homes):
    """The landing page in one language, from scripts/home_template.html (English is public/index.html)."""
    L, e = LANG[lang], html.escape
    t = lambda k: e(ui[k], quote=False)
    hm = lambda h, m: e(ui["home_hm"].format(h=h, m=m), quote=False)
    rows = []
    for day, (widths, h, m) in zip(ui["home_days"], SAMPLE_WEEK):
        cells = "".join('<td bgcolor="%s" width="%d"%s></td>' % (c, w, ' height="10"' if n == 0 else "")
                        for n, (c, w) in enumerate(zip(CAT_COLORS, widths)))
        rows.append('<tr><td nowrap><small>%s&nbsp;</small></td><td><table cellspacing="0" cellpadding="0"><tr>%s</tr></table></td>'
                    '<td nowrap><small>&nbsp;%s</small></td></tr>' % (e(day), cells, hm(h, m)))
    legend = " ".join('<font color="%s">&#9632;</font> %s' % (c, e(n)) for c, n in zip(CAT_COLORS, ui["home_categories"]))
    chart = ('<h3 class="first">%s <small>&middot; %s %s</small></h3>\n<table cellspacing="0" cellpadding="1">\n%s\n</table>\n'
             '<small>%s</small>' % (t("home_sample_week"), t("home_daily_average"), hm(*SAMPLE_AVG), "\n".join(rows), legend))
    qa = []
    for n in (1, 2, 3):
        ps = ["<p>%s</p>" % e(x, quote=False) for x in ui["home_a%d" % n]]
        if n == 3:
            ps[-1] = ps[-1][:-4] + ' <a href="#feedback" data-kind="other">%s</a></p>' % t("home_share_idea")
        qa.append("<h3>%s</h3>\n%s" % (t("home_q%d" % n), "\n".join(ps)))
    alts = [(c, home_path(c)) for c in LANG if c in homes]
    alternates = ""
    if len(alts) > 1:
        alternates = "".join('\n<link rel="alternate" hreflang="%s" href="%s">' % (LANG[c]["hreflang"], SITE + p) for c, p in alts)
        alternates += '\n<link rel="alternate" hreflang="x-default" href="%s/">' % SITE
    canonical = SITE + home_path(lang)
    ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Screen Time History", "alternateName": ["SCTH"], "url": canonical,
          "description": ui["home_ld_description"], "inLanguage": L["hreflang"], "applicationCategory": "UtilitiesApplication",
          "operatingSystem": "macOS 14 or later", "softwareVersion": "1.0.27", "downloadUrl": SITE + "/download/latest",
          "image": SITE + "/assets/icon-512.png", "screenshot": SITE + "/assets/shot-week-light.webp",
          "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
          # the iPhone app (read-only viewer), so both apps tie to one brand
          "sameAs": ["https://apps.apple.com/app/id6838291875"]}
    vals = {
        "html_lang": L["hreflang"], "dir": ' dir="rtl"' if L["dir"] == "rtl" else "", "canonical": canonical,
        "alternates": alternates, "og_locale": L["hreflang"].replace("-", "_"),
        "ld_json": json.dumps(ld, ensure_ascii=False, indent=2),
        "story_items": "\n".join("<li>%s</li>" % e(x, quote=False) for x in ui["home_story"]),
        "chart": chart, "qa": "\n\n".join(qa), "faq_path": hub_path(lang), "downloads": downloads_count(),
        "lang_links": ("\n" + lang_links(ui, lang, alts).rstrip("\n")) if len(alts) > 1 else "",
        "home_coffee": "<br>".join(e(x, quote=False) for x in ui["home_coffee"].split("\n")),
    }
    with open(HOME_TEMPLATE, encoding="utf-8") as f:
        tpl = f.read()

    def sub(m):
        k = m.group(1)
        if k in vals:
            return vals[k]
        if k.startswith("@"):
            return e(ui[k[1:]], quote=True)
        if k.startswith("js:"):
            return json.dumps(ui[k[3:]], ensure_ascii=False).replace("</", "<\\/")
        return t(k)
    return re.sub(r"\{\{([^}]+)\}\}", sub, tpl)


# ---------------------------------------------------------------- sitemaps and llms.txt

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def _urlset(urls):
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for path, lastmod, alts in urls:
        out.append("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>" % (SITE + path, lastmod))
        if len(alts) > 1:
            for c, p in alts:
                out.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (LANG[c]["hreflang"], SITE + p))
            xd = dict(alts).get("en")
            if xd:
                out.append('    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % (SITE + xd))
        out.append("  </url>")
    out.append("</urlset>\n")
    return "\n".join(out)


def sitemaps(pages, hubs, homes):
    """English is split by theme (sitemap-en-<theme>.xml + sitemap-en-core.xml) so Search Console
    shows indexing per theme; other languages get one sitemap each. Pages closed to Google are only in
    sitemap-closed.xml, so Google recrawls them and sees the tag, and other engines still find them."""
    today = date.today().isoformat()
    langs = [c for c in LANG if pages.get(c)]
    with open(os.path.join(CONTENT, "themes.json"), encoding="utf-8") as f:
        theme_of = {s: t["id"] for t in json.load(f)["themes"] for s in t["slugs"]}
    files, closed = [], []
    for lang in langs:
        groups = {}
        core = [(hub_path(lang), hubs[lang], [(c, hub_path(c)) for c in langs])]
        home_alts = [(c, home_path(c)) for c in LANG if c in homes]
        if lang == "en":
            core = [("/", today, home_alts), ("/privacy", today, [])] + core
        elif lang in homes:
            core = [(home_path(lang), today, home_alts)] + core
        groups["core" if lang == "en" else lang] = core
        for slug, p in sorted(pages[lang].items()):
            if is_closed(lang, slug):
                closed.append((page_path(lang, slug), closed_date(lang, slug), []))
                continue
            entry = (page_path(lang, slug), p["meta"]["updated"],
                     [(c, page_path(c, slug)) for c in LANG if slug in pages.get(c, {}) and not is_closed(c, slug)])
            key = theme_of.get(slug, "other") if lang == "en" else lang
            groups.setdefault(key, []).append(entry)
        for key, urls in groups.items():
            name = "sitemap-en-%s.xml" % key if lang == "en" else "sitemap-%s.xml" % lang
            write(os.path.join(PUBLIC, name), _urlset(urls))
            files.append((name, max(u[1] for u in urls)))
    if closed:
        write(os.path.join(PUBLIC, "sitemap-closed.xml"), _urlset(closed))
        files.append(("sitemap-closed.xml", max(u[1] for u in closed)))
    idx = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for name, lastmod in files:
        idx.append("  <sitemap><loc>%s/%s</loc><lastmod>%s</lastmod></sitemap>" % (SITE, name, lastmod))
    idx.append("</sitemapindex>\n")
    write(os.path.join(PUBLIC, "sitemap.xml"), "\n".join(idx))
    return [n for n, _ in files]


LLMS_HEADING = "## Answers to common Screen Time questions"


def update_llms(pages, themes, ui):
    p = os.path.join(PUBLIC, "llms.txt")
    with open(p, encoding="utf-8") as f:
        text = f.read()
    k = text.find(LLMS_HEADING)
    if k >= 0:
        text = text[:k]
    text = text.rstrip("\n") + "\n\n" + LLMS_HEADING + "\n\n"
    text += "One page per question, answer first (English; other languages under /<lang>/faq/). Index: %s/faq/\n" % SITE
    en, seen = pages["en"], set()
    groups = [(t["id"], [s for s in t["slugs"] if s in en]) for t in themes]
    for t in themes:
        seen.update(t["slugs"])
    groups.append(("other", sorted(s for s in en if s not in seen)))
    for tid, slugs in groups:
        if not slugs:
            continue
        text += "\n### %s\n\n" % ui["themes"].get(tid, tid)
        for s in slugs:
            m = en[s]["meta"]
            text += "- [%s](%s%s): %s\n" % (m["title"], SITE, page_path("en", s), m["description"])
    write(p, text)


# ---------------------------------------------------------------- main

def main():
    check_only = "--check" in sys.argv
    pages = load_pages()
    if "--langs" in sys.argv:  # publish only finished languages, e.g. --langs en,tr,es
        keep = sys.argv[sys.argv.index("--langs") + 1].split(",")
        pages = {k: v for k, v in pages.items() if k in keep}
    if "--slugs-from" in sys.argv:  # restrict every language to the slugs listed in this file (one per line)
        allow = set(open(sys.argv[sys.argv.index("--slugs-from") + 1], encoding="utf-8").read().split())
        pages = {k: {s: p for s, p in v.items() if s in allow} for k, v in pages.items()}
    if not pages.get("en"):
        die("no English pages in content/en/")
    with open(os.path.join(CONTENT, "themes.json"), encoding="utf-8") as f:
        themes = json.load(f)["themes"]
    for t in themes:
        KNOWN_SLUGS.update(t["slugs"])
    dl = download_url()
    load_closed()

    if check_only:  # parse and render everything, write nothing
        for lang in pages:
            ui = load_ui(lang)
            for slug in sorted(pages[lang]):
                render_page(pages[lang][slug], pages, ui, dl)
            render_hub(lang, pages, ui, themes)
            if has_home(lang):
                render_home(lang, ui, [lang])
        print("check ok: %d pages" % sum(len(v) for v in pages.values()))
        return

    # remove what the previous run generated, so deleted pages do not linger
    if os.path.exists(MANIFEST):
        with open(MANIFEST, encoding="utf-8") as f:
            for rel in f.read().split():
                fp = os.path.join(PUBLIC, rel)
                if os.path.isfile(fp):
                    os.remove(fp)
                    d = os.path.dirname(fp)
                    while d != PUBLIC and os.path.isdir(d) and not os.listdir(d):
                        os.rmdir(d)
                        d = os.path.dirname(d)

    generated, hubs = [], {}
    uis = {lang: load_ui(lang) for lang in LANG if pages.get(lang)}
    homes = [lang for lang in uis if has_home(lang)]
    for lang in homes:
        doc = render_home(lang, uis[lang], homes)
        if lang == "en":
            write(os.path.join(PUBLIC, "index.html"), doc)  # '/' is published only with publish_pages.py --with-home
        else:
            write(out_file(home_path(lang)), doc)
            generated.append(out_file(home_path(lang)))
    for lang in LANG:
        if not pages.get(lang):
            continue
        ui = uis[lang]
        for slug in sorted(pages[lang]):
            path, doc = render_page(pages[lang][slug], pages, ui, dl)
            write(out_file(path), doc)
            generated.append(out_file(path))
        path, doc, lastmod = render_hub(lang, pages, ui, themes)
        write(out_file(path), doc)
        generated.append(out_file(path))
        hubs[lang] = lastmod
    maps = sitemaps(pages, hubs, homes)
    generated += [os.path.join(PUBLIC, m) for m in maps]
    update_llms(pages, themes, load_ui("en"))
    with open(MANIFEST, "w", encoding="utf-8") as f:
        f.write("\n".join(sorted(os.path.relpath(g, PUBLIC) for g in generated)) + "\n")

    n_pages = sum(len(v) for v in pages.values())
    print("languages: %d (%s)" % (len(hubs), " ".join(hubs)))
    print("homepages: %d (%s)" % (len(homes), " ".join(homes)))
    print("question pages: %d, faq hubs: %d, sitemaps: %d + index" % (n_pages, len(hubs), len(maps)))
    print("closed to Google: %d" % sum(is_closed(lang, slug) for lang in pages for slug in pages[lang]))
    print("URLs in sitemaps: %d" % (n_pages + len(hubs) + 2))


if __name__ == "__main__":
    main()
