# Emergence — final editions and editing sources

**Licence:** Text and cover artwork are licensed under [CC BY 4.0](license.md), © 2026 Auke van Slooten. All three EPUBs include a licence page and matching rights metadata. See [the licensing update](LICENSING-2026-12-05.md).

All three reading editions updated 5 December 2026 from the author-selected
latest editorial versions. Earlier trial-only statuses are superseded by this
integration; the comparison copies remain preserved.

- [Book I — Collapse](EMERGENCE-BOOK-I.epub): 44 chapters in five movements.
  [Sources and build](book-i-collapse-memoir/README.md) · [Complete Markdown](book-i-collapse-memoir/EMERGENCE-BOOK-I.md).
- [Book II — Agency](EMERGENCE-BOOK-II.epub): 40 chapters, including the shorter
  Afterward and the investigation clarifications.
  [Sources and build](book-ii-agency/README.md) · [Complete Markdown](book-ii-agency/EMERGENCE-BOOK-II.md).
- [Book III — Chrysalis](EMERGENCE-BOOK-III.epub): 16 chapters; The Lung Room is
  removed. [Sources and build](book-iii-chrysalis/README.md) · [Complete Markdown](book-iii-chrysalis/EMERGENCE-BOOK-III.md).

All covers retain the correct **Emergence Book I**, **II** or **III** series line
and individual title. All editions share Book I’s typography and Author-Director
Afterword. The sequels retain their opening recaps. Chapter navigation is in the
reader menu, with no inline chapter list.

Rebuild Book I with `python3 final/book-i-collapse-memoir/build.py --epub`.
Rebuild Books II and III with `python3 final/build-sequels.py`. These commands
read the current editing sources and generate complete Markdown and EPUBs.
EPUBCheck must pass before the official reading copies are replaced.

See [the integration and verification record](EDITORIAL-INTEGRATION-2026-12-05.md).
The [preceding editions](archive/before-editorial-integration-2026-12-05/README.md)
preserve all three EPUBs and their editing sources. Older archives remain intact.
`book-i-collapse/` and the other historical trials are comparison material;
`book-i-collapse-memoir/` is the current Book I authority. Do not re-extract
EPUBs over editing sources using the legacy `extract-chapters.py` mapping.
