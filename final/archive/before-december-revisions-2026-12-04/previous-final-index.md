# Emergence — final editions and editing sources

Book I's canonical edition is the memoir version accepted on 4 November 2026,
including the two author-selected additions. Books II and III retain their
existing official EPUBs and editing authorities.

- [Book I — Collapse](book-i-collapse-memoir/README.md): 43 chapters in five
  movements; [official EPUB](EMERGENCE-BOOK-I.epub) and
  [complete Markdown](book-i-collapse-memoir/EMERGENCE-BOOK-I.md).
- [Book II — Agency](book-ii-agency/README.md): 40 chapters.
- [Book III — Chrysalis](book-iii-chrysalis/README.md): 17 chapters.

For Book I, edit `book-i-collapse-memoir/chapters/`, `frames/`, `opening.md` and
`afterword.md`. Rebuild with
`python3 final/book-i-collapse-memoir/build.py --epub`. The build validates the
EPUB before replacing `EMERGENCE-BOOK-I.epub`; it embeds the corrected yellow
puffin-mug cover. See the [acceptance record](../planning/BOOK-I-ACCEPTANCE-2026-11-04.md).

The superseded October Book I EPUB, chapter sources and index are preserved in
[the pre-memoir archive](archive/book-i-before-memoir-2026-11-04/README.md).
`book-i-collapse/` also remains unchanged as comparison material, not current
editing authority. Earlier October and September comparisons are preserved.
The subsequently approved HIP peg restoration is now included in the canonical
chapter and rebuilt EPUB; the pre-restoration edition is archived in
`archive/book-i-before-hip-peg-2026-11-04/`.

Books II and III retain their numbered chapter files and manifest reading orders.
The separate October 28 Book II revision remains a draft. No Book II or III
integration is part of this update.

`extract-chapters.py` documents the original EPUB extraction. Its legacy Book I
folder mapping predates this acceptance; do not re-extract over editing sources
or use its old Book I mapping as current authority. Use the memoir build's
text/cover validation for current Book I. Markdown changes require a fresh EPUB
build; they do not update reading editions automatically.
