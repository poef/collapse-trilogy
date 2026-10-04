# Emergence — final adjustments

The chapter files below are the editing sources for the final adjustment pass,
extracted on 4 October 2026 from the three EPUBs in this folder.

- [Book I — Collapse](book-i-collapse/README.md): 41 chapters.
- [Book II — Agency](book-ii-agency/README.md): 40 chapters.
- [Book III — Chrysalis](book-iii-chrysalis/README.md): 17 chapters.

Each book has one Markdown file per chapter, plus separate files for front matter
and standalone movement dividers. The numeric filename prefixes give reading
order, including this additional material. Original heading text and numbering
are retained. Each book's README links the full sequence; `manifest.json` records
the source EPUB entry for every file and the order for a future build.

Edit these Markdown files for the upcoming pass. These sources supersede the
older versioned manuscripts for this work. The existing EPUBs remain unchanged
comparison copies of the extraction baseline; edits here do not update them
automatically. Covers, final typography and EPUB assembly are deferred until
after the adjustments. The source EPUBs retain the original CSS and metadata.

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
