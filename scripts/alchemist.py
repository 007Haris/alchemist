#!/usr/bin/env python3
"""Alchemist: build, render and check digital product files.

Commands (run with --help for options):
  doctor                  check tools and Python packages
  init NAME               create a product folder in the production directory
  fonts                   list bundled fonts and what styles use
  book BOOK.json          assemble chapters into a designed PDF (and EPUB with --epub)
  pdf HTML -o OUT.pdf     print one HTML file to PDF (TOC page numbers, fillable fields)
  png HTML -o OUT.png     screenshot HTML at a fixed size (covers, thumbnails, previews)
  previews FILE           render PDF/PPTX pages to PNG plus a contact sheet for visual review
  pdf-check PDF           pages, sizes, fonts, blank pages, overflow, links, placeholders
  epub-check EPUB         run EPUBCheck
  xlsx-check XLSX         recalculate in LibreOffice, find formula errors, test inputs
  pptx-check PPTX         overflow, density and font-size checks per slide
  lint FILE...            scan copy for AI tells, placeholders and risky claims
  package DIR             verify a product folder and build the buyer ZIP
"""
import argparse, html, json, os, re, shutil, subprocess, sys, tempfile, uuid, zipfile
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
VENV_PY = SKILL / ".venv" / "bin" / "python"
if Path(sys.prefix).resolve() != (SKILL / ".venv").resolve() and VENV_PY.exists() and not os.environ.get("ALCHEMIST_NO_VENV"):
    os.execv(str(VENV_PY), [str(VENV_PY), __file__, *sys.argv[1:]])

DESIGN, FONTS = SKILL / "design", SKILL / "assets" / "fonts"
PRODUCTION = Path(os.environ.get("ALCHEMIST_OUT", Path.home() / "EscaNor" / "Alchemist-Production"))
EPUBCHECK = next(iter(sorted((SKILL / "tools").glob("epubcheck-*/epubcheck.jar"))), None)
TRIMS = {"6x9": ("6in", "9in"), "5.5x8.5": ("5.5in", "8.5in"), "7x10": ("7in", "10in"), "8.5x11": ("8.5in", "11in"),
         "letter": ("8.5in", "11in"), "a4": ("210mm", "297mm"), "a5": ("148mm", "210mm"),
         "letter-landscape": ("11in", "8.5in"), "a4-landscape": ("297mm", "210mm")}


def die(msg, code=1):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(code)


def run(cmd, timeout=180, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, **kw)


def find_chrome():
    env = os.environ.get("ALCHEMIST_CHROME")
    if env:
        return env
    for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        if shutil.which(n):
            return shutil.which(n)
    mac = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if os.path.exists(mac):
        return mac
    die("Chrome or Chromium not found. Install it or set ALCHEMIST_CHROME.", 2)


def soffice():
    s = shutil.which("soffice") or shutil.which("libreoffice")
    if not s:
        die("LibreOffice (soffice) not found. Install it for spreadsheet and slide checks.", 2)
    return s


def chrome(args, timeout=180):
    with tempfile.TemporaryDirectory(prefix="alchemist-chrome-") as prof:
        r = run([find_chrome(), "--headless=new", f"--user-data-dir={prof}", "--no-first-run", "--hide-scrollbars",
                 "--allow-file-access-from-files", "--disable-gpu", "--run-all-compositor-stages-before-draw",
                 "--virtual-time-budget=2500", *os.environ.get("ALCHEMIST_CHROME_ARGS", "").split(), *args],
                timeout=timeout)
    return r


# ---------------------------------------------------------------- design system

def load_styles():
    return json.loads((DESIGN / "styles.json").read_text())


WEIGHTS = {"Thin": 100, "ExtraLight": 200, "Light": 300, "Regular": 400, "Italic": 400, "Medium": 500, "SemiBold": 600,
           "Bold": 700, "ExtraBold": 800, "Black": 900}


def weight_of(f):
    m = re.search(r"-(Thin|ExtraLight|Light|Regular|Medium|SemiBold|Bold|ExtraBold|Black|Italic)(Italic)?$", f.stem)
    return WEIGHTS.get(m.group(1), 400) if m else 400


def font_faces(families):
    """@font-face rules for bundled OFL fonts, by family name."""
    out = []
    for fam in families:
        d = FONTS / fam.lower().replace(" ", "")
        if not d.is_dir():
            continue
        for f in sorted(d.glob("*.ttf")):
            italic = "Italic" in f.stem
            w = weight_of(f)
            out.append(f'@font-face{{font-family:"{fam}";src:url("{f.as_uri()}") format("truetype");'
                       f'font-weight:{w};font-style:{"italic" if italic else "normal"};font-display:block}}')
    return "\n".join(out)


def style_css(style, trim=None, running_title=""):
    """CSS variables for one preset (name in styles.json, or a dict for a custom system)."""
    st = style if isinstance(style, dict) else load_styles().get(style)
    if st is None:
        die(f"unknown style {style!r}. Pick one from design/styles.json or pass a dict.")
    p = st["palette"]
    v = [f"--{k}:{val}" for k, val in p.items()]
    v += [f'--display:"{st["display"]}",{st.get("display_fallback", "serif")}',
          f'--body:"{st["text"]}",{st.get("text_fallback", "serif")}',
          f'--mono:"{st.get("mono", "IBM Plex Mono")}",monospace',
          f'--radius:{st.get("radius", "4px")}', f'--display-weight:{st.get("display_weight", 600)}',
          f'--heading-case:{st.get("heading_case", "none")}', f'--display-tracking:{st.get("display_tracking", "-0.01em")}']
    css = [font_faces({st["display"], st["text"], st.get("mono", "IBM Plex Mono")}), ":root{" + ";".join(v) + "}"]
    if trim:
        m = re.fullmatch(r"(\d+(?:\.\d+)?)x(\d+(?:\.\d+)?)", trim)
        if trim not in TRIMS and not m:
            die(f"unknown trim {trim!r}. Use {', '.join(TRIMS)} or WxH in inches, e.g. 8x10.")
        w, h = TRIMS.get(trim) or (f"{m.group(1)}in", f"{m.group(2)}in")
        css.append(f"@page{{size:{w} {h}}} :root{{--trim-w:{w};--trim-h:{h}}}")
    if running_title:
        t = running_title.replace('"', '\\"')
        css.append(f'@page body:left{{@top-left{{content:"{t}"}}}} @page body:right{{@top-right{{content:"{t}"}}}}')
    return "\n".join(css)


def base_css():
    return (DESIGN / "base.css").read_text()


