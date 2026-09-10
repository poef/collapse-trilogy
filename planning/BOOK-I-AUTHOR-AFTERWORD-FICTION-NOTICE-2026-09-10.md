# Book I: author credit, afterword and fiction notice — 10 September 2026

## Front-matter title simplified — 10 September 2026

At the author's request, the front-matter page now reads **Emergence**, followed
by Auke van Slooten and the existing fiction notice. The Collapse heading and
Book I subtitle are removed from active V7 Markdown and the EPUB in
`books/Collapse - Emergence.epub`; its contents entry now reads Emergence.
This extends the preceding cover-only change to the interior title presentation.
All narrative, afterword, cover and CSS documents are unchanged; links verified.
EPUB filename and bibliographic metadata remain unchanged.

## Cleaner cover and new EPUB location — 10 September 2026

The author requested a cleaner cover using the corrected red-mug artwork
`cover-art/ChatGPT Image Sep 10, 2026, 08_10_58 PM.png`. The new derivative is
`cover-art/EMERGENCE-COVER-V2.png`, showing only **Emergence** and **Auke van Slooten**.
This supersedes the earlier cover source and its Collapse / Book I typography.
Earlier artwork and finished cover are preserved. Prompt and provenance:
`cover-art/EMERGENCE-COVER-V2-PROMPT.md`.

The author moved and renamed the active Book I EPUB to
`books/Collapse - Emergence.epub`. Update that file for future builds; do not
recreate the old manuscript-directory EPUB. Markdown authority remains
`manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7.md`. Use the V2 cover with the existing
build flags below, including `--epub-title-page=false`. Interior titles and
metadata are unchanged: this request changes the cover presentation only.
The EPUB's embedded cover was replaced and every other archive entry verified
byte-identical. Verification: `/tmp/collapse-clean-cover-2026-09-10/verification.json`.

## EPUB title page removed — 10 September 2026

At the author's request, the generated title-only page after the cover is removed.
The cover now leads directly to the manuscript front matter and fiction notice.
Use `--epub-title-page=false` for all future Book I builds, in addition to the
cover, metadata and movement settings below. Manuscript text, cover, afterword,
CSS and all chapter documents are unchanged; EPUB internal links were verified.
This supersedes the earlier generated-title-page presentation.

## Cover, afterword and fiction notice — integrated, 10 September 2026

The author approved adding the red-mug cover, the personally revised afterword
and the existing fiction notice. Book I V7 and its rebuilt, verified EPUB now
include all three. The afterword retains the author's exact wording and
*Author-Director* signature, name and Enschede/date on separate lines; the earlier
explanatory role paragraph was removed by the author. It is separate back matter,
outside Movement V, with its own contents entry. The notice is in front matter.

This supersedes the provisional/unintegrated status and word counts below.
The standalone drafts remain comparison sources; no publication prose is pending.
All 46 narrative chapters and five movements are unchanged. Books II and III
and the original artwork are unchanged.

**Build authority:** retain `--toc-depth=2 --split-level=2`,
`--metadata=author:"Auke van Slooten"`, title `Collapse: Emergence`,
language `en`, existing CSS, and
`--epub-cover-image=cover-art/COLLAPSE-BOOK-I-EMERGENCE-COVER.png`.
Cover source and typography prompt are recorded in
`cover-art/COLLAPSE-BOOK-I-EMERGENCE-COVER-PROMPT.md`.
See `planning/BOOK-I-AUTHOR-AFTERWORD-FICTION-NOTICE-2026-09-10.md`.

Verification: cover visually inspected, embedded image and cover metadata checked;
all 51 existing movement/narrative EPUB documents byte-identical; 46 chapters
and 11/7/8/11/9 nesting retained; afterword signature line breaks, complete text,
XML and internal links verified. Temporary backup and verification script:
`/tmp/collapse-book-i-publication-2026-09-10/`. Persistent verification summary:
`planning/BOOK-I-PUBLICATION-VERIFICATION-2026-09-10.json`.

## Author-director credit — afterword still provisional, 10 September 2026

