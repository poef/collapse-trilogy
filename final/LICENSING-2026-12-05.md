# CC BY 4.0 applied — 5 December 2026

The author explicitly chooses Creative Commons Attribution 4.0 International
(CC BY 4.0) for both the books’ text and their cover artwork and requests the
notice be added to all three EPUBs.

The common source is [license.md](license.md). Each build inserts it as a
separate page immediately after the title page, before the first movement or
recap, and derives matching `dc:rights` metadata from that notice. The visible
page includes the copyright holder, year, explicit text-and-cover scope,
licence name and linked canonical licence URL. It adds no further restrictions.

Both build scripts read this shared source, so subsequent rebuilds retain the
licence automatically. Complete Markdown copies include the same page.
The existing chapter sources, covers, stylesheet, recaps and Afterword are
unchanged. This notice covers the books and their cover artwork; it does not
apply a new repository-wide licence to unrelated software or research material.

## Verification

All three EPUBs pass EPUBCheck with zero errors and zero warnings. Each has one
visible licence page in the intended reading position and one matching
`dc:rights` entry. The page links to the correct CC BY 4.0 URL. Full reading-order
text and paragraph/emphasis/heading checks match the complete Markdown.
Removing the licence block from each Markdown copy recovers its preceding
version byte for byte. Covers and shared stylesheet remain byte-identical.
Chapter counts remain 44, 40 and 16. Reader navigation remains available and
no inline chapter list is introduced.

See [hashes and verification results](LICENSING-2026-12-05.json) and
[the preceding editions and build sources](archive/before-cc-by-2026-12-05/README.md).
The earlier editorial integration report describes the preceding artifacts;
this licensing report records the current EPUB hashes.

Reference: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and
[EPUB 3.3 optional Dublin Core metadata](https://www.w3.org/TR/epub-33/#sec-opf-dcmes-optional).
The latter permits `dc:rights` as an optional, repeatable text metadata element.
This edition uses one rights statement per book.