# ---------------------------------------------------------------- HTML -> PDF

def print_pdf(html_path, out):
    r = chrome(["--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={out}",
                Path(html_path).resolve().as_uri()])
    if not Path(out).exists() or Path(out).stat().st_size == 0:
        die(f"Chrome did not write {out}\n{r.stderr[-800:]}")


def fill_toc(html_text, pdf):
    """Write the real page number of each TOC target into <span class="pg" data-for="ID">."""
    import pymupdf
    pages = {}
    with pymupdf.open(pdf) as d:
        for pno, page in enumerate(d):
            for ln in page.get_links():
                if ln.get("nameddest") and ln.get("page", -1) >= 0:
                    pages.setdefault(ln["nameddest"], ln["page"] + 1)
    def rep(m):
        return f'{m.group(1)}{pages.get(m.group(2), "")}</span>'
    return re.sub(r'(<span class="pg" data-for="([^"]+)"[^>]*>)[^<]*</span>', rep, html_text), pages


def make_fillable(pdf):
    """Turn links to https://fill.field/NAME (text) or https://fill.check/NAME (checkbox) into form widgets.
    Rects for the same NAME on a page merge into one widget (Chrome splits wrapped links)."""
    import pymupdf
    n = 0
    d = pymupdf.open(pdf)
    seen = set()
    for page in d:
        groups = {}
        for ln in page.get_links():
            m = re.match(r"https://fill\.(field|check)/([\w.-]+)", ln.get("uri") or "")
            if not m:
                continue
            key = (m.group(1), m.group(2))
            groups[key] = groups[key] | ln["from"] if key in groups else pymupdf.Rect(ln["from"])
            page.delete_link(ln)
        for (kind, name), rect in groups.items():
            fname = name if name not in seen else f"{name}_p{page.number + 1}"
            seen.add(name)
            w = pymupdf.Widget()
            w.rect, w.field_name = rect, fname
            if kind == "check":
                w.field_type = pymupdf.PDF_WIDGET_TYPE_CHECKBOX
            else:
                w.field_type, w.text_fontsize = pymupdf.PDF_WIDGET_TYPE_TEXT, 0
                if rect.height > 30:
                    w.field_flags = pymupdf.PDF_TX_FIELD_IS_MULTILINE
            w.border_width, w.fill_color = 0, None
            page.add_widget(w)
            n += 1
    tmp = str(pdf) + ".tmp"
    d.save(tmp, garbage=3, deflate=True)
    d.close()
    os.replace(tmp, pdf)
    return n


STYLE_TOKEN = re.compile(r"/\*\s*alchemist\s+style=([\w-]+)(?:\s+trim=([\w.-]+))?\s*\*/")


def expand_style(html_path, override=None):
    """Replace /* alchemist style=NAME trim=letter */ inside <style> with the style + base CSS.
    override swaps the style name. Returns the path to render (a hidden sibling file when expanded,
    so relative URLs still work)."""
    html_path = Path(html_path).resolve()
    text = html_path.read_text()
    if not STYLE_TOKEN.search(text):
        return html_path
    text = STYLE_TOKEN.sub(lambda m: style_css(override or m.group(1), m.group(2)) + base_css(), text)
    out = html_path.with_name(f".{html_path.stem}.styled.html")
    out.write_text(text)
    return out


def build_pdf(html_path, out, fillable=False):
    orig, out = Path(html_path).resolve(), Path(out)
    html_path = expand_style(orig)
    try:
        return _build_pdf(html_path, out, fillable)
    finally:
        if html_path != orig:
            html_path.unlink()


def _build_pdf(html_path, out, fillable):
    out.parent.mkdir(parents=True, exist_ok=True)
    text = html_path.read_text()
    if 'class="pg"' in text:
        tmp1 = out.with_suffix(".pass1.pdf")
        print_pdf(html_path, tmp1)
        text2, pages = fill_toc(text, tmp1)
        tmp1.unlink()
        filled = html_path.with_name(html_path.stem + ".toc.html")
        filled.write_text(text2)
        print_pdf(filled, out)
        filled.unlink()
        missing = re.findall(r'<span class="pg" data-for="([^"]+)"[^>]*></span>', text2)
        if missing:
            print(f"warning: TOC targets not found: {', '.join(missing[:8])}", file=sys.stderr)
    else:
        print_pdf(html_path, out)
    paint_paper(out, Path(html_path).read_text())
    if fillable:
        print(f"fillable fields: {make_fillable(out)}")
    return out


def paint_paper(pdf, html_text):
    """Chrome leaves page margins white; paint the style's --paper colour under every page."""
    m = re.search(r"--paper:\s*#([0-9a-fA-F]{6})", html_text)
    if not m or m.group(1).lower() == "ffffff":
        return
    import pymupdf
    rgb = tuple(int(m.group(1)[i:i + 2], 16) / 255 for i in (0, 2, 4))
    d = pymupdf.open(pdf)
    for page in d:
        page.draw_rect(page.rect, color=None, fill=rgb, overlay=False)
    tmp = str(pdf) + ".tmp"
    d.save(tmp, garbage=3, deflate=True)
    d.close()
    os.replace(tmp, pdf)


# ---------------------------------------------------------------- book assembly

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60] or "item"


def read_fragment(path):
    t = Path(path).read_text()
    m = re.search(r"<body[^>]*>(.*)</body>", t, re.S | re.I)
    return m.group(1) if m else t


def chapter_meta(frag, i):
    h = re.search(r"<h1([^>]*)>(.*?)</h1>", frag, re.S | re.I)
    title = re.sub(r"<[^>]+>", "", h.group(2)).strip() if h else f"Chapter {i}"
    return title, f"ch{i}-{slug(title)}"


