# Collapse and Chrysalis — editorial comparison

5 December 2026. **Author-authorized Markdown trial; wording awaits evaluation.**

The author agreed to the review triage and proposed order: Book I attribution
and private Recall clarity, a selective voice pass, then Book III's repeated
dramatic patterns. This is a separate comparison, following the Agency method.
It does not replace the canonical sources or any EPUB.

- [Collapse trial](COLLAPSE-EDITORIAL-TRIAL.md) / [baseline](baseline/COLLAPSE-BASELINE.md)
- [Chrysalis trial](CHRYSALIS-EDITORIAL-TRIAL.md) / [baseline](baseline/CHRYSALIS-BASELINE.md)
- [Review, choices and trade-offs](REVIEW.md)
- [Continuation: Iris, names, Renske and Jasper](ORIENTATION-REVIEW.md) — Iris bridge and Inès rename approved and applied
- [Exact changes](revision.diff)

There are seventeen local changes across eleven chapters: five in Book I and six
in Book III. Book I gains twelve whitespace words; Book III loses 109. These are
counts of the actual changes, not targets or evidence of literary improvement.
Chapter order, all story events, all dialogue in Book I, and the protected
relationship and chronology decisions remain intact. One existing action in
“The option” moves across the pause to identify the speaker.

`book-i/` and `book-iii/chapters/` contain the editable trial sources. The
corresponding files in `baseline/` are frozen copies of the current official
sources at the beginning of this pass. The Book III manifest retains the
original extraction provenance; its old source-EPUB path is relative to the
original canonical folder, not this trial. The trial's own `manifest.json`
identifies that folder, source hashes and every edit.

Run `python3 assemble.py` from this folder to rebuild the two complete Markdown
reading copies. It checks frozen baseline hashes, replays the explicit edit
ledger against every source, verifies chapter and heading order, and writes
the comparison diff. Further trial changes must be recorded in the ledger.
It does not generate or install an EPUB.

The existing Agency comparison is untouched. Its completed pass remains a
separate experiment requiring evaluation, not an accepted replacement.

The author approved the Inès rename and confirmed Iris's move to the city.
Both are now in the Markdown trial. Those orientation changes brought the manifest to 21 exact replacement
entries: the earlier fourteen, Iris's bridge and six paragraphs covering all
seven name occurrences. The subsequent White Run transition adds entry 22. The preceding trial is preserved in
[the orientation archive](archive/before-orientation-edits-2026-12-05/README.md).
Bram, Renske and Jasper remain unchanged by agreement.

## Sequential Body review

The author requests a chapter-by-chapter review of judgment, obligations and
speech under pressure. [1. The Shaded Line](REVIEW-BODY-01-THE-SHADED-LINE.md)
is reviewed and recommended unchanged from the current trial. This preserves
the three earlier cuts; it adds no manuscript edit.
[2. The White Run](REVIEW-BODY-02-THE-WHITE-RUN.md) retains its dialogue and
immersion, adding only the author-approved late-afternoon transition.
The Borrowed Shift is next.
Recommendations remain distinct from author acceptance.
