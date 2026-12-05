# Emergence — final adjustments

The chapter files below are the editing sources for the final adjustment pass.
Book I was updated to the author-approved version on 5 October 2026; Books II
and III retain their 4 October extractions.

- [Book I — Collapse](book-i-collapse/README.md): 43 chapters; synchronized with
  [the official EPUB](EMERGENCE-BOOK-I.epub).
- [Book II — Agency](book-ii-agency/README.md): 40 chapters.
- [Book III — Chrysalis](book-iii-chrysalis/README.md): 17 chapters.

Each book has one Markdown file per chapter, plus separate files for front matter
and standalone movement dividers. The numeric filename prefixes give reading
order, including this additional material. Original heading text and numbering
are retained. Each book's README links the full sequence; `manifest.json` records
the source EPUB entry for every file and the order for a future build.

Edit these Markdown files for the upcoming pass. These sources supersede the
older versioned manuscripts for this work. Book I's prior chapter folder and
EPUB are preserved in `archive/book-i-before-acceptance-2026-10-05/`; its trial
editions remain in `book-i-neighbourhood-trial-2026-10-04/`. Books II and III's
EPUBs are unchanged extraction baselines. Later Markdown edits do not update
EPUBs automatically. Covers and final typography remain deferred. See
[Book I's acceptance record](../planning/BOOK-I-ACCEPTANCE-2026-10-05.md).

The extraction preserves prose, punctuation, paragraphs, emphasis, heading levels,
scene breaks and embedded movement dividers. Generated navigation is excluded.
Book III's two title documents and shortened title-page author credit are retained
for the later front-matter pass. Book II's newer aftermath chapters and Book III's
approved ending edits are included.

`extract-chapters.py` records the conversion procedure and refuses to overwrite
existing book folders. With Pandoc installed, run
`python3 final/extract-chapters.py --check` to compare the files to the source
EPUBs. This checks visible text and
document structure; it will report differences once intentional editing begins.
Do not re-extract over edited files. If the reading order changes, update each
book's manifest and index along with its files.
