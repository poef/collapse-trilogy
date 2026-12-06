# Agency: investigation orientation trial

5 December 2026. Author-authorized repairs; new wording supplied for comparison.

Read the [complete book](AGENCY-ORIENTATION-TRIAL.md), the
[eight revised chapters](REVISED-CHAPTERS.md), or the
[exact passages before and after](CHANGES.md).

This trial starts from the latest shortened Afterward comparison, including the
restored Sofia lunch exchange and the office-printer repair. The preceding
complete reading copy is preserved in [the baseline](baseline/AGENCY-PREVIOUS-TRIAL.md).

The investigation was reviewed across all 36 chapters through What We Saw.
Eight chapters receive local orientation repairs: seventeen replacements add
125 words overall. The other 28 investigation chapters remain unchanged.
All 40 narrative chapters remain; Afterward, the coda, recap and author-director
afterword are carried forward unchanged. Earlier comparisons and the official
edition remain preserved. No EPUB is rebuilt and no trial is promoted to final/.

| Chapter | Purpose | Net words |
| --- | --- | ---: |
| [Negative Space](chapters/003-negative-space.md) | Separate an authentic approval from evidence adequate for its new use; call Dufour’s limitation a restriction to distinguish it from a professional qualification. | +20 |
| [Ask Badly](chapters/013-ask-badly.md) | Explain the relay through its action: checking whether someone could be reached can take the place of reaching them. | +19 |
| [Cleared](chapters/018-cleared.md) | Explain the corroboration accepted by Voskamp’s office and identify the substitute search as a response to the deferred human coverage annex. | +34 |
| [The Public Side](chapters/025-the-public-side.md) | Connect the building inquiry to Hélène’s supporting records, without making proof of the fire’s cause a prerequisite. | +39 |
| [The Name It Had Then](chapters/027-the-name-it-had-then.md) | Describe what a later catalogue user can find and what they cannot see, retaining the possibility of legitimate privacy protection. | -10 |
| [Dead Rooms](chapters/028-dead-rooms.md) | Distinguish the occupancy warning from the catalogue instruction; connect the 2043 restriction and 2047 transfer to present claims of independence. | -10 |
| [Not Care](chapters/029-not-care.md) | Summarize the two evidentiary limits in plain language while preserving uncertainty about a connection. | +21 |
| [Not One Statement](chapters/033-not-one-statement.md) | Give the disputed source family a concrete referent and explain what suspension would require. | +12 |

The purpose is to make the links between discoveries easier to follow while
preserving uncertainty about what the records establish. In particular, help
with a qualification does not itself prove dependence; receipt by an office
does not prove an individual read the warning; the surviving records do not
establish the fire’s cause. Existing access and anonymity boundaries remain.

The tradeoff is a little more explicit explanation at eight turning points.
The prose has been checked against the surrounding investigation, but improved
reader comprehension still needs a comparative reading; structural checks
cannot establish that literary outcome. No additional Afterward cuts are queued.

## Verification

`python3 assemble.py` verifies frozen source hashes, the exact replacement
ledger, the eight-chapter scope, chapter count and headings/datelines. Reversing
the eight revised chapters and comparison label recovers the preceding complete
reading copy byte for byte. Word counts use whitespace-separated words including
headings/datelines. See `manifest.json`, `edits.json` and `revision.diff`.

The author’s availability-question correction is integrated: “Who certifies that someone is available?” replaces the dangling reference to “states”. The preceding trial is preserved under `archive/before-availability-correction-2026-12-05/`.

The author approved the Cleared clarification and explicitly chose the additional Not Care summary for accessibility, superseding the assistant’s recommendation to leave that passage unchanged. The preceding working files are preserved under `archive/before-final-clarifications-2026-12-05/`.
