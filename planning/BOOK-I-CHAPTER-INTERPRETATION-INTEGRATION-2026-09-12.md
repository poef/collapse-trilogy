# Book I: chapter-interpretation dialogue pass integrated

**AUTHOR-REQUESTED / IMPLEMENTED — 12 September 2026.** After the passage review,
the author requests updating the book with these changes. The four selected
replacements are integrated in active V7 and its EPUB. This includes D05a's
preferred middle version, resolving its provisional status at integration.
The author's earlier hesitation and both comparison trials remain in the ledger.

## Exact scope

| Decision | Chapter | Replacement |
|---|---|---|
| D01a | The option | “Don’t explain the difference to me. I asked you not to arrange anything.” |
| D02 | The wizard at the table | “Being the great financial wizard.” |
| D03 | What survives translation | “Noor says I ask too many questions.” |
| D05a | No confirmation, no memory | “That’s easy for you. I don’t even remember deciding.” |

Retain Renske's preceding head shake in D01a and all surrounding dialogue in
all four passages. The pass preserves characters' knowledge of one another
while changing formulations that sound like the author interpreting a scene.
Samira's less explicit self-diagnosis is an intended gain. D05a's plainer statement
retains her difficulty recognizing her own decision, with less abstraction than
the original formulation about personhood.

D04, D05b and D05c remain unchanged. Renske's final “Those are my maybes”
paragraph, the initial refusal and Pieter's conscious rationalization remain
unchanged. All previously protected passages, including the notebook reply and
restaurant warning, are preserved.

- [Active manuscript](../manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7.md).
- [Updated EPUB](<../books/Collapse - Emergence.epub>).
- [Exact preceding manuscript](../manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7-BEFORE-CHAPTER-INTERPRETATION-2026-09-12.md).
- [Findings, original prose and author decisions](BOOK-I-CHARACTERS-EXPLAINING-CHAPTERS-2026-09-12.md).

## Verification

Current V7: **66,686 whitespace-delimited words**, down 16 from 66,702.
All 47 chapters and five movements retain their headings and order.

Each source passage was unique; each replacement matches the selected ledger
wording. Reversing the four replacements recovers the complete preceding
manuscript byte for byte. The comparison copy matches that preceding manuscript.
All other pre-existing manuscripts and EPUBs remain unchanged.

The existing Pandoc build settings regenerated the affected chapters. Only
`EPUB/text/ch025.xhtml`, `ch042.xhtml`, `ch044.xhtml` and `ch046.xhtml` changed
in the EPUB. Every other entry remains byte-identical, including cover, styles,
metadata and navigation. Full EPUB reading text matches revised Markdown;
ZIP, XML, internal links and EPUBCheck pass. EPUBCheck reports zero errors,
warnings or infos.

This review and integration are complete. No replacement or provisional wording
remains pending under this pass. No commit requested or made.

Working build files, replacement manifest and verification:
`/tmp/collapse-chapter-interpretation-integration-2026-09-12/`.

Before manuscript SHA-256: `bc9d838752e56acfa25a37f92cba2fe58a1b446267d651429375dfa628dd440a`.

After manuscript SHA-256: `1f5888882bea3681e51253cca9b2eeffc3aac5602db54a24dc7fc2b1c3ab86bf`.

Updated EPUB SHA-256: `716f60e650bfab970807b00eb3f037e576779b12dbad3f5f2e33da2ae2d93c86`.
