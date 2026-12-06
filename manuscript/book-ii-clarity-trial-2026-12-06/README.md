# Agency: plain-verb investigation clarity trial

6 December 2026. Separate Markdown comparison trial built from the current official `final/book-ii-agency/` edition; awaiting author judgment. Official sources, prior comparisons, and all EPUBs remain unchanged.

## Reading files

- Complete book (new version): [AGENCY-CLARITY-TRIAL.md](AGENCY-CLARITY-TRIAL.md)
- Complete book (frozen current official baseline): [baseline/AGENCY-BASELINE.md](baseline/AGENCY-BASELINE.md)
- Only the 14 revised chapters: [REVISED-CHAPTERS.md](REVISED-CHAPTERS.md)
- Exact before/after passages with notes: [CHANGES.md](CHANGES.md)
- Unified diff: [revision.diff](revision.diff)

## Governing principle

Preserve institutional and bureaucratic language inside official notices, bold disclosures, forms, and officials’ speech (such as Keuning’s drafting instruction and the preliminary disclosure), while translating it into plain, concrete human verbs in narration and in Moth’s, Anouk’s, Pieter’s, Ruth’s, and Hélène’s speech.

This keeps the register close-in and unsentimental—avoiding audience-surrogate additions or fourth-wall explainers—while letting the contrast between bureaucratic euphemism and plain human speech make both the plot stakes and the obfuscation visible.

## Scope

14 investigation chapters receive 36 local edits (+199 net words across the novel). The other 26 narrative chapters—including all Samira/Mila/Noor/Tariq chapters, *Standing*’s Maud/Dries/Hague sequence, *The Woman in Lille*, *Bad With Context*, *What Her Father Knew*, *What We Saw*, *Afterward*, and the *Coda*—remain byte-identical to `final/book-ii-agency/`.

| Chapter | Focus | Words (before → after) |
| --- | --- | ---: |
| [Negative Space](chapters/003-negative-space.md) | Veld’s inherited categories, Dufour’s warning, and the “consistent with historical emergency practice” dodge | 1,504 → 1,553 (+49) |
| [Thirty Minutes](chapters/007-thirty-minutes.md) | “Reasonably reachable” rule, Rotterdam objection, and 14:07 vs. later closure | 772 → 776 (+4) |
| [The Correction](chapters/009-the-correction.md) | The 17:23 three-way referral loop | 932 → 935 (+3) |
| [Cleared](chapters/018-cleared.md) | The three replacement-contact searches | 1,089 → 1,094 (+5) |
| [Preservation](chapters/020-preservation.md) | Trust’s “restricted review” and Keuning’s “individual social contact” reply | 661 → 664 (+3) |
| [The Public Side](chapters/025-the-public-side.md) | Cabinet 12, occupancy warning, room 2.14 link to Hélène, and trust lock | 957 → 971 (+14) |
| [The Name It Had Then](chapters/027-the-name-it-had-then.md) | Care Federation Trust overwriting Korenmaat, Keuning’s 18 June order before the fire | 847 → 875 (+28) |
| [Dead Rooms](chapters/028-dead-rooms.md) | Burned room vs. register number, 2043 assessor’s refusal, 2047 bulk transfer | 1,127 → 1,136 (+9) |
| [Not Care](chapters/029-not-care.md) | Korenmaat vs. “care administration,” Pieter’s Amsterdam trace, Keuning’s fresh declarations, Ruth’s bar | 568 → 595 (+27) |
| [What She Signed](chapters/031-what-she-signed.md) | Hélène’s false declaration, “pending review,” Keuning’s “informal assistance” rule vs. 2041 order | 1,032 → 1,046 (+14) |
| [Not One Statement](chapters/033-not-one-statement.md) | Three evidence strands and Ruth’s concrete remedy at Maud’s table | 754 → 768 (+14) |
| [Already Disclosed](chapters/034-already-disclosed.md) | Preemptive disclosure omissions, Pieter’s objection, and the 09:06 procedural trap | 998 → 992 (-6) |
| [What They Gave Us](chapters/035-what-they-gave-us.md) | Four witnesses and the hearing’s three concrete questions | 857 → 860 (+3) |
| [The Floor Opens](chapters/036-the-floor-opens.md) | Moth’s confrontation, Pieter’s check trace, and Ooms’s preliminary ruling | 2,763 → 2,795 (+32) |

## Verification

Run `python3 manuscript/book-ii-clarity-trial-2026-12-06/assemble.py` from the repository root. It checks that:

- all frozen baseline files match `final/book-ii-agency/` byte for byte;
- all 36 replacements in `edits.json` replay cleanly across exactly 14 chapter files;
- all 26 unchanged narrative chapters, front matter, recap, movement dividers, CC BY 4.0 licence, and Afterword remain byte-identical;
- all 40 narrative chapters and headings are preserved;
- reversing the 14 edited chapters and removing the trial label recovers `final/book-ii-agency/EMERGENCE-BOOK-II.md` byte for byte.

No EPUB is rebuilt and no official file is modified by this trial.