The author requested the role “author-director” to distinguish this book's workflow
from conventional authorship. The current afterword now explains it through shaping
the project, directing revisions and selecting text, with ChatGPT's substantial
prose-writing role already explicit. The comparison is to writing the prose oneself,
not a claim that traditional authors work without editors or collaborators.
The afterword is now 123 words; the preceding 99-word version is preserved as
`COLLAPSE-AFTERWORD-BEFORE-AUTHOR-DIRECTOR-2026-09-10.md` in the same directory.
It and the unchanged fiction notice remain provisional. Manuscript, EPUB and
existing title/metadata author credit are unchanged by this addition.

## Current afterword trial — simplified, 10 September 2026

The author found the first afterword too close to Book III's eventual reveal
and requested that it be toned down. The current PROVISIONAL standalone is
99 words, down from 268. It retains explicit ChatGPT credit as writer, editor
and critic, including substantial prose generation, and describes discussion,
comparison and selection plainly. It removes thematic commentary about unfinished
possibilities, the explicit description of Pieter's memoir, and the concluding
reflection on publication and responsibility. The original is preserved as
`COLLAPSE-AFTERWORD-BEFORE-SIMPLIFICATION-2026-09-10.md` in the same directory.

This is a disclosure of process, not a guide to the trilogy's interpretation or
an advance explanation of its final act. The first-draft description below is
historical to the extent it discusses the removed passages. The simplified text
still awaits approval; the fiction notice is unchanged and also provisional.
No manuscript or EPUB changed in this follow-up.

## Author requests and current state

The author requested an afterword disclosing extensive AI use, specifically
ChatGPT as writer, editor and critic; publication under the full name
**Auke van Slooten**; and tentatively a fictional-characters/resemblance notice.

**IMPLEMENTED:** The name is in Book I V7's title matter and the rebuilt EPUB's
generated title page and creator metadata. The five movements, chapter contents
and narrative prose are unchanged. All text, links, navigation and metadata were
checked; Books II and III remain unchanged. Snapshots and verification are in
`/tmp/collapse-book-i-author-credit-2026-09-10/`.

Future Book I EPUB builds must retain `--metadata=author:"Auke van Slooten"`
alongside `--toc-depth=2 --split-level=2`, the existing title, language and CSS.

**PROVISIONAL / NOT INTEGRATED:** New prose is available for the author's review:

- `manuscript/book-1-provisional-chapters/COLLAPSE-AFTERWORD-PROVISIONAL-2026-09-10.md`
- `manuscript/book-1-provisional-chapters/COLLAPSE-FICTION-NOTICE-PROVISIONAL-2026-09-10.md`

The afterword explicitly states that ChatGPT drafted and rewrote substantial
prose, helped develop structure and supplied criticism. It describes the actual
iteration and the author's decisions without percentages, sentence attribution,
claims about unnamed contributors, or an implication that AI only corrected
grammar. It acknowledges that suggestions influenced the inquiry and that
earlier versions were preserved. Its first person belongs to Auke, not Pieter.
The future-publication wording is proposed afterword text, not a claim that the
book has already been published.

## Fiction notice: unresolved wording

The author proposed that all characters are fictional and resemblance to actual
people is unintentional. The collaborator flagged that blanket formulation:
several scenes deliberately draw on autobiographical experiences, as established
in the maze, Canterbury, HIP, student-network and business discussions.

The provisional alternative says the book is fiction, acknowledges experience
as a source, and distinguishes the characters' actions, relationships and
dialogue from accounts of actual people. It does not claim that every resemblance
is accidental. This wording remains an assistant proposal until the author judges
it. No identifying biographical inventory or additional named person is added.

## Relation to earlier planning

`planning/AI-COLLABORATION.md` already calls for explicit disclosure, accepts the
author's responsibility, and preserves a possible Book III afterword. The new
request gives Book I its own direct account of AI's three roles and supplies the
publication name. The earlier possible Book III text and anonymity/pseudonym
explorations remain provenance, not instructions to hide the author's chosen name.

After approval, place the afterword outside Movement V as back matter, with its
own contents entry and clear separation from the novel's final line. The fiction
notice belongs in front matter if approved. Preserve the confession's immediate
transition to Berlin. Do not add copyright, licensing, endorsement or legal-effect
claims that the author has not requested.

Book I's narrative review remains complete. These are pending publication-text
drafts, not a reopening of the ending or authorization to edit Books II and III.
