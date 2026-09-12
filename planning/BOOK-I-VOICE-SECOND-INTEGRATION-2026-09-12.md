# Book I voice pass — final integration batch

**AUTHOR-REQUESTED / IMPLEMENTED — 12 September 2026.** After completing the
sequential review and retaining VR27, the author asks to update the book.
Both remaining approved changes are now integrated. The voice pass and its
integration are complete; no candidate or approved voice edit remains pending.

## Scope and provenance

- VR25: Noor's early-morning reply in “Winter calibrations.”
- VR26: Sanna's laundry reply in “Renske’s Tuesday.”
- VR27: retain “No. I left the damage.” unchanged.

Exact originals and approved replacements remain in
[the voice ledger](BOOK-I-CHARACTER-WIT-AND-VOICE-REVIEW-2026-09-12.md).
The first 22 integrated changes are preserved; this completes 24 approved changes
across the two batches. VR08, VR10 and VR27 retain their original prose.

Updated files:

- [Active Book I V7](../manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7.md).
- [Active EPUB](<../books/Collapse - Emergence.epub>).
- [Exact preceding manuscript](../manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7-BEFORE-VOICE-SECOND-BATCH-2026-09-12.md).

Current manuscript: **66,702 whitespace-delimited words**, down two from 66,704.
All 47 chapters and five movements retain their headings and order. No additional
prose revision accompanies these two approved replacements.

## Verification

Each original occurs once; the replacements match the approved ledger text.
Reversing those two replacements recovers the complete preceding manuscript.
The comparison copy is byte-identical to that preceding manuscript. All retained
passages and other pre-existing manuscripts and EPUBs are unchanged.

The existing Pandoc build settings generated the revised chapter documents.
Only `EPUB/text/ch037.xhtml` and `EPUB/text/ch038.xhtml` changed in the EPUB;
every other archive entry remains byte-identical, including cover, styles,
metadata and navigation. Full EPUB reading text matches the revised Markdown.
ZIP integrity, XML, internal links and EPUBCheck pass; EPUBCheck reports zero
errors, warnings or infos. No commit requested or made.

Working build files and machine-readable verification:
`/tmp/collapse-voice-second-integration-2026-09-12/`.

Before manuscript SHA-256: `9dfe548d5ccd3ea0ac6e576525934b8538ac68e8946f943cdf236ed12ab2c04e`.

After manuscript SHA-256: `bc9d838752e56acfa25a37f92cba2fe58a1b446267d651429375dfa628dd440a`.

Updated EPUB SHA-256: `d57d147a98e04e20d11747fed549c5571b6e3dbf043590fe11474bc0fece5d9f`.
