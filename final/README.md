# Emergence — final editions and editing sources

**Licence:** Text and cover artwork are licensed under [CC BY 4.0](license.md), © 2026 Auke van Slooten. All three EPUBs include a licence page and matching rights metadata. See [the licensing update](LICENSING-2026-12-05.md).

Book III updated 8 December 2026 with three cuts in *Body* and the accepted revisions to the first two chapters of *Mind*, following the Daniel and Efe viewpoint revisions. Book I updated 7 December 2026 with three dialogue revisions following the
continuity, centered scene-break and British spelling polish pass, Movement III
narrative-pressure edits, and the chronological restoration of *They’ve brought
the room too* (May 2043) in Movement V. Book II updated 8 December 2026 with
the accepted cut in *The Interview*, following the investigation clarity and
selective Recall-aware voice passes. Earlier trial-only statuses are superseded by these
integrations; comparison copies remain preserved.

- [Book I — Collapse](EMERGENCE-BOOK-I.epub): 45 chapters in five movements.
  [Sources and build](book-i-collapse-memoir/README.md) · [Complete Markdown](book-i-collapse-memoir/EMERGENCE-BOOK-I.md).
- [Book II — Agency](EMERGENCE-BOOK-II.epub): 40 chapters, including the shorter
  Afterward, investigation clarifications, and 6 December clarity and voice passes.
  [Sources and build](book-ii-agency/README.md) · [Complete Markdown](book-ii-agency/EMERGENCE-BOOK-II.md).
- [Book III — Chrysalis](EMERGENCE-BOOK-III.epub): 16 chapters; The Lung Room is
  removed. [Sources and build](book-iii-chrysalis/README.md) · [Complete Markdown](book-iii-chrysalis/EMERGENCE-BOOK-III.md).

All covers retain the correct **Emergence Book I**, **II** or **III** series line
and individual title. All editions share Book I’s typography and Author-Director
Afterword. The sequels retain their opening recaps. Chapter navigation is in the
reader menu, with no inline chapter list.

Rebuild Book I with `python3 final/book-i-collapse-memoir/build.py --epub`.
Rebuild Books II and III with `python3 final/build-sequels.py` (or `--book II` /
`--book III` individually). These commands read the current editing sources and
generate complete Markdown and EPUBs. EPUBCheck must pass before the official
reading copies are replaced.

See [Book I 6 December pressure & concert integration](BOOK-I-PRESSURE-CONCERT-INTEGRATION-2026-12-06.md),
[Book I 6 December polish integration](BOOK-I-POLISH-INTEGRATION-2026-12-06.md),
[Book II 6 December voice integration](BOOK-II-VOICE-INTEGRATION-2026-12-06.md),
[Book II 6 December clarity integration](BOOK-II-CLARITY-INTEGRATION-2026-12-06.md),
and [5 December trilogy integration](EDITORIAL-INTEGRATION-2026-12-05.md).
The [preceding 44-chapter Book I edition](archive/before-book-i-pressure-concert-2026-12-06/README.md),
[preceding 5 December Book I edition](archive/before-book-i-polish-2026-12-06/README.md),
[preceding Book II clarity edition](archive/before-book-ii-voice-2026-12-06/README.md),
[preceding 5 December Book II edition](archive/before-book-ii-clarity-2026-12-06/README.md),
and [preceding trilogy editions](archive/before-editorial-integration-2026-12-05/README.md)
preserve prior EPUBs and editing sources. Older archives remain intact.
`book-i-collapse/` and the other historical trials are comparison material;
`book-i-collapse-memoir/` is the current Book I authority. Do not re-extract
EPUBs over editing sources using the legacy `extract-chapters.py` mapping.
