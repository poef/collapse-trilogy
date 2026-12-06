# Agency: completed chapter comparison

5 December 2026. **All 40 chapters reviewed; comparison edition built.**
Individual author decisions remain distinguished from provisional editorial cuts.
Completion of the pass and technical validation do not establish acceptance of
the trial as the new final edition.

## Reading copies

- [Completed trial EPUB](AGENCY-TRIAL.epub)
- [Frozen starting EPUB](baseline/AGENCY-BASELINE.epub)
- [Complete trial Markdown](AGENCY-TRIAL.md)
- [Complete prose diff](revision.diff)
- [Initial Aftercare-only trial](archive/initial-aftercare-2026-12-04/README.md)

The completed EPUB has its own identifier and dated trial label. It can coexist
with the baseline and the initial experiment. All three official final EPUBs
are untouched by this build.

## Scope and size

Thirty-two chapters contain changes; eight are retained byte-for-byte. The
chapter sources now total 60,246 whitespace words versus 60,921 in the baseline:
a net reduction of 675 words, about 1.11%, after the two author-approved restorations.
The initial completed trial had 60,218 words (703 fewer); it is preserved in
[the preceding-trial archive](archive/before-selective-restorations-2026-12-05/README.md).
See [the restoration note](SELECTIVE-RESTORATIONS-2026-12-05.md). This count excludes chapter headings
and scene-divider lines, includes date lines, and excludes the recap, movement
files and Afterword. It is a transparent comparison count, not a publisher's
formal word count.

The pass tests local repetition cuts and information-route or continuity
clarifications. It preserves the failure mechanisms, benefits, objections and
ordinary life on which the book depends. It is not a structural rewrite or a
claim that every proposed cut improves the book.

The final chapter is retained intact. Its access objection, risks of recording,
family vetoes, uncertainty about the moon story and final laugh remain. The Coda
keeps the return to February 2049 explicit after the longer aftermath chronology.

## Chapter disposition

“Changed” describes the comparison text, not blanket author acceptance. Consult
the individual review for the proposal, cost and any explicit author decision.
The first chapter's review remains in the README.

