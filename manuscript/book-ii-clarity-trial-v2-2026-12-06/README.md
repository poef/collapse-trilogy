# Agency: precision-safe investigation clarity trial (v2)

6 December 2026. Separate Markdown comparison trial built from the current official `final/book-ii-agency/` edition following the cold-reader critique of [Trial v1](../book-ii-clarity-trial-2026-12-06/README.md). Official sources, Trial v1, prior comparisons, and all EPUBs remain unchanged.

## Reading files

- Complete book (v2): [AGENCY-CLARITY-TRIAL-V2.md](AGENCY-CLARITY-TRIAL-V2.md)
- Complete book (frozen current official baseline): [baseline/AGENCY-BASELINE.md](baseline/AGENCY-BASELINE.md)
- Exact before/after passages with notes: [CHANGES.md](CHANGES.md)
- Only the 14 revised chapters: [REVISED-CHAPTERS.md](REVISED-CHAPTERS.md)
- Unified diff against official baseline: [revision.diff](revision.diff)

## Governing rule (incorporating the reader critique)

> **Make the investigation easier to follow, not easier to judge.**

Every edit in v2 was audited—and every failed v1 edit recovered—against three strict constraints:

1. **Zero factual or evidential drift:** restored *present custodian* (not *current owner*), *remaining obligations* (not *accounts*), *It was a connection, not her missing document* (not *proved her file had been there*), *No complete surviving original was listed* (not *Nothing remained*), *Marc was still arranging renewals and somebody else was covering the costs* + *excluded that continuing relationship from its definition* (fixing v1’s error at the hearing), and *missing schedule* (not *burned file*).
2. **Zero adjudicating verbs or thriller idioms:** removed *awkward*, *smooth*, *strip out*, *explain away*, *dutifully*, *widened the net*, *vanished behind a wall*, *brushed aside*, *wall off*, *ancient history*, *turned around and used*, *softer question*, *mess*, *shortcut*, and *brand-new*.
3. **Restrained original prose protected:** preserved *“He had authority over how the current body would explain its reliance on people such as Hélène,”* *“They kept the answer,”* Ruth van Lier’s exact *“The old restrictions matter. They do not establish current dependence…”*, your 5 December summary lines in *Not Care*, and *“They had not recovered the missing schedule. They had prevented its absence from continuing to certify an answer.”*

Clarity is achieved purely through explicit grammatical subjects, named document/date/person referents, cleaner clause order, and neutral quotation of bureaucratic euphemisms so official language exposes itself without narrator editorializing.

## Scope & counts

14 investigation chapters receive 35 local edits (**+128 net words** across the book, incorporating the four Section-4 micro-fixes from the v2 review: *Negative Space* assurance wording, *Thirty Minutes* causal agnosticism, *What She Signed* standalone refusal rhythm, and *The Public Side* reference/local-confirmation wording; pre-fix v2 files are archived in `archive/before-section-4-fixes-2026-12-06/`). All other 26 narrative chapters, front matter, recap, movement dividers, CC BY 4.0 licence, and Afterword remain byte-identical to `final/book-ii-agency/`.

| Chapter | Words (before → after) |
| --- | ---: |
| [Negative Space](chapters/003-negative-space.md) | 1,504 → 1,532 (+28) |
| [Thirty Minutes](chapters/007-thirty-minutes.md) | 772 → 779 (+7) |
| [The Correction](chapters/009-the-correction.md) | 932 → 934 (+2) |
| [Cleared](chapters/018-cleared.md) | 1,089 → 1,090 (+1) |
| [Preservation](chapters/020-preservation.md) | 661 → 666 (+5) |
| [The Public Side](chapters/025-the-public-side.md) | 957 → 969 (+12) |
| [The Name It Had Then](chapters/027-the-name-it-had-then.md) | 847 → 869 (+22) |
| [Dead Rooms](chapters/028-dead-rooms.md) | 1,127 → 1,126 (-1) |
| [Not Care](chapters/029-not-care.md) | 568 → 588 (+20) |
| [What She Signed](chapters/031-what-she-signed.md) | 1,032 → 1,042 (+10) |
| [Not One Statement](chapters/033-not-one-statement.md) | 754 → 756 (+2) |
| [Already Disclosed](chapters/034-already-disclosed.md) | 998 → 996 (-2) |
| [What They Gave Us](chapters/035-what-they-gave-us.md) | 857 → 864 (+7) |
| [The Floor Opens](chapters/036-the-floor-opens.md) | 2,763 → 2,778 (+15) |

## Verification

Run `python3 manuscript/book-ii-clarity-trial-v2-2026-12-06/assemble.py` from the repository root. It verifies frozen baseline hashes against `final/book-ii-agency/`, exact replay of all 35 edits across 14 chapters, 26 byte-identical narrative chapters, heading/chapter counts, and byte-for-byte inverse recovery of `final/book-ii-agency/EMERGENCE-BOOK-II.md`. No EPUB generated.

*(Note: following author acceptance on 6 December 2026, these 14 revised chapters were promoted into `final/book-ii-agency/` and rebuilt into the official `final/EMERGENCE-BOOK-II.epub`; this trial folder remains preserved as provenance.)*