def assemble_book(cfg, root):
    """Return (html, chapters) for the print edition."""
    style, title = cfg["style"], cfg["title"]
    css = [style_css(style, cfg.get("trim", "6x9"), cfg.get("running_title", title)), base_css()]
    for extra in cfg.get("css", []):
        css.append((root / extra).read_text())
    parts, toc, chapters = [], [], []
    if cfg.get("cover"):
        cov = root / cfg["cover"]
        if cov.suffix.lower() in (".png", ".jpg", ".jpeg"):
            parts.append(f'<section class="cover-page full-bleed"><img src="{cov.resolve().as_uri()}" alt="Cover"/></section>')
        else:
            parts.append(f'<section class="cover-page full-bleed">{read_fragment(cov)}</section>')
    sub = f'<p class="tp-sub">{html.escape(cfg["subtitle"])}</p>' if cfg.get("subtitle") else ""
    parts.append(f'<section class="title-page"><h1 class="tp-title">{html.escape(title)}</h1>{sub}' +
                 (f'<p class="tp-author">{html.escape(cfg["author"])}</p>' if cfg.get("author") else "") + '</section>')
    year = cfg.get("year", datetime.now().year)
    legal = cfg.get("copyright") or (
        f"Copyright © {year}{(' ' + html.escape(cfg['author'])) if cfg.get('author') else ''}. All rights reserved.<br/>"
        "This product is for personal use by the purchaser. Do not resell, share or redistribute it.")
    notes = "".join(f"<p>{n}</p>" for n in cfg.get("notices", []))
    parts.append(f'<section class="copyright-page"><div><p>{legal}</p>{notes}</div></section>')
    body = []
    for i, ch in enumerate(cfg["chapters"], 1):
        f = ch if isinstance(ch, str) else ch["file"]
        frag = read_fragment(root / f)
        ctitle, cid = chapter_meta(frag, i)
        kind = "" if isinstance(ch, str) else ch.get("kind", "")
        label = "" if isinstance(ch, str) else ch.get("label", "")
        chapters.append({"title": ctitle, "id": cid, "frag": frag, "kind": kind})
        lbl = f'<span class="toc-num">{html.escape(label)}</span>' if label else ""
        toc.append(f'<li class="toc-{kind or "chapter"}"><a href="#{cid}">{lbl}<span class="toc-title">{html.escape(ctitle)}</span>'
                   f'<span class="toc-dots"></span><span class="pg" data-for="{cid}"></span></a></li>')
        body.append(f'<section class="chapter {kind}" id="{cid}">{frag}</section>')
    parts.append(f'<section class="toc-page"><h2 class="toc-head">{html.escape(cfg.get("toc_title", "Contents"))}</h2>'
                 f'<ol class="toc">{"".join(toc)}</ol></section>')
    parts.append('<div class="body-matter">' + "".join(body) + "</div>")
    doc = (f'<!doctype html><html lang="{cfg.get("lang", "en")}"><head><meta charset="utf-8"/><title>{html.escape(title)}</title>'
           f'<style>{"".join(css)}</style></head><body class="book">{"".join(parts)}</body></html>')
    return doc, chapters


VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class XHTML(HTMLParser):
    """Re-serialize loose HTML as well-formed XHTML for EPUB."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.stack = [], []

    SVG_CASE = {k.lower(): k for k in ("viewBox", "preserveAspectRatio", "gradientUnits", "gradientTransform",
                                        "patternUnits", "clipPathUnits", "textLength", "lengthAdjust", "stdDeviation",
                                        "linearGradient", "radialGradient", "clipPath", "foreignObject", "textPath",
                                        "markerWidth", "markerHeight", "refX", "refY", "pathLength")}

    def _attrs(self, attrs, tag=""):
        attrs = [(self.SVG_CASE.get(k, k), v) for k, v in attrs]
        if tag == "svg" and not any(k == "xmlns" for k, _ in attrs):
            attrs.append(("xmlns", "http://www.w3.org/2000/svg"))
        return "".join(f' {k}="{html.escape(v if v is not None else k, quote=True)}"' for k, v in attrs)

    def handle_starttag(self, tag, attrs):
        return self._start(self.SVG_CASE.get(tag, tag), attrs)

    def _start(self, tag, attrs):
        if tag in VOID:
            self.out.append(f"<{tag}{self._attrs(attrs, tag)}/>")
        else:
            self.out.append(f"<{tag}{self._attrs(attrs, tag)}>")
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        tag = self.SVG_CASE.get(tag, tag)
        self.out.append(f"<{tag}{self._attrs(attrs, tag)}/>" if tag in VOID else f"<{tag}{self._attrs(attrs, tag)}></{tag}>")

    def handle_endtag(self, tag):
        tag = self.SVG_CASE.get(tag, tag)
        if tag in VOID or tag not in self.stack:
            return
        while self.stack:
            t = self.stack.pop()
            self.out.append(f"</{t}>")
            if t == tag:
                break

    def handle_data(self, data):
        self.out.append(html.escape(data, quote=False))

    def close_all(self):
        while self.stack:
            self.out.append(f"</{self.stack.pop()}>")
        return "".join(self.out)


def xhtml(frag):
    p = XHTML()
    p.feed(frag)
    p.close()
    return p.close_all()


def build_epub(cfg, root, chapters, out, cover_png=None):
    st = cfg["style"] if isinstance(cfg["style"], dict) else load_styles()[cfg["style"]]
    lang, title, ident = cfg.get("lang", "en"), cfg["title"], cfg.get("isbn") or f"urn:uuid:{uuid.uuid4()}"
    modified = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    p = st["palette"]
    fonts = []
    for fam in {st["display"], st["text"]}:
        d = FONTS / fam.lower().replace(" ", "")
        keep = re.compile(r"-(Regular|RegularItalic|Italic|Bold|BoldItalic|SemiBold)$")
        fonts += [(fam, f) for f in sorted(d.glob("*.ttf")) if keep.search(f.stem)] if d.is_dir() else []
    # OCF dislikes [ ] , in names, so fonts are renamed font0.ttf, font1.ttf ...
    faces = "".join(f'@font-face{{font-family:"{fam}";src:url("fonts/font{i}.ttf");font-style:{"italic" if "Italic" in f.stem else "normal"};'
                    f'font-weight:{weight_of(f)}}}'
                    for i, (fam, f) in enumerate(fonts))
    css = faces + (DESIGN / "epub.css").read_text().replace("VAR_TEXT", p["text"]).replace("VAR_ACCENT", p["accent"]) \
        .replace("VAR_PRIMARY", p["primary"]).replace("VAR_MUTED", p["muted"]).replace("VAR_SURFACE", p["surface"]) \
        .replace("VAR_BORDER", p["border"]).replace("VAR_DISPLAY", st["display"]).replace("VAR_BODY", st["text"])
    head = lambda t: (f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" '
                      f'xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{lang}" lang="{lang}"><head><meta charset="utf-8"/>'
                      f'<title>{html.escape(t)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head>')
    out = Path(out)
    with zipfile.ZipFile(out, "w") as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        zw = lambda n, s: z.writestr(n, s, compress_type=zipfile.ZIP_DEFLATED)
        zw("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
           '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
        manifest, spine = [], []
        zw("OEBPS/style.css", css)
        manifest.append('<item id="css" href="style.css" media-type="text/css"/>')
        for i, (fam, f) in enumerate(fonts):
            z.write(f, f"OEBPS/fonts/font{i}.ttf", compress_type=zipfile.ZIP_DEFLATED)
            manifest.append(f'<item id="font{i}" href="fonts/font{i}.ttf" media-type="font/ttf"/>')
        if cover_png:
            z.write(cover_png, "OEBPS/cover.png")
            manifest.append('<item id="cover-img" href="cover.png" media-type="image/png" properties="cover-image"/>')
            zw("OEBPS/cover.xhtml", head("Cover") + f'<body class="cover"><img src="cover.png" alt="{html.escape(title)}"/></body></html>')
            manifest.append('<item id="cover" href="cover.xhtml" media-type="application/xhtml+xml"/>')
            spine.append('<itemref idref="cover" linear="yes"/>')
        year = cfg.get("year", datetime.now().year)
        sub = f"<p class='tp-sub'>{html.escape(cfg['subtitle'])}</p>" if cfg.get("subtitle") else ""
        zw("OEBPS/title.xhtml", head(title) + f'<body class="title-page"><h1>{html.escape(title)}</h1>{sub}' +
           (f'<p class="tp-author">{html.escape(cfg["author"])}</p>' if cfg.get("author") else "") +
           f'<p class="legal">Copyright © {year}{(" " + html.escape(cfg["author"])) if cfg.get("author") else ""}. All rights reserved.</p></body></html>')
        manifest.append('<item id="title" href="title.xhtml" media-type="application/xhtml+xml"/>')
        manifest.append('<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>')
        spine += ['<itemref idref="title"/>', '<itemref idref="nav"/>']
        nav = []
        images = {}
        for i, ch in enumerate(chapters, 1):
            frag = ch["frag"]
            for src in set(re.findall(r'<img[^>]+src="([^"]+)"', frag)):
                if src.startswith(("http:", "https:", "data:")):
                    continue
                pth = (root / src.replace("file://", "")).resolve() if not src.startswith("file://") else Path(src[7:])
                if pth.exists():
                    name = f"img/{len(images)}{pth.suffix.lower()}"
                    images[name] = pth
                    frag = frag.replace(f'src="{src}"', f'src="{name}"')
            name = f"ch{i:02d}.xhtml"
            zw(f"OEBPS/{name}", head(ch["title"]) + f'<body><section epub:type="chapter" id="{ch["id"]}">{xhtml(frag)}</section></body></html>')
            props = ' properties="svg"' if "<svg" in frag else ""
            manifest.append(f'<item id="c{i}" href="{name}" media-type="application/xhtml+xml"{props}/>')
            spine.append(f'<itemref idref="c{i}"/>')
            nav.append(f'<li><a href="{name}">{html.escape(ch["title"])}</a></li>')
        mt = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml"}
        for i, (name, pth) in enumerate(images.items()):
            z.write(pth, f"OEBPS/{name}")
            manifest.append(f'<item id="img{i}" href="{name}" media-type="{mt.get(pth.suffix.lower(), "image/png")}"/>')
        zw("OEBPS/nav.xhtml", head("Contents") + '<body><nav epub:type="toc" id="toc"><h1>Contents</h1><ol>'
           + "".join(nav) + "</ol></nav></body></html>")
        desc = f"<dc:description>{html.escape(cfg['description'])}</dc:description>" if cfg.get("description") else ""
        zw("OEBPS/content.opf", f'<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" '
           f'unique-identifier="bookid" xml:lang="{lang}"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
           f'<dc:identifier id="bookid">{html.escape(ident)}</dc:identifier><dc:title>{html.escape(title)}</dc:title>'
           f'<dc:language>{lang}</dc:language>{("<dc:creator>" + html.escape(cfg["author"]) + "</dc:creator>") if cfg.get("author") else ""}{desc}'
           f'<meta property="dcterms:modified">{modified}</meta>'
           + ('<meta name="cover" content="cover-img"/>' if cover_png else "")
           + f'</metadata><manifest>{"".join(manifest)}</manifest><spine>{"".join(spine)}</spine></package>')
    return out


def cmd_book(a):
    cfg_path = Path(a.config).resolve()
    cfg, root = json.loads(cfg_path.read_text()), cfg_path.parent
    out_dir = Path(a.out or root / "dist")
    out_dir.mkdir(parents=True, exist_ok=True)
    name = cfg.get("filename") or slug(cfg["title"])
    if cfg.get("cover"):
        cov = root / cfg["cover"]
        if not cov.exists():
            src_html = cov.with_suffix(".html")
            if cov.suffix.lower() == ".png" and src_html.exists():
                shot(src_html, cov, 1600, 2400, 1, cfg=cfg)
                print(f"cover rendered: {cov}")
            else:
                print(f"warning: cover {cov} missing; building without a cover", file=sys.stderr)
                cfg["cover"] = None
    if a.fillable:
        cfg["fillable"] = True
    doc, chapters = assemble_book(cfg, root)
    src = root / f".{name}.print.html"
    src.write_text(doc)
    pdf = build_pdf(src, out_dir / f"{name}.pdf", fillable=cfg.get("fillable", False))
    if not a.keep:
        src.unlink()
    print(f"pdf: {pdf}")
    if a.epub:
        cover_png = None
        if cfg.get("cover"):
            cov = root / cfg["cover"]
            if cov.suffix.lower() == ".png":
                cover_png = cov
            else:
                cover_png = out_dir / f".{name}.cover.png"
                shot(cov, cover_png, 1600, 2400, 1, cfg=cfg)
        epub = build_epub(cfg, root, chapters, out_dir / f"{name}.epub", cover_png)
        if cover_png and cover_png.name.startswith("."):
            cover_png.unlink()
        print(f"epub: {epub}")
        if EPUBCHECK:
            ok, msg = epubcheck(epub)
            print("epubcheck: " + ("pass" if ok else "FAIL\n" + msg))


# ---------------------------------------------------------------- screenshots

def shot(html_path, out, w, h, scale=1, wrap=False, cfg=None):
    """Screenshot HTML at w x h CSS px. wrap=True puts a fragment inside the style's page shell."""
    html_path, out = Path(html_path).resolve(), Path(out).resolve()
    src = html_path
    if wrap or html_path.suffix not in (".html", ".htm") or "<html" not in html_path.read_text()[:500].lower():
        style = (cfg or {}).get("style") or "editorial-minimal"
        doc = (f'<!doctype html><html><head><meta charset="utf-8"/><style>{style_css(style)}{base_css()}'
               f'html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden}}</style></head>'
               f'<body class="canvas">{read_fragment(html_path)}</body></html>')
        src = html_path.with_name(f".{html_path.stem}.shot.html")
        src.write_text(doc)
    else:
        src = expand_style(html_path, (cfg or {}).get("style"))
    out.parent.mkdir(parents=True, exist_ok=True)
    r = chrome([f"--window-size={w},{h}", f"--force-device-scale-factor={scale}", f"--screenshot={out}", src.as_uri()])
    if src != html_path:
        src.unlink()
    if not out.exists():
        die(f"screenshot failed: {r.stderr[-600:]}")
    return out


