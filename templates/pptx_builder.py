"""Alchemist PPTX house pattern: a 16:9 deck in a style palette, speaker notes on every slide.
Copy to PRODUCT/src/build_pptx.py, edit STYLE and SLIDES, then:
  ~/.claude/skills/alchemist/.venv/bin/python src/build_pptx.py product-files/NAME.pptx
  $A pptx-check product-files/NAME.pptx && $A previews product-files/NAME.pptx
Rules: one idea per slide, headline <= 12 words, body <= 30 words, text >= 14pt,
no two consecutive slides with the same layout, notes on every slide."""
import json
import os
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

STYLE = "bold-modern"
FONT = "Arial"  # buyers will not have the style fonts; Arial renders the same everywhere

# kind: title | statement | bullets | stat | split | close
SLIDES = [
    {"kind": "title", "kicker": "Workshop", "title": "Price It Right", "sub": "Pricing small digital products with confidence",
     "notes": "Welcome. In the next 20 minutes we set a price you can defend."},
    {"kind": "statement", "title": "Buyers pay for the change, not the page count.",
     "notes": "Anchor the whole talk on outcomes. Give one example from your own product."},
    {"kind": "bullets", "title": "Three inputs set the price", "bullets": ["The outcome, in one sentence", "The cost of the problem", "The market band"],
     "notes": "Walk through each input. Ask the room for a product to use as a running example."},
    {"kind": "stat", "value": "43", "label": "sales at $27 reach $1,000 a month", "title": "Higher price, fewer buyers needed",
     "notes": "Net after Gumroad's 10% + $0.50 fee is $23.80 per sale. At $19 you need 61 sales."},
    {"kind": "split", "title": "Guide alone or one bundle?", "left": ("Guide alone", "Explains the method. The buyer still has to build the tools."),
     "right": ("One bundle, $27", "Guide, workbook and calculator. One price, nothing to choose."),
     "notes": "Explain why one complete bundle at one price is easier to buy."},
    {"kind": "close", "title": "Price it today", "sub": "Fill in the worksheet, then set one price.",
     "notes": "Close with the action. Share where the worksheet lives."},
]


def skill_home():
    for c in (os.environ.get("ALCHEMIST_HOME"), Path.home() / ".claude/skills/alchemist", Path(__file__).resolve().parents[1]):
        if c and (Path(c) / "design/styles.json").exists():
            return Path(c)
    sys.exit("cannot find design/styles.json; set ALCHEMIST_HOME")


P = json.loads((skill_home() / "design/styles.json").read_text())[STYLE]["palette"]
C = {k: RGBColor.from_string(v.lstrip("#").upper()) for k, v in P.items()}
W, H, M = Inches(13.333), Inches(7.5), Inches(0.8)


def bg(slide, color):
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = color


def text(slide, x, y, w, h, s, size, color, bold=False, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    lines = s if isinstance(s, list) else [s]
    for i, line in enumerate(lines):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        para.space_after = Pt(size * 0.6)
        r = para.add_run()
        r.text = line
        r.font.size, r.font.bold, r.font.name = Pt(size), bold, FONT
        r.font.color.rgb = color
    return tb


def bar(slide, x, y, w, h, color):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    s.fill.solid()
    s.fill.fore_color.rgb = color
    s.line.fill.background()
    return s


def build(s, slide):
    k = s["kind"]
    if k in ("title", "close"):
        bg(slide, C["primary"])
        bar(slide, M, Inches(2.2), Inches(1.2), Inches(0.12), C["accent"])
        if s.get("kicker"):
            text(slide, M, Inches(1.4), Inches(8), Inches(0.6), s["kicker"].upper(), 16, C["accent_soft"], True)
        text(slide, M, Inches(2.6), Inches(11.5), Inches(2.2), s["title"], 60, C["paper"], True)
        text(slide, M, Inches(4.9), Inches(10), Inches(1.2), s.get("sub", ""), 24, C["accent_soft"])
    elif k == "statement":
        bg(slide, C["paper"])
        bar(slide, M, Inches(1.6), Inches(0.12), Inches(3.6), C["accent"])
        text(slide, M + Inches(0.5), Inches(1.6), Inches(11), Inches(4), s["title"], 48, C["text"], True)
    elif k == "bullets":
        bg(slide, C["paper"])
        text(slide, M, Inches(0.8), Inches(11.5), Inches(1.2), s["title"], 40, C["text"], True)
        for i, b in enumerate(s["bullets"]):
            y = Inches(2.4 + i * 1.3)
            n = slide.shapes.add_shape(MSO_SHAPE.OVAL, M, y, Inches(0.7), Inches(0.7))
            n.fill.solid()
            n.fill.fore_color.rgb = C["accent"]
            n.line.fill.background()
            tf = n.text_frame
            tf.paragraphs[0].alignment = PP_ALIGN.CENTER
            r = tf.paragraphs[0].add_run()
            r.text, r.font.size, r.font.bold, r.font.name = str(i + 1), Pt(20), True, FONT
            r.font.color.rgb = C["paper"]
            text(slide, M + Inches(1.1), y + Inches(0.05), Inches(10), Inches(0.8), b, 26, C["text"])
    elif k == "stat":
        bg(slide, C["surface"])
        text(slide, M, Inches(0.8), Inches(11.5), Inches(1), s["title"], 32, C["text"], True)
        text(slide, M, Inches(2.0), Inches(6), Inches(3), s["value"], 160, C["accent"], True)
        text(slide, Inches(6.8), Inches(3.3), Inches(5.6), Inches(2), s["label"], 30, C["text"])
    elif k == "split":
        bg(slide, C["paper"])
        text(slide, M, Inches(0.8), Inches(11.5), Inches(1), s["title"], 40, C["text"], True)
        for i, (head, body) in enumerate((s["left"], s["right"])):
            x = M + i * Inches(6.0)
            bar(slide, x, Inches(2.3), Inches(5.6), Inches(4.2), C["surface"] if i == 0 else C["accent_soft"])
            text(slide, x + Inches(0.4), Inches(2.6), Inches(4.8), Inches(0.9), head, 30, C["accent"] if i else C["text"], True)
            text(slide, x + Inches(0.4), Inches(3.6), Inches(4.8), Inches(2.6), body, 22, C["text"])
    else:
        raise SystemExit(f"unknown slide kind: {k}")
    slide.notes_slide.notes_text_frame.text = s["notes"]


def main(out):
    prs = Presentation()
    prs.slide_width, prs.slide_height = W, H
    blank = prs.slide_layouts[6]
    for s in SLIDES:
        build(s, prs.slides.add_slide(blank))
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    prs.save(out)
    print(out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "product-files/deck.pptx")
