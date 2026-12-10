---
name: alchemist
description: Digital product studio. Researches a product idea, plans it, writes it, designs it, builds the real files, checks them, prices it and prepares a complete Gumroad listing. Outputs sellable files - designed PDF ebooks and guides, workbooks, fillable PDFs, printable planners and checklists, EPUB, XLSX calculators and trackers, PPTX templates, covers, thumbnails and preview images - plus title, description, tags, price tiers, FAQ, license and launch copy. Use when the user asks to "make a digital product", "create an ebook / workbook / planner / template / toolkit to sell", "build a Gumroad product", "turn this into a product", "validate a product idea", "price my product", "write a Gumroad listing", "package this for Gumroad", or says "alchemist". Not for physical print-on-demand interiors with bleed specs (adapt manually), courses hosted on video platforms, or Etsy/Canva-template listings (use digital-product).
---

# Alchemist

Turn an idea into a finished product a stranger would pay $19-$49+ for. Every stage writes files into one product folder. Every file is checked by a script before you call it done.

`A=~/.claude/skills/alchemist/scripts/alchemist.py` (it re-runs itself inside the skill's `.venv`). Run `$A doctor` once per session; fix anything MISSING with `~/.claude/skills/alchemist/install.sh`.

## Hard rules

1. **Price floor $19. Target $49+ when the content justifies it.** Never list below $19. If the idea cannot support $19, say so and propose the bundle or format change that would (`references/strategy.md`, combination logic).
2. **Real files only.** No mock files, no "insert content here", no lorem ipsum, no fake testimonials, fake sales numbers or invented statistics. `lint` and `package` fail on placeholders.
3. **No fabrication.** Facts, numbers and quotes come from sources you opened in this session, cited in `research/`. If unsure, write around it or mark it for the user to confirm.
4. **Check, then claim.** Never report a file as done until its check command passed and you looked at its preview image.
5. **Ask before anything public.** Publishing, Gumroad API writes, emails and social posts need the user's yes. Drafts in files are fine.
6. **Legal.** Bundled fonts are OFL. Do not use copyrighted text, brand logos or images you have no right to. No PLR/MRR resale rights products, no medical, legal or financial promises (Gumroad prohibits some; see `references/gumroad.md`).

## Workflow (stage gates in order; skip a stage only if the user already supplied its output)

| # | Stage | Read | Output in the product folder |
|---|-------|------|------------------------------|
| 0 | Intake | this file | `strategy/intake.md`: idea, buyer, format wishes, deadline |
| 1 | Research | `references/research.md` | `research/market-research.md`, `research/opportunity-score.md` |
| 2 | Strategy | `references/strategy.md` | `strategy/product-brief.md`, `strategy/content-outline.md` |
| 3 | Pricing | `references/pricing.md` | `gumroad/pricing.md` (tiers, launch discount) |
| 4 | Writing | `references/writing.md` | `content/*.html` fragments, `src/build_*.py` builders |
| 5 | Design | `references/design.md` | style choice, `design/cover.html`, worksheet layouts |
| 6 | Build | `references/formats.md` | `product-files/*` (PDF, EPUB, XLSX, PPTX, ZIP contents) |
| 7 | QA | `references/design.md` (visual QA loop) | `quality/qa-report.md` |
| 8 | Listing | `references/gumroad.md` | everything in `gumroad/` |
| 9 | Package | `references/formats.md` | `deliverables/PRODUCT.zip` |

Start: `$A init "Product Name"` creates `~/EscaNor/Alchemist-Production/product-name/` (override with `--root` or `ALCHEMIST_OUT`).

**Gate after stage 2:** show the user the one-paragraph brief, the format list, the outline and the proposed price, and wait for approval before writing 20+ pages. For a request that already says "just build it", state the brief in your reply and continue.

## Commands

| Need | Command |
|------|---------|
| Tools ready? | `$A doctor` / `$A fonts` |
| Ebook/workbook PDF (+EPUB) | `$A book book.json -o product-files --epub` |
| One-off PDF (planner, checklist, cards) | `$A pdf page.html -o out.pdf [--fillable]` |
| Cover, thumbnail, preview image | `$A png design/cover.html -o gumroad/cover-image.png --size 1280x720 --scale 2` |
| Page previews + contact sheet | `$A previews FILE.pdf/.pptx [--pages 1,3-5]` |
| PDF checks | `$A pdf-check FILE.pdf --size 6x9` |
| EPUB check | `$A epub-check FILE.epub` |
| Spreadsheet formulas | `$A xlsx-check FILE.xlsx --set "Inputs!C4=2500" --expect "Dashboard!C6=1250"` |
| Slides | `$A pptx-check FILE.pptx` |
| Copy quality | `$A lint content/*.html gumroad/*.md` |
| Final gate + buyer ZIP | `$A package PRODUCT_DIR` |

Any HTML file containing the comment `/* alchemist style=NAME trim=6x9 */` inside its `<style>` gets that style's fonts, palette, page size and the base print CSS injected at build time. Styles: `design/styles.json` (editorial-minimal, swiss-practical, warm-studio, technical-precise, luxe-classic, bold-modern, calm-planner, academic-clear). Trims: 6x9, 5.5x8.5, 7x10, 8.5x11, letter, a4, a5, letter-landscape, a4-landscape, or WxH in inches (e.g. 8x10).

## Templates (`templates/`, copy into the product folder, then edit)

- `book/`: `book.json`, chapter fragment and worksheet fragment showing every content block.
- `book/design/cover.html`: ebook cover (2:3; `book` renders it to cover.png if missing); re-render the same file at 16:9 and square for Gumroad.
- `preview.html`: 16:9 preview image that frames real rendered pages.
- `planner.html`: multi-page printable/fillable planner (letter).
- `xlsx_builder.py`: calculator/tracker with Start here, Inputs, Dashboard, Lists tabs.
- `pptx_builder.py`: 16:9 deck with speaker notes in a style palette.

## Product shapes that reach $49+

A single short PDF rarely earns $49. Stack outcomes: guide + workbook + tool (XLSX) + checklist + templates, each solving a named step. `references/strategy.md` has the combination logic and the uniqueness checklist; `references/pricing.md` the tiers (Basic $19-29 / Standard $49 / Pro $79-149).

## Final report to the user

List: product folder path, each deliverable with page count/size, check results (pass/fail lines from the commands, verbatim), the price and tiers, what you could not verify, and the exact manual steps left in Gumroad (`gumroad/gumroad-upload-checklist.md`). If the Gumroad connector is available, offer to create a draft product; never publish without a yes.