def check_images(html_path):
    """Exit if the HTML points at local images that do not exist (Chrome would render them as blanks)."""
    base = Path(html_path).resolve().parent
    text = Path(html_path).read_text(errors="ignore")
    missing = []
    for src in re.findall(r'<img[^>]+src="([^"]+)"', text) + re.findall(r'url\([\'"]?([^)\'"]+)', text):
        if src.startswith(("http:", "https:", "data:", "#")):
            continue
        f = Path(src[7:]) if src.startswith("file://") else base / src
        if not f.exists():
            missing.append(src)
    if missing:
        sys.exit(f"error: {html_path}: missing images: {', '.join(sorted(set(missing))[:6])}")


def cmd_png(a):
    check_images(a.html)
    w, h = map(int, a.size.lower().split("x"))
    cfg = {"style": a.style} if a.style else None
    out = shot(a.html, a.out, w, h, a.scale, cfg=cfg)
    from PIL import Image
    im = Image.open(out)
    if a.jpeg:
        j = out.with_suffix(".jpg")
        im.convert("RGB").save(j, quality=92, dpi=(72, 72))
        out.unlink()
        out = j
    else:
        im.save(out, dpi=(72, 72))
    print(f"{out} {im.size[0]}x{im.size[1]}")


# ---------------------------------------------------------------- previews

def pdf_to_pngs(pdf, out_dir, pages=None, dpi=110):
    import pymupdf
    out_dir.mkdir(parents=True, exist_ok=True)
    files = []
    with pymupdf.open(pdf) as d:
        idx = range(len(d)) if not pages else [p - 1 for p in pages if 0 < p <= len(d)]
        for i in idx:
            f = out_dir / f"page-{i + 1:03d}.png"
            d[i].get_pixmap(dpi=dpi).save(f)
            files.append(f)
    return files