| Chapter | Title | Text against baseline | Review |
| --- | --- | --- | --- |
| 1 | Aftercare | Changed | [Review](README.md#aftercare-review-and-proposed-changes) |
| 2 | Negative Space | Changed | [Review](REVIEW-02-NEGATIVE-SPACE.md) |
| 3 | The Wrong Engine | Changed | [Review](REVIEW-03-THE-WRONG-ENGINE.md) |
| 4 | Correct | Changed | [Review](REVIEW-04-CORRECT.md) |
| 5 | What the Source Supports | Retained | [Review](REVIEW-05-WHAT-THE-SOURCE-SUPPORTS.md) |
| 6 | Thirty Minutes | Changed | [Review](REVIEW-06-THIRTY-MINUTES.md) |
| 7 | Under Review | Changed | [Review](REVIEW-07-UNDER-REVIEW.md) |
| 8 | The Correction | Changed | [Review](REVIEW-08-THE-CORRECTION.md) |
| 9 | What She Meant | Changed | [Review](REVIEW-09-WHAT-SHE-MEANT.md) |
| 10 | Before the Package | Changed | [Review](REVIEW-10-BEFORE-THE-PACKAGE.md) |
| 11 | The Protected Man | Changed | [Review](REVIEW-11-THE-PROTECTED-MAN.md) |
| 12 | Ask Badly | Changed | [Review](REVIEW-12-ASK-BADLY.md) |
| 13 | Maud’s Table | Changed | [Review](REVIEW-13-MAUDS-TABLE.md) |
| 14 | Until Nine | Changed | [Review](REVIEW-14-UNTIL-NINE.md) |
| 15 | Name One | Changed | [Review](REVIEW-15-NAME-ONE.md) |
| 16 | The House Rests | Changed | [Review](REVIEW-16-THE-HOUSE-RESTS.md) |
| 17 | Cleared | Changed | [Review](REVIEW-17-CLEARED.md) |
| 18 | The Woman in Lille | Retained | [Review](REVIEW-18-THE-WOMAN-IN-LILLE.md) |
| 19 | Preservation | Changed | [Review](REVIEW-19-PRESERVATION.md) |
| 20 | The Names Came First | Changed | [Review](REVIEW-20-THE-NAMES-CAME-FIRST.md) |
| 21 | What Her Father Knew | Retained | [Review](REVIEW-21-WHAT-HER-FATHER-KNEW.md) |
| 22 | The Correction Around Her | Changed | [Review](REVIEW-22-THE-CORRECTION-AROUND-HER.md) |
| 23 | Bad With Context | Changed | [Review](REVIEW-23-BAD-WITH-CONTEXT.md) |
| 24 | The Public Side | Changed | [Review](REVIEW-24-THE-PUBLIC-SIDE.md) |
| 25 | No Blessing | Changed | [Review](REVIEW-25-NO-BLESSING.md) |
| 26 | The Name It Had Then | Changed | [Review](REVIEW-26-THE-NAME-IT-HAD-THEN.md) |
| 27 | Dead Rooms | Changed | [Review](REVIEW-27-DEAD-ROOMS.md) |
| 28 | Not Care | Changed | [Review](REVIEW-28-NOT-CARE.md) |
| 29 | No Longer Small | Retained | [Review](REVIEW-29-NO-LONGER-SMALL.md) |
| 30 | What She Signed | Changed | [Review](REVIEW-30-WHAT-SHE-SIGNED.md) |
| 31 | The Part That Helped | Changed | [Review](REVIEW-31-THE-PART-THAT-HELPED.md) |
| 32 | Not One Statement | Retained | [Review](REVIEW-32-NOT-ONE-STATEMENT.md) |
| 33 | Already Disclosed | Changed | [Review](REVIEW-33-ALREADY-DISCLOSED.md) |
| 34 | What They Gave Us | Retained | [Review](REVIEW-34-WHAT-THEY-GAVE-US.md) |
| 35 | The Floor Opens | Changed | [Review](REVIEW-35-THE-FLOOR-OPENS.md) |
| 36 | What We Saw | Retained | [Review](REVIEW-36-WHAT-WE-SAW.md) |
| 37 | The Interview | Changed | [Review](REVIEW-37-THE-INTERVIEW.md) |
| 38 | The Open Position | Changed | [Review](REVIEW-38-THE-OPEN-POSITION.md) |
| 39 | The Unfinished Run | Changed | [Review](REVIEW-39-THE-UNFINISHED-RUN.md) |
| 40 | Allowed To End | Retained | [Review](REVIEW-40-ALLOWED-TO-END.md) |

## Validation and preservation

EPUBCheck reports no errors or warnings. All 50 reading documents retain their
order and headings. Complete text, paragraph boundaries and emphasis agree
with the trial Markdown. Against the frozen EPUB, differences occur only in the
trial title label and the 32 revised chapters. The eight retained chapters,
recap, six section dividers and Afterword match. Section dividers keep their
level-two presentation; the chapter list remains in reader navigation, not in
the reading flow. Embedded cover and stylesheet bytes match the existing assets.

The updated build checks fixed reviewed-source hashes, expected changed chapters,
supporting assets and the entire frozen baseline. It never rewrites baseline
files. Its generated manifest and diff now describe the full pass. The original
`source-protection.json` remains the dated initial snapshot; the separately
authorized Book I repairs are not rolled back to satisfy that historical snapshot.
A fresh before/after comparison protects the current final editions and all
unrelated manuscript files during this build.

The review remains open to reading judgment. In particular, compare whether the
local cuts leave enough room for anger, humour and interpretation; source fidelity
and EPUB validity cannot answer that literary question.
