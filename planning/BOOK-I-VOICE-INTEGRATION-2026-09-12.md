# Book I voice pass — first integration batch

**AUTHOR-APPROVED / IMPLEMENTED — 12 September 2026.** The author requests
integration of all queued changes and continuation of the sequential review later.
This completes the current queue, not the whole voice pass.

## Files and scope

- [Active Book I V7](../manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7.md).
- [Updated EPUB](<../books/Collapse - Emergence.epub>).
- [Exact pre-pass comparison](../manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7-BEFORE-VOICE-PASS-2026-09-12.md).
- [Originals, rejected trials and final author decisions](BOOK-I-CHARACTER-WIT-AND-VOICE-REVIEW-2026-09-12.md).

**22 approved changes across 16 chapters** are integrated: VR01–VR07, VR09 and
VR11–VR24. VR08 (first-aid volunteer) and VR10 (Joris's peg protocol) retain their
originals. Final author refinements are used, including Sander's discomfort about
receiving more money because he needs more, Niels's “Financially independent.
Within reason.”, Koen's “Coward.”, and Noor's reference to “last time.” The first
four trials are included, so the Friday and capitals changes farther ahead in
the manuscript are also complete.

Manuscript word count: **66,605 → 66,704**, a net addition of **99** words.
All 47 chapters and five movements retain their headings and order. Apart from
the approved replacements, manuscript text is unchanged, including the author's
recent additions to “Proof” and “The option.” No further prose was revised.

| Decision | Chapter |
|---|---|
| VR01 | The apple is divisible |
| VR02 | Tuesday — 2025 |
| VR03 | Winter calibrations — 2026–2031 |
| VR04 | Renske’s Tuesday — 2031 |
| VR05 | One important ingredient |
| VR06 | One important ingredient |
| VR07 | Not an access problem |
| VR09 | Your Internet is blue |
| VR11 | Call when nothing happens |
| VR12 | At first there was no we |
| VR13 | The apple is divisible |
| VR14 | Heating works when the building believes in winter |
| VR15 | Cash damage |
| VR16 | Cash damage |
| VR17 | The first service provided by finance is regret |
| VR18 | The wizard at the table — 2003 |
| VR19 | The shape changed — 2004–2011 |
| VR20 | Signals nobody can use — 2025 |
| VR21 | Signals nobody can use — 2025 |
| VR22 | Tuesday — 2025 |
| VR23 | Tuesday — 2025 |
| VR24 | Bad music — 2026 |

## EPUB synchronization and verification

The EPUB had not yet incorporated the author's earlier changes to “Proof” and
“The option.” The update synchronizes those two chapters as well as the sixteen
voice-edit chapters. It adds no new revision to either manuscript passage.

Pandoc generated chapter documents using the existing build settings, CSS and
cover configuration. Only the eighteen changed chapter documents were installed
into the existing EPUB. Every other archive entry is byte-identical, including
cover, CSS, navigation and metadata.

Checks passed:

- Each approved source passage was unique; the final manuscript equals the
  baseline with exactly the 22 approved replacements. Reversing them recovers
  the complete preceding manuscript byte for byte.
- The comparison copy is byte-identical to the preceding active manuscript.
- Both retained passages remain intact; chapter headings and order are unchanged.
- Full EPUB reading text matches the revised Markdown; ZIP integrity, XML and
  internal file/fragment links pass.
- EPUBCheck under EPUB 3.2 rules reports zero errors, warnings or infos.
- All other pre-existing manuscripts and EPUBs remain unchanged. No commit.

## Restart point

**Review paused immediately after Jules's piano exchange in chapter 31, “Bad
music.”** Resume at `Noor tightened the sensor band at my jaw. “Hold still.”`
The remainder of chapter 31 and text through early chapter 33 were read before
the pause, but no next candidate was presented or decided. Continue the sequential
review one passage at a time; the earlier full-book survey is not its completion.

No approved change remains queued and no new candidate awaits judgment. VR03
(Jules's Friday) and VR04 (Sanna's capitals) are already integrated farther ahead;
do not present them as undecided or apply them twice. Preserve the agreed character
protections, lighter touch in game settings, and attention to changing delivery
rather than fixed verbal signatures.

## Verification references

Working files, exact replacement manifest, build command and machine-readable
verification: `/tmp/collapse-voice-integration-2026-09-12/`.

Before manuscript SHA-256: `ee9fc9e6334548ad3abf3a1bef7f389d5068f20f0c13356c9b1e2a0c2eabf440`.

After manuscript SHA-256: `9dfe548d5ccd3ea0ac6e576525934b8538ac68e8946f943cdf236ed12ab2c04e`.

Updated EPUB SHA-256: `64a6d0c6f860060bdd43b54191e0f92733211989539cb8bc1802bd391a3f530b`.