def contact_sheet(files, out, cols=4, cell=360):
    from PIL import Image, ImageDraw
    ims = [Image.open(f) for f in files]
    rows = (len(ims) + cols - 1) // cols
    th = max(int(cell * im.height / im.width) for im in ims)
    sheet = Image.new("RGB", (cols * (cell + 16) + 16, rows * (th + 40) + 16), "#e9e7e2")
    dr = ImageDraw.Draw(sheet)
    for i, (f, im) in enumerate(zip(files, ims)):
        im = im.convert("RGB")
        im.thumbnail((cell, th))
        x, y = 16 + (i % cols) * (cell + 16), 16 + (i // cols) * (th + 40)
        sheet.paste(im, (x, y))
        dr.text((x, y + th + 6), Path(f).stem, fill="#333")
    sheet.save(out)
    return out


def parse_pages(s):
    if not s or s == "all":
        return None
    pages = []
    for part in s.split(","):
        if "-" in part:
            a, b = part.split("-")
            pages += range(int(a), int(b) + 1)
        else:
            pages.append(int(part))
    return pages


def cmd_previews(a):
    src = Path(a.file).resolve()
    out = Path(a.out or src.parent / f"{src.stem}-previews")
    pdf = src
    if src.suffix.lower() in (".pptx", ".docx", ".xlsx"):
        pdf = office_to_pdf(src, out)
    files = pdf_to_pngs(pdf, out, parse_pages(a.pages), a.dpi)
    sheet = contact_sheet(files, out / "contact-sheet.png", cols=a.cols)
    print(f"{len(files)} pages -> {out}\ncontact sheet: {sheet}")


def office_to_pdf(src, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="alchemist-lo-") as prof:
        r = run([soffice(), f"-env:UserInstallation=file://{prof}", "--headless", "--convert-to", "pdf",
                 "--outdir", str(out_dir), str(src)], timeout=240)
    pdf = out_dir / (src.stem + ".pdf")
    if not pdf.exists():
        die(f"LibreOffice could not convert {src.name}: {r.stderr[-500:]}")
    return pdf


# ---------------------------------------------------------------- checks

PLACEHOLDER = re.compile(r"lorem ipsum|\bTODO\b|\bTBD\b|\bTK\b|\{\{|\}\}|\[insert|\[your |xxx+|placeholder|undefined|NaN\b", re.I)


def cmd_pdf_check(a):
    import pymupdf
    pdf = Path(a.pdf)
    rep = {"file": str(pdf), "errors": [], "warnings": []}
    E, W = rep["errors"].append, rep["warnings"].append
    try:
        d = pymupdf.open(pdf)
    except Exception as e:
        die(f"cannot open PDF: {e}")
    rep["pages"] = len(d)
    sizes = {(round(p.rect.width), round(p.rect.height)) for p in d}
    rep["page_sizes_pt"] = sorted(sizes)
    if len(sizes) > 1 and not a.mixed:
        W(f"mixed page sizes: {sorted(sizes)}")
    if a.size:
        w, h = TRIMS.get(a.size, (None, None))
        conv = lambda s: float(s[:-2]) * (72 if s.endswith("in") else 72 / 25.4)
        if w and any(abs(pw - conv(w)) > 2 or abs(ph - conv(h)) > 2 for pw, ph in sizes):
            E(f"page size is not {a.size}")
    fonts = {}
    for p in d:
        for f in p.get_fonts():
            fonts[f[3] or f[4]] = f[2]
    rep["type3_fonts"] = sum(1 for t in fonts.values() if t == "Type3")
    rep["fonts"] = sorted(fonts)
    if rep["type3_fonts"]:
        W(f"{rep['type3_fonts']} Type3 fonts (usually a variable font; use the static files in assets/fonts)")
    for p in d:
        for f in p.get_fonts():
            if f[1] == "n/a" and f[2] != "Type3":
                E(f"font not embedded: {f[3]}")
                break
    margin = a.margin * 72
    blank, overflow, ph, broken = [], [], [], []
    for p in d:
        txt = p.get_text()
        if not txt.strip() and not p.get_images() and len(p.get_drawings()) < 3:
            blank.append(p.number + 1)
        if "�" in txt:
            E(f"page {p.number + 1}: replacement glyph (missing character)")
        for m in PLACEHOLDER.finditer(txt):
            ph.append(f"p{p.number + 1}: {m.group(0)!r}")
        if margin:
            R = p.rect
            for b in p.get_text("blocks"):
                x0, y0, x1, y1 = b[:4]
                if x0 < -1 or y0 < -1 or x1 > R.width + 1 or y1 > R.height + 1:
                    overflow.append(f"p{p.number + 1}: text off page: {b[4][:40]!r}")
                elif (x0 < margin * 0.5 or x1 > R.width - margin * 0.5) and p.number + 1 not in a.bleed_pages:
                    overflow.append(f"p{p.number + 1}: text within {margin * 0.5 / 72:.2f}in of edge: {b[4][:40]!r}")
        for ln in p.get_links():
            if ln["kind"] == pymupdf.LINK_GOTO and not (0 <= ln.get("page", -1) < len(d)):
                broken.append(f"p{p.number + 1}: internal link to missing page")
            if ln["kind"] == pymupdf.LINK_NAMED and ln.get("page", -1) < 0:
                broken.append(f"p{p.number + 1}: unresolved link #{ln['nameddest']}")
    rep["links_external"] = sorted({ln.get("uri") for p in d for ln in p.get_links() if ln.get("uri")})
    rep["form_fields"] = sum(1 for p in d for _ in p.widgets())
    dead = [u for u in rep["links_external"] if re.match(r"https://fill\.(field|check)/", u)]
    if dead:
        E(f"{len(dead)} fill links were not converted to form fields (build with --fillable or set \"fillable\": true): {dead[:5]}")
    if blank:
        (E if not a.allow_blank else W)(f"blank pages: {blank}")
    if overflow:
        E(f"{len(overflow)} overflow/edge issues: " + "; ".join(overflow[:10]))
    if ph:
        E("placeholder text: " + "; ".join(ph[:10]))
    if broken:
        E("; ".join(broken[:10]))
    if not d.get_toc() and len(d) > 12:
        W("no PDF bookmarks/outline")
    print(json.dumps(rep, indent=1))
    sys.exit(1 if rep["errors"] else 0)


def epubcheck(epub):
    if not EPUBCHECK:
        return False, f"EPUBCheck not installed (run: {SKILL}/install.sh)"
    r = run(["java", "-jar", str(EPUBCHECK), "--quiet", str(epub)], timeout=300)
    return r.returncode == 0, (r.stdout + r.stderr).strip()[-3000:]


def cmd_epub_check(a):
    ok, msg = epubcheck(a.epub)
    print("pass" if ok else "FAIL\n" + msg)
    with zipfile.ZipFile(a.epub) as z:
        names = z.namelist()
        print(f"files: {len(names)}; first entry: {names[0]}; chapters: {sum(n.endswith('.xhtml') for n in names)}")
    sys.exit(0 if ok else 1)


ERRS = ("#DIV/0!", "#REF!", "#NAME?", "#VALUE!", "#N/A", "#NUM!", "#NULL!", "Err:", "#ERR")


def recalc(src, workdir):
    with tempfile.TemporaryDirectory(prefix="alchemist-lo-") as prof:
        out = workdir / "recalc"
        out.mkdir(exist_ok=True)
        r = run([soffice(), f"-env:UserInstallation=file://{prof}", "--headless", "--calc", "--convert-to", "xlsx",
                 "--outdir", str(out), str(src)], timeout=180)
    f = out / (Path(src).stem + ".xlsx")
    if not f.exists():
        die(f"LibreOffice recalculation failed: {r.stderr[-500:]}")
    return f


def coerce(v):
    try:
        return float(v) if "." in v or "e" in v.lower() else int(v)
    except ValueError:
        return v


def cmd_xlsx_check(a):
    import openpyxl
    src = Path(a.xlsx)
    rep = {"file": str(src), "errors": [], "warnings": [], "sheets": {}}
    wb = openpyxl.load_workbook(src)
    for ws in wb.worksheets:
        f = sum(1 for row in ws.iter_rows() for c in row if isinstance(c.value, str) and c.value.startswith("="))
        rep["sheets"][ws.title] = {"formulas": f, "validations": len(ws.data_validations.dataValidation),
                                   "conditional_formats": len(ws.conditional_formatting), "charts": len(ws._charts),
                                   "protected": ws.protection.sheet, "freeze": ws.freeze_panes}
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and re.search(r"\b(XLOOKUP|LET|LAMBDA|FILTER|UNIQUE|SORT|SEQUENCE|TEXTJOIN)\(", c.value):
                    rep["warnings"].append(f"{ws.title}!{c.coordinate} uses {c.value[:40]} (needs Excel 365; breaks in older Excel/LibreOffice)")
    with tempfile.TemporaryDirectory(prefix="alchemist-x-") as tmp:
        tmp = Path(tmp)
        work = tmp / src.name
        if a.set:
            for s in a.set:
                ref, val = s.split("=", 1)
                sh, cell = ref.split("!")
                wb[sh.strip("'")][cell] = coerce(val)
            wb.save(work)
        else:
            shutil.copy(src, work)
        vals = openpyxl.load_workbook(recalc(work, tmp), data_only=True)
        for ws in vals.worksheets:
            for row in ws.iter_rows():
                for c in row:
                    if isinstance(c.value, str) and c.value.startswith(ERRS):
                        rep["errors"].append(f"{ws.title}!{c.coordinate} = {c.value}")
        for e in a.expect or []:
            ref, want = e.split("=", 1)
            sh, cell = ref.split("!")
            got = vals[sh.strip("'")][cell].value
            w = coerce(want)
            ok = abs(float(got) - w) <= a.tol if isinstance(w, (int, float)) and isinstance(got, (int, float)) else str(got) == str(w)
            (rep.setdefault("passed", []) if ok else rep["errors"]).append(f"{ref}: expected {want}, got {got}")
        for p in a.show or []:
            sh, cell = p.split("!")
            rep.setdefault("values", {})[p] = vals[sh.strip("'")][cell].value
    print(json.dumps(rep, indent=1, default=str))
    sys.exit(1 if rep["errors"] else 0)


def cmd_pptx_check(a):
    from pptx import Presentation
    from pptx.util import Emu
    prs = Presentation(a.pptx)
    rep = {"file": a.pptx, "slides": len(prs.slides), "errors": [], "warnings": [],
           "size_in": [round(Emu(prs.slide_width).inches, 2), round(Emu(prs.slide_height).inches, 2)]}
    sw, sh = prs.slide_width, prs.slide_height
    for i, s in enumerate(prs.slides, 1):
        words = 0
        for shp in s.shapes:
            if shp.left is not None and (shp.left < 0 or shp.top < 0 or shp.left + shp.width > sw + 9525 or shp.top + shp.height > sh + 9525):
                rep["errors"].append(f"slide {i}: shape '{shp.name}' extends off slide")
            if not shp.has_text_frame:
                continue
            tf = shp.text_frame
            text = tf.text.strip()
            if shp.is_placeholder and not text:
                rep["warnings"].append(f"slide {i}: empty placeholder '{shp.name}'")
            words += len(text.split())
            sizes = [r.font.size.pt for p in tf.paragraphs for r in p.runs if r.font.size]
            if sizes and min(sizes) < a.min_pt:
                rep["warnings"].append(f"slide {i}: text at {min(sizes)}pt (< {a.min_pt}pt)")
            if text and shp.width and shp.height:
                pt = max(sizes) if sizes else 18
                cpl = max(1, Emu(shp.width).pt / (pt * 0.52))
                lines = sum(max(1, -(-len(p.text) // int(cpl))) for p in tf.paragraphs)
                if lines * pt * 1.2 > Emu(shp.height).pt * 1.08 and not tf.auto_size:
                    rep["errors"].append(f"slide {i}: text likely overflows '{shp.name}' ({lines} lines at {pt}pt)")
            if PLACEHOLDER.search(text):
                rep["errors"].append(f"slide {i}: placeholder text in '{shp.name}'")
        if words > a.max_words:
            rep["warnings"].append(f"slide {i}: {words} words (> {a.max_words})")
        if not s.has_notes_slide or not s.notes_slide.notes_text_frame.text.strip():
            rep.setdefault("no_notes", []).append(i)
    print(json.dumps(rep, indent=1))
    sys.exit(1 if rep["errors"] else 0)


def lint_text(text):
    words = json.loads((SKILL / "references" / "tells.json").read_text())
    low = text.lower()
    n = max(1, len(re.findall(r"\w+", text)))
    hits = {}
    for w in words["words"] + words["phrases"]:
        c = len(re.findall(r"\b" + re.escape(w) + r"\b", low))
        if c:
            hits[w] = c
    claims = [m.group(0) for p in words["claims"] for m in re.finditer(p, text, re.I)]
    return {"words": n, "tells": hits, "em_dashes_per_1000": round(text.count("—") * 1000 / n, 1),
            "exclamations": text.count("!"), "placeholders": [m.group(0) for m in PLACEHOLDER.finditer(text)][:20],
            "risky_claims": claims[:20]}


def file_text(f):
    f = Path(f)
    if f.suffix.lower() == ".pdf":
        import pymupdf
        with pymupdf.open(f) as d:
            return "\n".join(p.get_text() for p in d)
    t = f.read_text(errors="replace")
    if f.suffix.lower() in (".html", ".htm", ".xhtml"):
        t = re.sub(r"<style.*?</style>|<script.*?</script>", " ", t, flags=re.S | re.I)
        t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return t


def cmd_lint(a):
    fail = False
    for f in a.files:
        r = lint_text(file_text(f))
        bad = sum(r["tells"].values()) > max(2, r["words"] // 800) or r["em_dashes_per_1000"] > 3 or r["placeholders"] or r["risky_claims"]
        fail |= bool(bad)
        print(json.dumps({"file": f, "verdict": "REVISE" if bad else "ok", **r}, ensure_ascii=False))
    sys.exit(1 if fail else 0)


SECRET = re.compile(r"(sk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|AIza[0-9A-Za-z_-]{35}|-----BEGIN [A-Z ]*PRIVATE KEY)")
COVER_BAD = set("#$_+&;:%")


def cmd_package(a):
    from PIL import Image
    root = Path(a.dir).resolve()
    rep = {"product": root.name, "errors": [], "warnings": [], "deliverables": []}
    E, W = rep["errors"].append, rep["warnings"].append
    pf = root / "product-files"
    files = [f for f in pf.rglob("*") if f.is_file() and not f.name.startswith(".")] if pf.is_dir() else []
    if not files:
        E("product-files/ is empty or missing")
    for f in files:
        ext, size = f.suffix.lower(), f.stat().st_size
        rep["deliverables"].append(f"{f.relative_to(root)} ({size // 1024} KB)")
        if size == 0:
            E(f"empty file {f.name}")
            continue
        try:
            if ext == ".pdf":
                import pymupdf
                with pymupdf.open(f) as d:
                    if len(d) == 0:
                        E(f"{f.name}: no pages")
                    if any(PLACEHOLDER.search(p.get_text()) for p in d):
                        E(f"{f.name}: placeholder text")
            elif ext == ".xlsx":
                import openpyxl
                openpyxl.load_workbook(f)
            elif ext == ".pptx":
                from pptx import Presentation
                Presentation(f)
            elif ext == ".docx":
                zipfile.ZipFile(f).testzip()
            elif ext == ".epub":
                with zipfile.ZipFile(f) as z:
                    if z.namelist()[0] != "mimetype":
                        E(f"{f.name}: mimetype is not the first entry")
                ok, msg = epubcheck(f)
                if not ok:
                    E(f"{f.name}: EPUBCheck failed: {msg[:300]}")
        except Exception as e:
            E(f"{f.name}: cannot open ({e})")
        if ext in (".md", ".txt", ".html", ".csv", ".json", ".xml", ".svg") and SECRET.search(f.read_text(errors="ignore")):
            E(f"{f.name}: looks like it contains a secret key")
    g = root / "gumroad"
    # older products used cover-image.png and preview-images/
    cover = "cover-image" if list(g.glob("cover-image.*")) and not list(g.glob("main-cover-image.*")) else "main-cover-image"
    for need in (cover + ".png", "thumbnail.png", "product-title.md", "listing-description.md", "tags.md", "pricing.md",
                 "gumroad-upload-checklist.md"):
        if not (g / need).exists() and not (g / need.replace(".png", ".jpg")).exists():
            E(f"gumroad/{need} missing")
    for img, (mw, mh), square in ((cover, (1280, 720), False), ("thumbnail", (600, 600), True)):
        for ext in (".png", ".jpg"):
            p = g / (img + ext)
            if p.exists():
                w, h = Image.open(p).size
                if w < mw or h < mh:
                    E(f"{p.name} is {w}x{h}, needs at least {mw}x{mh}")
                if square and w != h:
                    E(f"{p.name} must be square, is {w}x{h}")
                if p.stat().st_size > 50 * 1024 * 1024:
                    E(f"{p.name} is over 50 MB")
    slides = list(g.glob("carousel-*")) + list((g / "preview-images").glob("*"))
    for p in slides:
        if COVER_BAD & set(p.name):
            E(f"preview filename has a character Gumroad rejects (# $ _ + & ; : %): {p.name}")
    if len(slides) + 1 > 15:
        E("more than 15 covers (Gumroad limit)")
    for p in list(root.rglob("*")):
        if p.is_file() and p.stat().st_size == 0:
            E(f"empty file: {p.relative_to(root)}")
    for t in list(g.glob("*.md")) if g.is_dir() else []:
        r = lint_text(t.read_text())
        if r["placeholders"]:
            E(f"{t.name}: placeholders {r['placeholders'][:3]}")
        if r["risky_claims"]:
            W(f"{t.name}: risky claims {r['risky_claims'][:3]}")
    if not rep["errors"] and files and not a.no_zip:
        z = root / "deliverables" / f"{root.name}.zip"
        z.parent.mkdir(exist_ok=True)
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in files:
                zf.write(f, f.relative_to(pf))
        rep["zip"] = f"{z} ({z.stat().st_size // 1024} KB)"
    print(json.dumps(rep, indent=1))
    sys.exit(1 if rep["errors"] else 0)


# ---------------------------------------------------------------- setup

def cmd_init(a):
    root = Path(a.root or PRODUCTION) / slug(a.name)
    for d in ("research", "strategy", "content", "src", "product-files", "design", "gumroad", "quality"):
        (root / d).mkdir(parents=True, exist_ok=True)
    print(root)


def cmd_fonts(a):
    styles = load_styles()
    have = sorted(p.name for p in FONTS.iterdir() if p.is_dir()) if FONTS.is_dir() else []
    print("bundled (OFL):", ", ".join(have) or f"none - run: {SKILL}/install.sh")
    used = {f for s in styles.values() for f in (s["display"], s["text"])}
    miss = [f for f in used if f.lower().replace(" ", "") not in have]
    print("missing families used by styles:", ", ".join(sorted(miss)) or "none")


def cmd_doctor(a):
    ok = True
    for name, check in (("chrome", lambda: find_chrome()), ("soffice", lambda: shutil.which("soffice")),
                        ("java (EPUBCheck)", lambda: shutil.which("java")), ("EPUBCheck jar", lambda: EPUBCHECK)):
        try:
            v = check()
        except SystemExit:
            v = None
        print(f"{'ok ' if v else 'MISSING'} {name}: {v or ''}")
        ok &= bool(v) or name.startswith("java")
    for mod in ("openpyxl", "pptx", "pypdf", "pymupdf", "PIL"):
        try:
            __import__(mod)
            print(f"ok  python {mod}")
        except ImportError:
            print(f"MISSING python {mod}  (run: {SKILL}/install.sh)")
            ok = False
    cmd_fonts(a)
    sys.exit(0 if ok else 1)


def main():
    ap = argparse.ArgumentParser(prog="alchemist", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("doctor").set_defaults(fn=cmd_doctor)
    sp.add_parser("fonts").set_defaults(fn=cmd_fonts)
    p = sp.add_parser("init"); p.add_argument("name"); p.add_argument("--root"); p.set_defaults(fn=cmd_init)
    p = sp.add_parser("book"); p.add_argument("config"); p.add_argument("-o", "--out"); p.add_argument("--epub", action="store_true"); p.add_argument("--fillable", action="store_true", help="override book.json: make fill links into form fields")
    p.add_argument("--keep", action="store_true", help="keep the assembled print HTML"); p.set_defaults(fn=cmd_book)
    p = sp.add_parser("pdf"); p.add_argument("html"); p.add_argument("-o", "--out", required=True)
    p.add_argument("--fillable", action="store_true", help="turn https://fill.field/NAME and fill.check links into form fields")
    p.set_defaults(fn=lambda a: (check_images(a.html), print(build_pdf(a.html, a.out, a.fillable))))
    p = sp.add_parser("png"); p.add_argument("html"); p.add_argument("-o", "--out", required=True)
    p.add_argument("--size", default="1280x720"); p.add_argument("--scale", type=float, default=1)
    p.add_argument("--style", help="wrap an HTML fragment in this style's CSS"); p.add_argument("--jpeg", action="store_true")
    p.set_defaults(fn=cmd_png)
    p = sp.add_parser("previews"); p.add_argument("file"); p.add_argument("-o", "--out"); p.add_argument("--pages", default="all")
    p.add_argument("--dpi", type=int, default=110); p.add_argument("--cols", type=int, default=4); p.set_defaults(fn=cmd_previews)
    p = sp.add_parser("pdf-check"); p.add_argument("pdf"); p.add_argument("--size", help="expected trim, e.g. 6x9, letter, a4")
    p.add_argument("--margin", type=float, default=0.5, help="expected margin in inches (0 to skip edge checks)")
    p.add_argument("--bleed-pages", type=lambda s: [int(x) for x in s.split(",")], default=[1], help="pages allowed to bleed (default 1, the cover)")
    p.add_argument("--allow-blank", action="store_true"); p.add_argument("--mixed", action="store_true")
    p.set_defaults(fn=cmd_pdf_check)
    p = sp.add_parser("epub-check"); p.add_argument("epub"); p.set_defaults(fn=cmd_epub_check)
    p = sp.add_parser("xlsx-check"); p.add_argument("xlsx")
    p.add_argument("--set", nargs="*", help="Sheet!A1=value inputs applied before recalculation")
    p.add_argument("--expect", nargs="*", help="Sheet!B9=value results to assert")
    p.add_argument("--show", nargs="*", help="Sheet!B9 cells to print"); p.add_argument("--tol", type=float, default=0.01)
    p.set_defaults(fn=cmd_xlsx_check)
    p = sp.add_parser("pptx-check"); p.add_argument("pptx"); p.add_argument("--min-pt", type=float, default=14)
    p.add_argument("--max-words", type=int, default=60); p.set_defaults(fn=cmd_pptx_check)
    p = sp.add_parser("lint"); p.add_argument("files", nargs="+"); p.set_defaults(fn=cmd_lint)
    p = sp.add_parser("package"); p.add_argument("dir"); p.add_argument("--no-zip", action="store_true"); p.set_defaults(fn=cmd_package)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
