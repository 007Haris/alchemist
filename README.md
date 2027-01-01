# Alchemist

A Claude Code skill that turns a product idea into a Gumroad product ready to sell. It researches the idea, picks a format, writes the content and designs it. It then builds the real files, checks them, sets the price, packages everything and writes the listing.

**Outputs:** PDF ebooks and workbooks, fillable PDF planners and worksheets, EPUB 3, XLSX calculators and trackers, PPTX decks, covers, thumbnails, preview images, and a `deliverables/NAME.zip` to upload.

**Pricing rule:** one product, one bundle, one price. The default is $27 and the floor is $19. There are no tiers. See `references/offer.md`.

**Give it a topic:** it picks one problem and one buyer, then decides the name, headline, description and price. It shows you one decision card before it builds.

## Install

```bash
cd ~/EscaNor/alchemist
./install.sh            # venv + libraries, EPUBCheck 5.4.0, links ~/.claude/skills/alchemist
./install.sh --no-link  # install the dependencies only
.venv/bin/python scripts/alchemist.py doctor
```

You need: Python 3.10+, Google Chrome or Chromium, and Java (for EPUBCheck). LibreOffice is optional; it is only used to recalculate and render XLSX/PPTX previews. Fonts are bundled (`assets/fonts`, 23 open-licence families), so you don't need to install any system fonts. To use the skill, start a new Claude Code session. It loads on requests like the ones below, or you can call it with `/alchemist`.

## Works with these skills

Alchemist loads them by itself at the right step. They are optional and installed separately. If one is missing, it says so and uses its own rules.

| Skill | Used for |
|---|---|
| [merlin](https://github.com/007Haris/merlin) | all buyer-facing writing |
| [frontend-slides](https://github.com/zarazhangrui/frontend-slides) | the look of guides, playbooks, checklists and other documents |
| [caveman](https://github.com/JuliusBrussee/caveman), [ponytail](https://github.com/DietrichGebert/ponytail) | short chat replies and no extra work |
| [sentinel](https://github.com/007Haris/sentinel) | secret scan before a Git push |

## Example requests

- "Make a digital product about meal prepping for shift workers and get it ready for Gumroad."
- "Turn my notes in `notes/` into a $27 ebook + workbook bundle."
- "Build a fillable weekly planner PDF for freelance designers."
- "Create a budgeting spreadsheet template I can sell."
- "Validate this product idea and tell me what to charge: a Notion-to-PDF client onboarding kit."
- "Write the Gumroad listing for the product in `Alchemist-Production/price-it-right`."
- "Update my old product to the new standard and refresh its Gumroad page."
- "Package this product for Gumroad", which runs the checks and builds the ZIP.

## Commands (`scripts/alchemist.py`)

| Command | What it does |
|---|---|
| `doctor` | checks Chrome, Java, EPUBCheck, LibreOffice, Python libraries and fonts |
| `init NAME` | creates the product folder in `~/EscaNor/Alchemist-Production/` (override with `ALCHEMIST_OUT`) |
| `book book.json [--epub] [--fillable]` | builds a PDF with real TOC page numbers and bookmarks; optional EPUB 3 and form fields |
| `pdf HTML -o OUT.pdf [--fillable]` | prints any page HTML to PDF |
| `png HTML -o OUT.png --size WxH` | covers, thumbnails and preview images |
| `previews PDF --pages 1,5,9` | page PNGs + contact sheet for visual review |
| `pdf-check / epub-check / xlsx-check / pptx-check` | checks for overflow, blank pages, unconverted fields, EPUBCheck errors, formula results (`--set` / `--expect`) and deck layout |
| `lint FILES` | finds AI clichés, placeholders and risky claims in the copy |
| `package DIR` | checks the whole product folder and the Gumroad assets, then builds the ZIP |

## Test results

`tests/run.sh` builds a full sample product, *Price It Right*, from the shipped templates. It produces a 6×9 PDF with a fillable worksheet, an EPUB, a 27-field letter planner, an XLSX pricing calculator, a 16:9 PPTX deck, a cover, a thumbnail, preview images, the listing files and the ZIP. It then confirms that the checkers reject bad input.

Last run (2027-01-01, Fedora, Chrome, EPUBCheck 5.4.0): **24 passed, 0 failed**, including:

- EPUBCheck: 0 errors, 0 warnings
- The planner PDF has 27 named form fields
- The XLSX at a $49 price gives `Dashboard!C5 = 43.6` net per sale, 23 sales for the goal and 61 sales at the $19 floor. At $9 it flags "Below $19 floor".
- `package` rejects a `TODO` placeholder and a non-square thumbnail. `png` refuses HTML that points to a missing image. `pdf-check` rejects `fill.field` links that were not turned into form fields.

Run it yourself: `tests/run.sh` (add `--keep` to inspect the output in `/tmp`).

## Known limits

- **Gumroad upload needs the Gumroad connector and your login.** Claude creates an unpublished draft through the connector. You log in to Gumroad in Claude's built-in browser, and Claude uploads the thumbnail, description images and buyer ZIP there. It publishes only after you have checked the draft and said to go ahead. Without the connector or a login, follow `gumroad/gumroad-upload-checklist.md` by hand.
- **Market research needs web access.** Price bands and competitor checks come from WebSearch/WebFetch. Without web access, the brief marks those numbers as unverified.
- **XLSX formulas** are limited to functions that work in Excel 2010+, LibreOffice and Google Sheets (no `XLOOKUP`, `LET`, `LAMBDA` or dynamic arrays). Values are only recalculated if LibreOffice is installed. Without it, `xlsx-check` checks structure but not results.
- **Fillable fields** are text boxes and checkboxes. There are no dropdowns, signatures or calculated fields. Field appearance varies by PDF viewer.
- **EPUB is reflowable only.** Planners and worksheets ship as PDF; fixed-layout EPUB is not supported.
- **Print-on-demand** (KDP paperbacks with bleed and spine) is not covered. `--bleed-pages` only handles full-bleed covers inside a PDF.
- **Images:** cover, description images and thumbnail are designed in your Canva (connector needed), in one look: a 3D box thumbnail, a main cover and usually seven images that sit inside the description. The set changes with the product: an image that does not apply is left out, and one or two can be added. New products start from a copy of your last finished design, and everything stays editable. They are downloaded only after you approve them. The skill never uses images you have no rights to.
- Chrome must be able to start headless. To use a different binary, set `ALCHEMIST_CHROME`. To pass extra flags (for example `--no-sandbox` in containers), set `ALCHEMIST_CHROME_ARGS`.

## Layout

```
SKILL.md            router: workflow stages, commands, rules
references/         offer, research, strategy, pricing, writing, design, formats, thumbnail-box, listing-images, gumroad, gumroad-publish, update-live-product, house-style, companion-skills, playbook, x-engine
scripts/            alchemist.py (single CLI)
design/             base.css, styles.json (8 style presets), epub.css
templates/          book/, planner.html, cover.html, preview.html, xlsx_builder.py, pptx_builder.py
assets/fonts/       bundled static fonts (OFL)
tests/run.sh        end-to-end test
```
