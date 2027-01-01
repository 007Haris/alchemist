# Writing system

The reader paid. Every page should save them time or move them toward the result.

## Voice
- Second person, active voice, present tense. "Open the tracker and enter last month's sales."
- Concrete over abstract: numbers, names, examples, steps. One idea per paragraph, 2-5 sentences.
- Plain verbs: use, help, start, need, fix, check. Not leverage, unlock, empower.
- Sentence case for headings. Headings say what the section gives: "Set your floor price" not "Pricing Considerations".
- Confident, specific, warm. No hype, no exclamation marks in body text, no emoji.

## Chapter pattern
1. Opening: the situation and what this chapter settles (2-4 sentences, `.chapter-intro`).
2. The method: steps, decision rules, criteria.
3. Worked example: realistic, start to finish, with real numbers (labelled as an example).
4. Common mistakes: 3-5, each with the fix.
5. Do it now: a worksheet, checklist or tool reference.
6. Summary: 3-5 bullets of decisions made, `.summary`.

## Banned (checked by `alchemist.py lint`, list in tells.json)
- AI tells: delve, tapestry, testament, realm, unlock, unleash, elevate, seamless, robust (unless technical), journey, landscape, "in today's fast-paced world", "it's not just X, it's Y", "let's dive in", "the key takeaway".
- Structure tells: every paragraph the same length, rule-of-three everywhere, "Here's the thing", restating the heading, closing every section with a moral.
- Em dashes: at most about 3 per 1000 words. Use commas, colons or full stops.
- Filler hedges: very, really, basically, actually, simply, just.

## No fabrication rule (hard)
Never invent: statistics, studies, quotes, testimonials, case studies presented as real, credentials, sales numbers, legal or medical facts. Either cite a source opened during research (with URL in research/sources.md), use the user's own data, or label it clearly: "Example:", "Illustrative numbers". Regulated topics (health, money, law) carry a plain disclaimer and stay educational.

## Process
Load the merlin skill before the first draft (`companion-skills.md`).

1. Write from the approved outline, one chapter per pass. Long products: draft chapters in parallel subagents (model: sonnet) given the brief, the outline, this file and a sample chapter for voice, then edit them together for one voice.
2. Edit pass: cut 10-20%. Remove anything that repeats the heading or the previous section.
3. Fact pass: every number and claim traced or labelled.
4. Lint: `alchemist.py lint content/*.html` until verdict is ok.
5. Read the opening of each chapter in sequence: does it flow and does each chapter end with an action?

## HTML content conventions (content/*.html fragments)
- First line: `<p class="chapter-num">Chapter 3</p>` then one `<h1>` (the chapter title; the TOC uses it).
- Blocks: `.chapter-intro`, `.callout` / `.key` / `.warning` / `.example` with `<span class="label">`, `.pull`, `ol.steps`, `ul.check`, `.summary`, `table` (`th.r`/`td.r` for numbers), `figure` with inline SVG.
- Worksheets: `.worksheet` section, `.field` / `.field.wide`, `.lines` (`style="--n:8"`), `.box` with `.label`, `.grid-paper`, `.dots`.
- Fillable PDF: wrap a field in `<a href="https://fill.field/goal">` (text) or `<a href="https://fill.check/done">` (checkbox) and build with `fillable: true`.
- Part divider page: chapter entry `{"file": "...", "kind": "part"}`.
