# Book I — canonical memoir acceptance, 4 November 2026

## Author decision

The author asks to incorporate the two additions identified in
`manuscript/COLLAPSE-BOOK-I--.md` into canonical Book I, build a new EPUB with the
correct cover and put it in `final/` as the new Book I reading edition. This is
acceptance of the memoir baseline with those additions, superseding the October
5 edition and the October 28 memoir draft's unaccepted status. Earlier decisions
and comparison editions are retained; no history is rewritten.

## Result and authority

- Official EPUB: `final/EMERGENCE-BOOK-I.epub`.
- Editable authority: `final/book-i-collapse-memoir/chapters/`, `frames/`,
  `opening.md` and `afterword.md`; order in `structure.json`.
- Complete Markdown: `final/book-i-collapse-memoir/EMERGENCE-BOOK-I.md`,
  byte-identical to the author-selected comparison manuscript at acceptance.
- 43 narrative chapters, five movement introductions; 54,294 narrative words
  including frames and confession, 57 more than the memoir draft.
- Cover: `cover-art/EMERGENCE-BOOK-I-COLLAPSE-COVER-2026-11-04.png` — corrected yellow puffin-mug design,
  **Emergence I / Collapse / Auke van Slooten**. The old cover remains intact.

Only `frames/01-movement-i.md` and `chapters/08-including-zero.md` differ from
the October 28 memoir draft's corresponding narrative sources. The additions
preserve the author's exact wording and punctuation. Nothing else is revised.
The lifetime/good-or-just-life reflection and uncertainty about how much intentions
count make the opening more explicit. The Janus question brings Pieter's disputed
authority over what he began into the memoir. The trade-off is less restraint and
more overt self-questioning; this is the author's chosen wording.

Accepting the memoir also adopts its chronological structure and compression,
replacing the October edition's historical braid and more expansive neighbourhood
material. This is an explicit new acceptance, not a claim that the earlier draft
was already canonical. Its literary debts are not resolved merely by the build.
The queued HIP peg exchange remains pending. The separate Book II continuity draft
is not accepted here, and official Books II/III remain unchanged.

## Preservation and checks

The previous final EPUB, full October Book I source folder and old final index
are preserved in `final/archive/book-i-before-memoir-2026-11-04/`. The original
`final/book-i-collapse/` files, memoir draft/trial, V7 and all other manuscript
comparisons remain unchanged. Only the official EPUB, final index and current
authority records change among pre-existing files.

EPUBCheck: **0 errors, 0 warnings**. Complete spine text matches rendered Markdown;
the embedded cover bytes match the inspected new asset. ZIP integrity passes.
All 535 protected comparison files pass hash checks, with the former final
EPUB and final index checked at their archive locations. All October source files
in the archive match their originals byte for byte. The acceptance comparison
checks the complete canonical Markdown against the author's selected manuscript.
These checks validate assembly and preservation, not a new full-trilogy critique
or an assessment of typography on every e-reader.

Validation details: `final/book-i-collapse-memoir/acceptance-validation.json`.
Rebuild: `python3 final/book-i-collapse-memoir/build.py --epub`.
No commit.
