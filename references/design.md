# Design system

Product documents take their look from the frontend-slides skill (`companion-skills.md`, `house-style.md`). Load it first. The presets below are for when it is not installed or the user wants another style.

Design is decided once per product, then applied everywhere: PDF, EPUB, spreadsheet, slides, cover, previews.

## Pick a preset (design/styles.json)
editorial-minimal, swiss-practical, warm-studio, technical-precise, luxe-classic, bold-modern, calm-planner, academic-clear. Each preset fixes one display face, one text face, a mono face, a palette (paper, surface, text, muted, primary, accent, accent_soft, border) and a corner radius. A custom style is a dict with the same keys, passed as `"style": {...}` in book.json. Choose the preset from the buyer and the topic, then write `design/design-system.md`: preset, why, accent use, cover concept.

Show, don't tell: when the user cares about look, render the cover in 2-3 presets (`alchemist.py png cover.html --style X`) and let them pick.

## Rules (from impeccable, taste-skill, high-quality-slides, diagram-design; adapted for print)
- Two typefaces. Display for headings, text face for body. Mono only for code, numbers in technical tables, file names.
- Banned as the main face: Inter, Roboto, Arial, Helvetica, Open Sans, Montserrat, Poppins, system UI. All presets use bundled OFL fonts (assets/fonts) so output matches on every machine.
- Body 10-11pt in 6x9 books, 10.5-12pt on Letter/A4. Line length 55-75 characters. Line height 1.45-1.6.
- Scale steps at least 1.25x. Headings weight 500-700; never thin display type for small sizes.
- One accent, under 10% of the page. Accent is a signal: labels, markers, key numbers. Not decoration.
- Contrast: body text 7:1 or better, muted text 4.5:1 minimum.
- Near-black ink (#1F1D1A style), never pure #000 on pure #FFF for long reading.
- Whitespace is structure. Margins at least 0.7in on 6x9, 0.75in on Letter.
- Group by proximity, then by rules, then by boxes. No box inside a box.

## Banned patterns (AI slop)
Purple-to-blue gradients; gradient text; glassmorphism; stock photos of laptops and handshakes; emoji as icons; identical icon+heading+text card grids; a big number with a small label used as decoration; rounded cards with a coloured left bar; drop shadows everywhere; eyebrow labels above every heading; "Thank you!" end pages; decorative AI images that carry no information; invented stats in graphics.

## Print rules (ebooks, workbooks, planners)
- Trim: 6x9 for ebooks and guides read on screen and printed; Letter or A4 for workbooks, planners and checklists (ask which market: US = Letter, elsewhere A4; ship both for planners).
- Chapters start on a new page. Headings never sit at the bottom of a page (`break-after: avoid` is in base.css). Tables keep header rows on each page.
- Running head with product name on left pages, folio centred at the bottom. No folios on front matter.
- Writing space: lines 0.34in apart (handwriting), boxes at least 1.2in tall. Planners leave 40%+ of the page for writing.
- Low ink: no full-page colour backgrounds inside printables. Cover can bleed; interior should not.
- PDF bookmarks come from headings automatically. Internal links: TOC and cross references.

## Diagrams
Inline SVG in `<figure>`. Max 9 nodes and 12 connectors; split bigger ones. 4px grid, orthogonal connectors, labels on a paper-coloured mask, accent on the primary path only, muted for the rest. Every diagram must explain something the text cannot in one sentence; if removing it loses nothing, remove it. For heavy diagram work use the Atelier or diagram skills if installed.

## Cover (templates/book/design/cover.html)
- Ebook cover ratio 2:3 (1600x2400). Gumroad cover 16:9 (1280x720 or 1600x900). Thumbnail square (1200x1200 rendered, shown at 600).
- Gumroad thumbnail: use the 3D box in `thumbnail-box.md`, with the full title.
- Title readable at thumbnail size: 6 words or fewer per line, high contrast, one focal element.
- Mockups: show real interior pages (render pages with `previews`, then compose them on the 16:9 canvas). Never fake a 3D device photo.
- For generated imagery, use an image skill if installed (atelier, canvas-design). Otherwise typographic covers win over bad illustration.

## Visual QA loop (mandatory)
`alchemist.py previews FILE` renders pages and a contact sheet. Read the contact sheet image, then open single pages that look off. Look for: awkward breaks, widows, orphaned headings, empty half pages, overflowing tables, clashing colours, unreadable small text, inconsistent spacing. Fix, rebuild, re-check. At least two rounds for any product over 20 pages.
