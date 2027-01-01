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
| Refund policy | Product tab > Settings. Optional fine print opens in a modal. | help/article/335 |
| Fees | Direct sales 10% + $0.50 plus processing 2.9% + $0.30. Discover sales 30% flat. | help/article/66 |
| Discover | Needs payout settings, $100+ in real sales, a successful sale on the product, a category, ratings on. Tags are set on the Share tab. | help/article/79 |
| SEO | No product-level meta title field found. Use the product name and first paragraph as the search snippet. | (verify) |
| Tags | No official limit found. Use 5-10 specific tags that match buyer searches. | (verify) |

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
6. `carousel-1.png` to `carousel-7.png`, 1280x720. Content is fixed in `cover-carousel.md`. Upload the main cover first, then the carousel in number order.
7. `custom-url.md`: slug, lowercase-hyphenated, 2-5 words.
8. `summary.md`: the "You'll get" line under the buy button (one line, about 60 chars), plus "additional details" rows (Pages, Format, Size, Updated).
9. `faq.md`, `refund-policy.md`, `license.md`, `receipt-message.md` (thank-you text with the first step), `launch-copy.md` (email + 3 social posts + 1 discount code idea), `upsell-ideas.md` (separate later products, never tiers).
10. `gumroad-upload-checklist.md`: field-by-field, in the order of the Gumroad editor.

## Description structure (cold traffic)
1. **Headline**: the headline from `strategy/offer.md` (result + time or scope + "without" scene), 12-24 words.
2. **Problem**: 2-3 sentences in the buyer's words. Specific situation, not "struggling".
3. **What it is**: one sentence. Format + size: "A 64-page guide, a 9-tab spreadsheet and 12 printable worksheets."
4. **What's inside**: deliverable list, each with what it does for the buyer. Use real page counts and file names.
5. **How it works**: 3-4 steps from download to result.
6. **Who it is for / not for**: 3 bullets each. "Not for" builds trust.
7. **Preview proof**: point to the preview images. Quote one real line from the product.
8. **About the author**: only facts the user gave. Skip it if there are none.
9. **FAQ**: 4-6 real objections (format, device, refunds, level, updates), plus the objection answers in `offer.md`, section 7.
10. **Guarantee and CTA**: refund terms stated plainly, then the button text.

Rules: no fabricated testimonials, sales numbers, ratings, credentials or "as seen in". No income, health or legal outcome promises. No countdown or fake scarcity. Every number must trace to the product or `research/`. Gumroad renders headings, bold, lists, images and embeds; keep paragraphs to 3 lines.

## Call to action
Gumroad offers preset button texts ("I want this!", "Buy this", "Pay") (verify current list). Pick the one that fits the tone and note it in the checklist.
