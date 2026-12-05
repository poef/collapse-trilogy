# Emergence — final editions and editing sources

Books I and III reading editions updated 5 December 2026; Book II retains its
4 December edition.

- [Book I — Collapse](book-i-collapse-memoir/README.md): 44 chapters in five
  movements; [official EPUB](EMERGENCE-BOOK-I.epub) and
  [complete Markdown](book-i-collapse-memoir/EMERGENCE-BOOK-I.md) include all
  [5 December repairs](book-i-collapse-memoir/OCTOBER-REPAIRS-2026-12-05.md).
- [Book II — Agency](book-ii-agency/README.md), 40 chapters, including the October
  continuity and aftermath revision and a separate Coda. [Official EPUB](EMERGENCE-BOOK-II.epub).
- [Book III — Chrysalis](book-iii-chrysalis/README.md), 17 chapters. The undated
  public thread follows “Good Standing.” [Official EPUB](EMERGENCE-BOOK-III.epub).

All three covers use the series line **Emergence Book I**, **II** or **III**
above the individual title. To rebuild both sequels, run
`python3 final/build-sequels.py`. The build reads the numbered sources in
manifest order, uses Book I’s reading stylesheet and Afterword, and validates
both EPUBs before replacing the reading copies. The [preceding reading editions](archive/before-series-cover-and-layout-2026-12-04/) retain their original covers and layout. The recaps open the books
after their title pages. Chapter navigation is available in the reader menu.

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

The December Book I edition adds Pieter’s memory of the Neer horn in “Financial
wizard.” Books II and III retain their numbered chapter files and manifest
reading orders. The [December archive](archive/before-december-revisions-2026-12-04/)
preserves the preceding three EPUBs and their editing sources.

`extract-chapters.py` documents the original EPUB extraction. Its legacy Book I
folder mapping predates this acceptance; do not re-extract over editing sources
or use its old Book I mapping as current authority. Use the memoir build's
text/cover validation for current Book I. Markdown changes require a fresh EPUB
build; they do not update reading editions automatically.
