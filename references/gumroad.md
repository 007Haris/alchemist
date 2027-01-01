# Gumroad facts and listing rules

Facts below were read from Gumroad help pages on 2026-12-11. Gumroad changes things. Before a launch, re-check anything marked (verify).

## Hard limits

| Item | Rule | Source |
|---|---|---|
| Cover | PNG, JPEG, GIF, MOV, or a YouTube/Vimeo link. **No PDF.** Under 50 MB. Images over 4096 px on the long side are downsized. Up to 15 covers per product. | help/article/60 |
| Cover size | 1280x720 at 72 DPI or larger recommended. Keep every cover the same shape. Tall covers are capped at 80% of window height. | help/article/60 |
| Cover filenames | Do not use `# $ _ + & ; : %` in names. Use hyphens. | help/article/60 |
| Thumbnail | Square, at least 600x600. Shows in Library, Discover and profile. | help/article/60 |
| Price | Free up to USD 5,000. "$5+" = pay what you want with a minimum. PWYW minimum on a $0 product is $0.99. | help/article/149, 133 |
| Custom URL slug | Letters, numbers, dashes, underscores. Max 255 chars. Unique per account. Changing it does not redirect the old URL. | help/article/81 |
| Versions | Each version: name, description, added amount over the base price, optional quantity limit, own content. **We do not use versions: one product, one price.** | help/article/126 |
| Bundles | Group your own products. No bundle inside a bundle. One variant per product. Page shows combined value crossed out. | help/article/339 |
| Files | Free products 250 MB. Priced above $0.99: up to 20 GB per file, unlimited files. PWYW with $0 minimum: 250 MB total. | help/article/289 |
| Refund policy | Optional. Set per product in Product tab > Settings: none, no refunds, 7, 14 or 30 days, 6 months. Starts at 30 when switched on. Optional fine print opens in a modal. Gumroad includes the policy in dispute replies. | help/article/335, read 2027-01-01 |
| Refunds you cannot block | Gumroad may refund within 90 days to prevent a dispute. EU buyers get 14 days and Brazilian buyers 7 days, also on digital products. If more than 1% of customers dispute, Gumroad enforces a policy on the whole account. | help/article/51, read 2027-01-01 |
| Fees | Direct sales 10% + $0.50 plus processing 2.9% + $0.30. Discover sales 30% flat. | help/article/66 |
| Discover | Needs payout settings, $100+ in real sales, a successful sale on the product, a category, ratings on. Tags are set on the Share tab. | help/article/79 |
| SEO | No product-level meta title field found. Use the product name and first paragraph as the search snippet. | (verify) |
| Tags | Up to 10, each 2 to 20 characters. Use specific tags that match buyer searches. | Gumroad connector |

## Prohibited (do not build these for Gumroad)
Resold PLR/MRR content or resold templates, fonts or presets; physical products; AI services fulfilled off-platform; event tickets; game keys or cheats; NSFW (see help/article/156); food, medical, skincare, credit repair, gift cards; hateful content; anything delivered only off Gumroad. Health, money and legal products must be educational, not advice. Do not promise results.

## Net revenue math (direct sale)
`net = price - (price * 0.10 + 0.50) - (price * 0.029 + 0.30)`. At $19: $15.75. At $27: $22.72. At $29: $24.46. At $49: $41.88. At $79: $68.01. Discover sale: `net = price * 0.70`.

## Listing files to produce (gumroad/)

1. `product-title.md`: name plus a 4-9 word outcome line. Name under 60 chars. Searchable words first. Formula in `offer.md`, section 5.
2. `listing-description.md`: the page. Structure below.
3. `tags.md`: 5-10 tags, lowercase, buyer words. One category suggestion.
4. `pricing.md`: from `references/pricing.md`.
5. `main-cover-image.png` 1280x720, `thumbnail.png` 1200x1200 (Gumroad needs at least 600x600).
6. `description-1.png`, `description-2.png` and so on, 1280x720. The standard set of seven and how to change it are in `listing-images.md`. They go inside the description. The cover slot holds the main cover only.
7. `custom-url.md`: slug, lowercase-hyphenated, 2-5 words.
8. `summary.md`: the "You'll get" line under the buy button (one line, about 60 chars), plus "additional details" rows (Pages, Format, Size, Updated).
9. `faq.md`, `refund-policy.md`, `license.md`, `receipt-message.md` (thank-you text with the first step), `launch-copy.md` (email + 3 social posts + 1 discount code idea), `upsell-ideas.md` (separate later products, never tiers).
10. `gumroad-upload-checklist.md`: field-by-field, in the order of the Gumroad editor. Claude follows it, and the user can too.

How the draft is made, filled, checked and published: `gumroad-publish.md`.

## Description that fits the images

Write the text around the chosen images, so each picture shows what the lines next to it say. This is the order for the standard seven:

| Section | Text | Image |
|---|---|---|
| Opening (no heading) | The problem in the buyer's words, then what the kit does about it. 3 short paragraphs | 1, the problem, after the text |
| What is inside | "One ZIP. One price. No upsell inside.", then the file list with real page counts and what each file does | 2, everything inside, above the list |
| What you do in TIME | The timed steps as a numbered list, then "You finish with: ..." | 3, the steps, above the list |
| See the spreadsheet at work | What the buyer pastes in and what verdict comes out. Say that the numbers are examples | 4, the spreadsheet, after the text |
| Look inside | One line: these are real pages from the files | 5, real pages, after the text |
| You also learn the whole platform | What the guide teaches, the date it was checked, and that the time covers the fix only | 6, the guide, after the text |
| This is for you if | 3 bullets | 7, who it is for, above the list |
| Please do not buy it if | 2-3 bullets | |
| Questions | 4-7 real objections: level, time, AI tools, programs, updates, refund (`offer.md`, section 7) | |
| Last line | Independence note, no promised results, invented example shops | |

- Gumroad folds long descriptions behind "Read more". The opening and image 1 must sell on their own.
- Text and picture must agree: same file names, counts, minutes and verdict words.
- No spreadsheet or guide in the product? Drop that section and its image together, and say so to the user. An added image gets its own section where it helps the buyer decide. Renumber the images after any change.
- Until the images are uploaded, hold each place with a marker on its own line: `🟨🟨 **IMAGE 1** 🟨🟨 Delete this line and add description-1.png here`.
- Gumroad takes HTML: `h3`, `p`, `strong`, `ul`/`ol` with `<li><p>`, `hr`, and `<figure><img src="..."></figure>`.
- Skip "About the author" unless the user gave facts for it.

Rules: no fabricated testimonials, sales numbers, ratings, credentials or "as seen in". No income, health or legal outcome promises. No countdown or fake scarcity. Every number must trace to the product or `research/`. Gumroad renders headings, bold, lists, images and embeds; keep paragraphs to 3 lines.

## Refund policy

House default: **on, 14 days, for every product.** A new store has no reviews, so the promise lowers the buyer's risk. A refund is also safer than a bank dispute, and EU buyers have the right anyway.

- Setting, description, last image and receipt must all say the same period.
- The user decides. If they want it off, say what that does not stop (table above), then change all four places, not only the setting. "No refunds allowed" tells buyers more than an empty setting does.
- Suggest a review after about 50 sales. That number is a judgement, not a Gumroad rule.

## Call to action
Gumroad offers preset button texts ("I want this!", "Buy this", "Pay") (verify current list). Pick the one that fits the tone and note it in the checklist.
