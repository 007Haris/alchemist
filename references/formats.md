# Formats: how to build each file

`A=~/.claude/skills/alchemist/scripts/alchemist.py` (or the repo path). All commands print what they wrote. Exit code 1 = check failed.

## PDF ebook / guide / workbook
1. Content as HTML fragments in `content/` (conventions in writing.md).
2. `book.json` in the product folder root (paths in it are relative to it; start from `templates/book/book.json`):
```json
{"title": "Price It Right", "subtitle": "...", "style": "editorial-minimal", "trim": "6x9",
 "cover": "design/cover.png", "running_title": "Price It Right", "lang": "en", "description": "...",
 "chapters": ["content/01-start.html", {"file": "content/part1.html", "kind": "part"}, {"file": "content/02.html", "label": "02"}],
 "notices": ["Educational content, not financial advice."], "fillable": false, "css": ["extra.css"]}
```
3. `$A book book.json -o product-files --epub`. Two Chrome passes: the second writes real page numbers into the TOC.
4. `$A pdf-check product-files/NAME.pdf --size 6x9` and `$A previews product-files/NAME.pdf`.

Cover: HTML (rendered full-bleed on page 1, and to PNG for the EPUB) or a PNG at 2:3.

## Standalone PDFs (checklists, planners, cheat sheets, cards, start-here)
Write a full HTML document (start from `templates/planner.html`). Put `/* alchemist style=calm-planner trim=letter */` inside its `<style>`: the build swaps it for the style's fonts, palette, page size and base CSS. One `<section class="page">` per page. Run `$A pdf in.html -o out.pdf`. Add `--fillable` for fillable fields (links to `https://fill.field/NAME`, `https://fill.check/NAME`).

## EPUB
Built from the same chapters with `--epub`. EPUB 3, nav + spine, fonts embedded, cover-image, `dcterms:modified`. Passes EPUBCheck 5.4 (bundled in tools/, needs Java). Reflowable, so fixed layouts (planners, worksheets) do not belong in EPUB; ship them as PDF.

## XLSX (calculators, trackers, dashboards, budgets)
Write a Python builder in `src/build_xlsx.py` using openpyxl (venv has it). See `templates/xlsx_builder.py` for the house pattern:
- Tabs: `Start here` (how to use, 5 steps) -> input tabs -> calculation tabs -> `Dashboard` -> `Lists` (hidden validation lists).
- Inputs in one colour (accent_soft fill), formulas locked and protected (no password, so buyers can unlock), formulas only, never pasted values.
- Data validation on every input (lists, number ranges, dates). Conditional formatting for status. Number formats on every numeric cell. Freeze panes on tables. Column widths set. Print area and fit-to-width set.
- Avoid Excel-365-only functions (XLOOKUP, LET, LAMBDA, FILTER, UNIQUE, SORT): buyers on older Excel, LibreOffice and some Google Sheets imports break. Use INDEX/MATCH, SUMIFS, IFERROR.
- Charts with openpyxl.chart, using style palette colours.
- Ship sample data on a copy or a toggle so the dashboard is not empty at first open; say how to clear it.
Check: `$A xlsx-check product.xlsx --set "Inputs!C4=2500" --expect "Dashboard!C6=1250" --show "Dashboard!C8"`. LibreOffice recalculates; any `#REF!`, `#DIV/0!`, `#NAME?` fails. Test empty inputs and extreme inputs too.
Google Sheets: deliver as XLSX plus a "Make a copy" instructions page; a live Sheets link needs the user's Google account (ask first; see EscaNor Google SOP).

## PPTX (slide templates, course decks)
Use python-pptx (venv) with a builder in `src/build_pptx.py`; 16:9 (13.333x7.5in). One idea per slide, headline 12 words or fewer, body 30 words or fewer, text 14pt minimum, no slide with the same layout as the previous one, speaker notes on every slide. For HTML-first decks use the frontend-slides skill and export, or anthropic-skills:pptx.
Check: `$A pptx-check deck.pptx` and `$A previews deck.pptx` (LibreOffice renders it).

## DOCX (editable templates, contracts, SOPs)
Use the anthropic-skills:docx skill if available; otherwise python-docx is not bundled, so prefer delivering editable templates as XLSX/PPTX or Markdown plus PDF.

## AI skill for the buyer
A Claude skill that does the product's one job with the buyer's own details. Include it by default (`offer.md`, section 8).
- Source in `src/skill/SKILL-NAME/`: `SKILL.md` with `name` (lowercase-hyphens) and `description` (what it does and when to use it), plus `references/` holding the product's method, templates and rules. Use the skill-creator skill if available.
- One job only. It asks for the buyer's inputs, applies the guide's method and returns a finished result. It must agree with the guide and sheets.
- Write it for the buyer: no paths, names, accounts or tools from this computer. No secrets. No scripts unless the job needs them.
- Test it on 3 realistic buyer cases before shipping and save the results in `quality/skill-tests.md`. Fix it until all three give usable output.
- Ship `product-files/SKILL-NAME.zip` with the skill folder at the top level, plus a one-page install PDF. Check Claude's current upload steps and plan requirements first (verify).
- Add a copy-paste prompt version for buyers who use another AI tool. The guide and sheets must work without any AI.
- State in the listing and FAQ that the skill needs a Claude account. Do not imply Anthropic made or endorses it.

## Images
`$A png file.html -o out.png --size 1280x720 [--scale 2] [--jpeg]`. Cover 1280x720 (or 1600x900), thumbnail 1200x1200, EPUB cover 1600x2400, social 1080x1350.
Previews: `$A previews product.pdf --pages 1,3-5`, then compose the best pages into 16:9 preview images with `templates/preview.html`.

## Package
`$A package PRODUCT_DIR` checks every deliverable opens, Gumroad images are the right size and shape, filenames are safe, listing files have no placeholders, no secrets; then builds `deliverables/PRODUCT.zip` from product-files/.
