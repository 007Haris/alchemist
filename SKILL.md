---
name: alchemist
description: Digital product studio, from idea to sales. Researches, validates, pre-sells, plans, writes, designs, builds, checks, prices, lists and markets digital products. Give it only a topic, idea or product name and it decides the problem, name, headline, description and single price. Outputs real files (PDF ebooks and guides, workbooks, fillable PDFs, planners, checklists, EPUB, XLSX trackers, PPTX templates, covers, previews) plus the Gumroad listing and launch copy. Also covers Canva templates, printables, wall art sizing, courses, prompt packs, Etsy/Shopify listings, sales funnels and X (Twitter)/Pinterest/YouTube/Threads/LinkedIn/Medium promotion. Use for any digital product task, such as "make a digital product", "create an ebook / workbook / planner / template / toolkit to sell", "validate a product idea", "price my product", "write a Gumroad / Etsy listing", "promote my product", or "alchemist".
---

# Alchemist

Turn an idea into a finished product a stranger would gladly pay $27 for. Every stage writes files into one product folder. Every file is checked by a script before you call it done.

`A=~/.claude/skills/alchemist/scripts/alchemist.py` (it re-runs itself inside the skill's `.venv`). Run `$A doctor` once per session; fix anything MISSING with `~/.claude/skills/alchemist/install.sh`.

## Hard rules

1. **One product, one price.** No tiers, versions or Basic/Pro splits. Everything made for the product goes in one bundle. Default **$27**, floor **$19**, above $27 only with evidence (`references/offer.md`, section 8). Go below $19 only if the user sets that price. Free lead magnets are allowed.
   **One problem, one solution.** Each product solves one problem for one buyer with one result. Every file serves that result; anything else is a later product. One platform or tool per product: Google Ads, Meta Ads and TikTok Ads are three products, built and promoted separately (`references/offer.md`, section 1).
2. **Real files only.** No mock files, no "insert content here", no lorem ipsum, no fake testimonials, fake sales numbers or invented statistics. `lint` and `package` fail on placeholders.
3. **No fabrication.** Facts, numbers and quotes come from sources you opened in this session, cited in `research/`. If unsure, write around it or mark it for the user to confirm.
4. **Check, then claim.** Never report a file as done until its check command passed and you looked at its preview image.
5. **Ask before anything public.** Publishing, emails and social posts need the user's yes. An unpublished Gumroad draft, and uploading its images and ZIP, is a normal part of the workflow. Publish only after the user has checked the draft and clearly said to.
6. **Legal.** Bundled fonts are OFL. Do not use copyrighted text, brand logos or images you have no right to. No PLR/MRR resale rights products, no medical, legal or financial promises (Gumroad prohibits some; see `references/gumroad.md`).
7. **Product images are made in Canva only.** Main cover, description images and thumbnail are designed in the user's Canva, never rendered by you (`$A png`, HTML, Python). This overrides every other image step in this skill. Make one design per product: the main cover, the description images (all 1280x720; seven is the standard set, not a quota) and the thumbnail as its own 1200x1200 page. Copy the last finished design once and edit that copy; do not redraw it and do not start a second project. Send the edit link, so the user can change anything. There is no carousel. The thumbnail is always the 3D product box in `references/thumbnail-box.md`; read that file before designing one. The cover and description images always follow the fixed template in `references/listing-images.md`: only colours, words and topic graphics change. Never use Canva AI or limited credits without asking. Use one calm, muted colour scheme across all of them, mockup screenshots included. Give the Canva links for review first. Export and download only after the user says to, then save the files with the names in "Product images" below.

## Skills to load yourself

Load these with the Skill tool when their step comes up, without being asked. Rules, name lookup and what to do when one is missing: `references/companion-skills.md`. Read it at intake.

- **`merlin`** before writing any buyer-facing text: titles, offer, guides, templates, image words, listing, launch posts, emails.
- **`frontend-slides`** before designing any product document: guide, playbook, checklist, worksheet, demo.
- **`caveman`** and **`ponytail`** at the start of the session, for chat replies only. Never in product text.
- **`sentinel`** before any Git push.

## When the user gives only a topic, idea or name

Do not ask them to choose the name, headline, description, format or price. You decide.

1. Read `references/offer.md`. If the topic covers several platforms or audiences, split it first. Then list the specific problems inside the strongest one.
2. Research demand and competitors, then pick one problem and one buyer. If the user gave a product name, keep its intent and sharpen it; show their version beside yours.
3. Write the name, category, headline, description opening, file list and single price. Save them in `strategy/offer.md`.
4. Show the decision card (`offer.md`, section 9) and stop for one yes. They can change any line. If they said "just build it", show the card and continue.
5. After the yes, build, check, list and package without more questions, unless a fact only the user knows is missing.

If demand is weak, say so on the card and suggest a sharper problem from the same topic.

## House style

`references/house-style.md` holds the owner's rules for titles, one-platform products, planning, demos, images and publishing. Read it at intake for every product. It wins over the other references.

## Product images

Every product gets images without the user having to ask. All of them live in one Canva design, made by copying the last finished one. The thumbnail and main cover are always made. Use the description images that fit the product: leave out what does not apply, replace it, or add one or two (`references/listing-images.md`, "Choose the images").

| Image | Size | Recipe | File in `gumroad/` |
|---|---|---|---|
| Thumbnail | 1200x1200 | `references/thumbnail-box.md`: the upright 3D product box | `thumbnail.png` |
| Main cover | 1280x720 | `references/listing-images.md`, page 1: the same box beside the benefits. The only image in the cover slot | `main-cover-image.png` |
| Description images, usually 7 | 1280x720 | `references/listing-images.md`, pages 2 to 8. They sit inside the description, each beside its text | `description-1.png`, `description-2.png` and so on |

Order: final product files, thumbnail, approval, cover, approval, description images, approval, download. Read both recipes before you design. Write the description around the chosen images (`references/gumroad.md`).

## Selling playbook

`references/playbook.md` holds the user's store defaults, the outcome-first test, validation and pre-selling, Canva/Etsy/wall art specs, organic traffic and email funnels. Read it at intake for every product.

`references/x-engine.md` holds the X (Twitter) process: posts, funnel, emails, 3-month plan, sponsorships, and the tactics to avoid. Read it for promotion, traffic or growth plans.

If the user asks for only one part (Etsy tags, a pin batch, an outreach message, an email sequence), go straight to that phase and deliver it. Do not run the full build workflow. For a core or educational offer, propose pre-selling before the full build; the user decides.

## Workflow (stage gates in order; skip a stage only if the user already supplied its output)

| # | Stage | Load and read | Output in the product folder |
|---|-------|------|------------------------------|
| 0 | Intake | **caveman, ponytail**; this file, `references/companion-skills.md`, `references/house-style.md`, `references/offer.md`, `references/playbook.md` | `strategy/intake.md`: idea, buyer, format wishes, deadline |
| 1 | Research | `references/research.md`, playbook phases 1-2 | `research/market-research.md`, `research/opportunity-score.md` |
| 2 | Offer and strategy | **merlin**; `references/offer.md`, `references/strategy.md` | `strategy/offer.md`, `strategy/product-brief.md`, `strategy/content-outline.md` |
| 3 | Pricing | `references/pricing.md` | `gumroad/pricing.md` (one price, launch discount) |
| 4 | Writing | **merlin**; `references/writing.md` | `content/*.html` fragments, `src/build_*.py` builders |
| 5 | Design | **frontend-slides**; `references/design.md` | style choice, `design/cover.html`, worksheet layouts |
| 6 | Build | `references/formats.md` | `product-files/*` (PDF, EPUB, XLSX, PPTX, ZIP contents) |
| 7 | QA | `references/design.md` (visual QA loop) | `quality/qa-report.md` |
| 8 | Listing | **merlin**; `references/gumroad.md`, `references/offer.md` sections 4-7, playbook phase 5 | everything in `gumroad/` |
| 8b | Images | "Product images" above, `references/thumbnail-box.md`, `references/listing-images.md` | Canva design, then the PNGs in `gumroad/` once approved |
| 9 | Package | `references/formats.md` | `deliverables/PRODUCT.zip` |
| 10 | Gumroad draft and uploads | `references/gumroad-publish.md` sections 1-4 | unpublished draft with cover, thumbnail, description images, refund policy and ZIP |
| 11 | Verify, then the user's go-ahead | `references/gumroad-publish.md` section 5 | check results and draft links for the user |
| 12 | Publish | `references/gumroad-publish.md` section 6 | live links, public pages checked |
| 13 | Promote (when asked) | **merlin**; `references/x-engine.md`, playbook phases 6-7 | `marketing/`: posts, pins, emails, calendar (drafts) |

**Product already on sale?** Follow `references/update-live-product.md` instead: backup, content check, approval, rebuild, images, listing, full check, go-ahead, live update. Keep the title, price and web address unless the user changes them.

Start: `$A init "Product Name"` creates `~/EscaNor/Alchemist-Production/product-name/` (override with `--root` or `ALCHEMIST_OUT`).

**Gate after stage 2:** show the user the decision card and the outline, and wait for approval before writing 20+ pages. For a request that already says "just build it", show the card in your reply and continue.

## Commands

| Need | Command |
|------|---------|
| Tools ready? | `$A doctor` / `$A fonts` |
| Ebook/workbook PDF (+EPUB) | `$A book book.json -o product-files --epub` |
| One-off PDF (planner, checklist, cards) | `$A pdf page.html -o out.pdf [--fillable]` |
| Thumbnail, main cover, description images | Canva only, download after approval (hard rule 7) |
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

## Product shape worth $27

One result, with the pieces that get the buyer there: a focused guide, the sheets that do the work, the helper materials the method uses, an AI skill that applies it to the buyer's case, and a one-page quick start (`references/offer.md`, section 8; build rules in `references/formats.md`). Add a piece only if it moves the buyer to the same result. `references/strategy.md` has the combination logic and uniqueness checklist.

## Lessons from the first real product (AI Ads Operator Kit, 2026-12)

Its scope was wrong: one kit for every ad platform. Keep only these build lessons.

- **No author name or brand placeholder.** Never print "Author Name" on covers, title pages, copyright lines or EPUB metadata. Leave the field out until the user gives a name. Build every file first, then search the whole product for `Author Name` before packaging.
- **Rebuild after every content change.** Fixes to source files do not change built PDFs. Rebuild, then re-check the built file, not the source.
- **Facts come from the files.** Take page counts, field counts and tab names from `pdfinfo`, `pdf-check` and the workbook itself. Never from planning notes. Notes said "2 pages"; the file had 7.
- **Wide tables shrink the page.** A table that overflows makes Chrome scale the whole page down, so the cover looked tiny. Wrap or shorten it, then view the contact sheet.
- **Fillable fields need visible boxes.** `fill.field` and `fill.check` links must be styled (`.field`, `.chk` classes in `design/base.css`) or the PDF shows plain text. Open a preview image to confirm.
- **Create the Gumroad files the gate wants first.** `package` requires `main-cover-image.png`, `thumbnail.png`, `product-title.md`, `listing-description.md`, `tags.md`, `pricing.md`, `gumroad-upload-checklist.md`. Write the listing as one `listing.md` if you like, then split it into these.
- **One buyer zip.** `package` builds a single zip with every product file.
- **Preview images use real pages.** Render previews from the actual PDF/XLSX/PPTX pages. Do not invent features, stats or testimonials.
- **Placeholders.** `[NEED: ...]` stays until the user answers. If the user says "sensible defaults", fill them, say which are defaults, and keep personal contact details out of public text.
- **Long jobs:** one product has 8+ files. Build and check one deliverable at a time, and tell the user what is done after each.

## Final report to the user

List: product folder path, the skills you loaded and for what, each deliverable with page count/size, check results (pass/fail lines from the commands, verbatim), the price, what you could not verify, and the Gumroad links (draft, or live after publishing). If a step could not be done with the connector or browser, name the exact manual steps left (`gumroad/gumroad-upload-checklist.md`). Never publish without a yes.
