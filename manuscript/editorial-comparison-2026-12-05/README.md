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

The author has removed **The Lung Room** from the active trial; see the
[decision, archive and verification](LUNG-ROOM-REMOVAL-2026-12-05.md).
Chrysalis now has 16 narrative chapters (8 Body, 5 Mind, 3 Soul). Eleven retained
chapters across the two books differ from baseline, alongside this chapter
removal. Book I gains twelve whitespace words; Book III's net change is
-4,832 words. These are counts, not measures of literary improvement.
The surviving chapter order, recap, public threads and Afterword are preserved.
The old Lung Room sentence edits remain in the ledger as archived provenance.

`book-i/` and `book-iii/chapters/` contain the editable trial sources. The
corresponding files in `baseline/` are frozen copies of the current official
sources at the beginning of this pass. The Book III manifest retains the
original extraction provenance; its old source-EPUB path is relative to the
original canonical folder, not this trial. The trial's own `manifest.json`
identifies that folder, source hashes and every edit.

Run `python3 assemble.py` from this folder to rebuild the two complete Markdown
reading copies. It checks frozen baseline hashes, replays the explicit edit
ledger against every source, verifies retained chapter and heading order against explicit exclusions, and writes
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
[3. The Borrowed Shift](REVIEW-BODY-03-THE-BORROWED-SHIFT.md) is reviewed and
retained unchanged. [4. The Quiet Table](REVIEW-BODY-04-THE-QUIET-TABLE.md) is
also reviewed and retained unchanged.
[5. The Three-Legged Route](REVIEW-BODY-05-THE-THREE-LEGGED-ROUTE.md) is
reviewed and retained unchanged.
[6. The Second Gate](REVIEW-BODY-06-THE-SECOND-GATE.md) tests one seven-word
narrative cut after Daniel’s renewal question; its dialogue and conditions
remain intact. [7. The Clean Contract](REVIEW-BODY-07-THE-CLEAN-CONTRACT.md)
is reviewed and retained in its current trial form, including the procurement
exchange cut. [8. The Exercise Layer](REVIEW-BODY-08-THE-EXERCISE-LAYER.md)
retains its argument and ending with the author-approved ferry clarification.
All eight retained Body chapters are reviewed; see [the pass summary](BODY-PASS-2026-12-05.md).
The next narrative chapter is Ninety Days Old, in Mind.
The Lung Room remains removed by author decision and is skipped.
Recommendations remain distinct from author acceptance.

The removal is an explicit author decision; promotion of the full comparison
and EPUB rebuilding remain separate from this ongoing Markdown pass.
