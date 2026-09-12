# Book I repetition pass — integration record

**AUTHOR-APPROVED / IMPLEMENTED — 11 September 2026.**

The author reviewed all eighteen [findings](BOOK-I-V7-REPETITION-READ-FINDINGS-2026-09-11.md)
individually, requested one combined prose pass, then explicitly authorized updating
the manuscript and EPUB after retaining the final item. This records that completed
integration; the report's approval ledger preserves the discussion and reasons.

## Files and comparison

- Active manuscript: [Book I V7](../manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7.md).
- Updated EPUB: [Collapse - Emergence](../books/Collapse%20-%20Emergence.epub).
- Exact preceding manuscript: [before repetition pass](../manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7-BEFORE-REPETITION-PASS-2026-09-11.md).

Word count, including front matter, metadata/comment and afterword: **66,022 →
65,803**, a reduction of **219** whitespace-delimited words. All 47 narrative
chapters remain across five movements (11/7/8/11/10). There was no cut quota.

## Applied changes

| Flag | Chapter | Exact scope |
|---|---|---|
| F03 | Call when nothing happens | Shorten the newspaper's final counter-list to toilets, the child's boot and the woman bringing soup; preserve the surrounding paragraph and encounter. |
| F04 | This is not meaningful | Delete “I wanted to say something that would reopen the future without deciding it for her.” |
| F06 | Terms | Replace the settlement-summary paragraph with its existing sentence “I would have no automatic route to control.” |
| F08 | The room above the exchange | Remove “Then:” through “No. You didn't.” after the first tram message. Keep that first message, the mother call and the final unanswered interface message. |
| F12 | Renske’s Tuesday | Delete “The sentence had once belonged to both of them. Now her mother used it without noticing.” |
| F13 | Proof | Delete the three-sentence fitting/learning-duration paragraph beginning “We could now fit the equipment”. |
| F14 | The option | Delete “She was too tired for the line to finish cleanly.” Preserve Renske's speech exactly. |
| F16 | The shared account | Delete “He has the large car.” and “That isn't what I asked.” Jasper's lamp question receives “I sent him a picture.” directly. |
| F17 | The city remembers | Delete only “The final routes alone would not have shown where the reports were needed.” |

No replacement prose was added beyond the two specifically approved reductions
in F03 and F06. Retained flags: **F01, F05, F07, F09, F10, F11, F15, F18**.
**F02 remains retained and deferred** to the [HIP-to-9/11 review](KOEN-HIP-AND-911-REVISION-NOTE-2026-09-08.md).
That historical/emotional review is still open. No other flag remains undecided.

## Verification

- The manuscript equals the baseline with exactly the nine approved replacements;
  all other text, including retained passages, Enkhuizen and the ending, is unchanged.
- The named comparison is byte-identical to the pre-pass manuscript.
- Pandoc generated the revised EPUB chapter documents using the existing build
  settings and CSS. Only the nine affected chapter documents were installed into
  the existing EPUB, preserving every other archive entry byte-for-byte, including
  cover, metadata, styles, contents navigation and unaffected chapters.
- EPUB archive integrity, XML, internal file/fragment links and full reading text
  against the revised Markdown all passed. Chapter headings and movement counts
  remain unchanged.
- All pre-existing other manuscript and EPUB files remain unchanged. No commit.

Working files, exact replacement strings, build command and verification output:
`/tmp/collapse-repetition-integration-2026-09-11/`. The durable comparison and
author decision ledger above preserve the editorial provenance independently of
that temporary directory.

SHA-256 before manuscript:
`08171488133a852898d4d34cda8fd262e0842fc6d98041f3bcce0fbe438d76d1`

SHA-256 after manuscript:
`282590510b77e18bedab6c300b38e98cf6ef69b9cd5975b4dae1bfc4e9b32856`

SHA-256 updated EPUB:
`869fd4fd997656510bb69f211cba0b17b97096cb269e096db907bbabefdd30ab`
