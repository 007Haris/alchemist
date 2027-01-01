# Companion skills: load them yourself

Alchemist does not work alone. At the steps below, load the named skill with the Skill tool before the work starts. Do not wait for the user to ask, and do not ask for permission to load one.

## Which skill, when

| Skill | Load it before | It covers |
|---|---|---|
| `caveman`, `ponytail` | the first reply of the session, if installed | short chat replies, the smallest complete change |
| `merlin` | writing or rewriting any text a buyer or reader sees | titles, offer and headline, guides, playbooks, templates, scripts, words on the images, listing, FAQ, receipt, launch posts, emails, social posts |
| `frontend-slides` | designing any product document | guide, playbook, checklist, worksheet, brief, demo |
| `sentinel` | every push to a Git repository | secrets and private files |

## How to load

- Use the exact name from the session's skill list. The same skill can appear with a prefix (`merlin:merlin`, `frontend-slides:frontend-slides`). If a name fails, look it up in the list and try again.
- Load a skill once per session, when its first step comes up. Load it again only if its text is no longer in context, for example after the conversation was compacted. Read the reference files the skill names for the task.
- Loading is not enough: follow the skill's steps and run its checks.
- **Not installed:** say so in one line, name the skill, and continue with this skill's own references. Never claim a skill was used when it was not. Do not install one without the user's yes.
- In the final report, name the skills that were used and for what.

## Merlin: all the words

1. Load it at stage 2 for the title, headline and offer, and keep using it through stages 4, 8 and 13.
2. Give it the brief: buyer, problem, result, files and real numbers. Use the user's brand profile if there is one.
3. Draft, then run its `lint`. For a rewrite, also run its `facts` check, so no number or name is lost.
4. Run `$A lint` as well. Both must pass.
5. A title the user has finalized is used word for word. Merlin does not change it.
6. Facts still come only from `research/` and the built files.

## frontend-slides: the look of every document

1. Load it at stage 5, before any document HTML is written. Also load it for the demo.
2. The style is already chosen in `house-style.md` ("Documents"), so skip its questions and its three style previews. Ask about the look only if the user wants a different one.
3. Use its fonts, colours, blocks and spacing. Do not use its slide format: no 16:9 stage, animation, navigation or slide-sized text. Products are portrait pages people read and print.
4. Write the HTML in that look, then build and check it with `$A pdf` or `$A book`, `$A pdf-check` and `$A previews`.
5. Look at the pages. If a document reads like a slide deck, redo it.

Canva images follow `thumbnail-box.md` and `listing-images.md`, not this skill.

## caveman and ponytail: the chat only

They shape the replies and the amount of work, never the product. Product text, listings, commit messages and questions to the user are written in full, normal sentences. Never cut content the product needs.

## Sentinel: before a push

Run its scan on the changes, and fix every finding before the push. Also check by eye for names, emails, store names and local paths when the repository is public.

## When two skills disagree

The user's words first, then `house-style.md`, then the other files of this skill, then the companion skill.
