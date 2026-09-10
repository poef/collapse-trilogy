# Book I: five movements restored — 10 September 2026

**AUTHOR-REQUESTED / IMPLEMENTED IN BOOK I V7 AND EPUB.** The author requested
restoration of the five movements from the first version after the chapter review.
This is a structural formatting change. No chapter prose, title or order changes.

## Source and mapping

The frozen combined first manuscript has no visible movement headings. The five
component drafts in `chapters/book-i-test/BOOK-I-MOVEMENT-{I,II,III,IV,V}-TEST.md`
preserve its divisions. These establish the original boundaries used here;
the numbered dividers do not introduce new descriptive movement titles.

| Movement | Original first chapter | Current first chapter | Current last chapter | Chapters |
| --- | --- | --- | --- | --- |
| I | Berlin — 9 November 1989 | There was no back — 9 November 1989 | Call when nothing happens | 11 |
| II | Back at the architect’s desk — August 1997 | At first there was no we | Any channel. Now. — 11 September 2001 | 7 |
| III | The Neer Camp — Third Day | The Neer Camp — Third Day | Signals nobody can use — 2025 | 8 |
| IV | Terms — 2025 | Terms — 2025 | The option — 2033 | 11 |
| V | No confirmation, no memory — 2033 | No confirmation, no memory — 2033 | The record — Amsterdam, October 2048 | 9 |

The merged business opening carries the old Movement II opening material.
Movement III still includes the first laboratory visit; the acquisition terms
begin Movement IV. Movement V includes the later-added game chapter. Removed
institute and other chapters stay removed. The first divider precedes the
confession, preserving the immediate transition from the two lines to Berlin.

## Manuscript and EPUB structure

- Movement headings are level 1 (`# Movement I` through `# Movement V`).
- All 46 narrative chapter headings are level 2 (`##`).
- Existing headings inside chapters move down one level, to level 3.
- The front subtitle uses `<h2>Book I — Emergence</h2>` so it retains its displayed
  heading but creates neither an extra EPUB section nor a contents entry.
- The EPUB contents displays five movement groups with chapters beneath them.
  Chapters still begin in separate EPUB content documents.

For subsequent Book I builds, use `--toc-depth=2 --split-level=2` with the existing
title, language and stylesheet. Do not reuse the previous depth-1 build settings
or assume that all level-1 headings are narrative chapters. The resulting EPUB
has 52 numbered content documents: front matter, five movement sections, and
46 chapters. Its separate generated title page is additional.

The existing top-level `Collapse` title remains the front-matter contents entry.
Movement I contains the confession; the following content document is Berlin.

## Provenance and verification

The immediately preceding manuscript is preserved as
`manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7-BEFORE-MOVEMENTS-2026-09-10.md`.
The active V7 manuscript and EPUB contain the restored movements. The original
comparison manuscripts and active Books II and III are unchanged.

Reversing only the new movement headings, heading-level changes and subtitle
markup reproduces the preceding manuscript exactly. All 46 chapters' EPUB text
is unchanged; the full reading text differs only by the five movement labels.
The nested contents, chapter order, XML, internal links and preserved stylesheet
were checked. Snapshots and verification are in
`/tmp/collapse-book-i-movements-2026-09-10/`.

The sequential prose review remains complete. This restoration does not reopen
its approved revisions or resolve the separately recorded Book II continuity work.
