# New Chat Handoff - Collapse Trilogy - 5 September 2026

## Use

This is the compact handoff for starting a new chat on the *Collapse* trilogy.
Read this first, then `planning/STATUS.md`, `DECISIONS.md`, `CANON.md`, and the
current authority files named by `STATUS.md`.

The collaborator should act as a critical literary collaborator, not a reflexive
helpful assistant. Challenge ideas when they weaken the novels, preserve residue,
and do not turn every scene into optimized thematic machinery.

## Candidate dialogue diagnostic for Books II and III — 10 September 2026

At the author's request, `planning/BOOK-II-III-DIALOGUE-DIAGNOSTIC-CANDIDATE-2026-09-10.md`
records the Recall-aware voice discussion for possible later review. It separates
shared-context ellipsis from rhetorical sameness and adds a reader-consequence
check to the critic's three questions. It retains cautions about successful Recall,
ordinary human understanding, cultural variation and voices reduced to functions.
This is a candidate method, not an adopted craft rule or an audit finding.
The older August semantic-layer note is linked; its categorical off-Recall fluency
contrast is flagged for testing, not silently superseded. No manuscripts changed.

## Front-matter title simplified — 10 September 2026

At the author's request, the front-matter page now reads **Emergence**, followed
by Auke van Slooten and the existing fiction notice. The Collapse heading and
Book I subtitle are removed from active V7 Markdown and the EPUB in
`books/Collapse - Emergence.epub`; its contents entry now reads Emergence.
This extends the preceding cover-only change to the interior title presentation.
All narrative, afterword, cover and CSS documents are unchanged; links verified.
EPUB filename and bibliographic metadata remain unchanged.

## Cleaner cover and new EPUB location — 10 September 2026

The author requested a cleaner cover using the corrected red-mug artwork
`cover-art/ChatGPT Image Sep 10, 2026, 08_10_58 PM.png`. The new derivative is
`cover-art/EMERGENCE-COVER-V2.png`, showing only **Emergence** and **Auke van Slooten**.
This supersedes the earlier cover source and its Collapse / Book I typography.
Earlier artwork and finished cover are preserved. Prompt and provenance:
`cover-art/EMERGENCE-COVER-V2-PROMPT.md`.

The author moved and renamed the active Book I EPUB to
`books/Collapse - Emergence.epub`. Update that file for future builds; do not
recreate the old manuscript-directory EPUB. Markdown authority remains
`manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7.md`. Use the V2 cover with the existing
build flags below, including `--epub-title-page=false`. Interior titles and
metadata are unchanged: this request changes the cover presentation only.
The EPUB's embedded cover was replaced and every other archive entry verified
byte-identical. Verification: `/tmp/collapse-clean-cover-2026-09-10/verification.json`.

## EPUB title page removed — 10 September 2026

At the author's request, the generated title-only page after the cover is removed.
The cover now leads directly to the manuscript front matter and fiction notice.
Use `--epub-title-page=false` for all future Book I builds, in addition to the
cover, metadata and movement settings below. Manuscript text, cover, afterword,
CSS and all chapter documents are unchanged; EPUB internal links were verified.
This supersedes the earlier generated-title-page presentation.

## Cover, afterword and fiction notice — integrated, 10 September 2026

The author approved adding the red-mug cover, the personally revised afterword
and the existing fiction notice. Book I V7 and its rebuilt, verified EPUB now
include all three. The afterword retains the author's exact wording and
*Author-Director* signature, name and Enschede/date on separate lines; the earlier
explanatory role paragraph was removed by the author. It is separate back matter,
outside Movement V, with its own contents entry. The notice is in front matter.

This supersedes the provisional/unintegrated status and word counts below.
The standalone drafts remain comparison sources; no publication prose is pending.
All 46 narrative chapters and five movements are unchanged. Books II and III
and the original artwork are unchanged.

**Build authority:** retain `--toc-depth=2 --split-level=2`,
`--metadata=author:"Auke van Slooten"`, title `Collapse: Emergence`,
language `en`, existing CSS, and
`--epub-cover-image=cover-art/COLLAPSE-BOOK-I-EMERGENCE-COVER.png`.
Cover source and typography prompt are recorded in
`cover-art/COLLAPSE-BOOK-I-EMERGENCE-COVER-PROMPT.md`.
See `planning/BOOK-I-AUTHOR-AFTERWORD-FICTION-NOTICE-2026-09-10.md`.

## Afterword adds author-director role — provisional, 10 September 2026

At the author's request, the current afterword uses “author-director” and explains
it as shaping the project, directing revisions and selecting the final text rather
than writing all the prose oneself. It is 123 words. The preceding 99-word trial
is preserved as `COLLAPSE-AFTERWORD-BEFORE-AUTHOR-DIRECTOR-2026-09-10.md`.
Afterword and fiction notice remain unintegrated; manuscript and EPUB are unchanged.
See `planning/BOOK-I-AUTHOR-AFTERWORD-FICTION-NOTICE-2026-09-10.md`.

## Afterword simplified — still provisional, 10 September 2026

The author requested less thematic framing to avoid anticipating Book III's
reveal. The current `COLLAPSE-AFTERWORD-PROVISIONAL-2026-09-10.md` is 99 words,
limited to explicit ChatGPT writing/editing/criticism credit and the drafting
process. The 268-word first trial is preserved as
`COLLAPSE-AFTERWORD-BEFORE-SIMPLIFICATION-2026-09-10.md` in the same directory.
The afterword and unchanged fiction notice still await approval. No manuscript
or EPUB changed. See `planning/BOOK-I-AUTHOR-AFTERWORD-FICTION-NOTICE-2026-09-10.md`.

## Author credit added; publication text provisional — 10 September 2026

Auke van Slooten is now credited in Book I V7's title matter and the rebuilt,
verified EPUB's title page and author metadata. The author requested an afterword
disclosing extensive ChatGPT use as writer, editor and critic. That afterword and
a proposed fiction notice are separate, unintegrated drafts in
`manuscript/book-1-provisional-chapters/COLLAPSE-{AFTERWORD,FICTION-NOTICE}-PROVISIONAL-2026-09-10.md`.
See `planning/BOOK-I-AUTHOR-AFTERWORD-FICTION-NOTICE-2026-09-10.md`.

The proposed notice acknowledges autobiographical sources instead of asserting
all resemblance is unintentional. Its wording and the afterword await author
judgment. Narrative prose and five-movement structure are unchanged; the chapter
review remains complete. Future Book I EPUB builds must include
`--metadata=author:"Auke van Slooten"` and retain `--toc-depth=2 --split-level=2`.
Earlier statements that no prose draft is pending exclude these new publication
texts and are superseded to that extent.

## Five Book I movements restored — integrated, 10 September 2026

The author requested the five movements from the first version. Book I V7 and
its rebuilt, verified EPUB now restore the boundaries preserved by the five
original component drafts. See `planning/BOOK-I-FIVE-MOVEMENTS-RESTORED-2026-09-10.md`.
The movements begin with “There was no back,” “At first there was no we,”
“The Neer Camp,” “Terms,” and “No confirmation, no memory.” They contain
11 / 7 / 8 / 11 / 9 chapters. All 46 chapter texts and their order are unchanged.
The first divider precedes the confession, which still leads directly into Berlin.

**Current formatting/build authority:** movement headings are level 1, narrative
chapter headings level 2, and internal headings level 3. Build Book I EPUB with
`--toc-depth=2 --split-level=2`; do not reuse the earlier depth-1 settings or
level-1 chapter extraction assumptions. The EPUB contents nests chapters beneath
movements and retains separate chapter documents. The preceding manuscript is
preserved as `manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7-BEFORE-MOVEMENTS-2026-09-10.md`.
No prose trial is pending. Book II revision concerns below remain recorded work.

## Book II continuity concerns recorded — 10 September 2026

The author agreed to keep Book I's approved ending and record a focused set of
Book II revision concerns. See `planning/BOOK-II-AMSTERDAM-INVESTIGATION-CONTINUITY-REVISION-NOTES-2026-09-10.md`.
The later pass should connect the 2011 consultancy to Veld & Co. (2037), clarify
the relationship between the early 14:07 message handling and the later closure
decision, account explicitly for the eleven seconds and second receiver, and
distinguish the approval copy from preservation of the pre-review incident state.

The causal relationship between the two decision points remains unresolved;
no mechanism is selected by this note. Preserve uncertainty about survival and
Pieter's responsibility. These are recorded revision debts, not drafted repairs
or authorization to begin a prose pass. Book I's chapter review remains complete;
all manuscripts and EPUBs are unchanged by this planning update.

## Approved “The record” — Book I chapter pass complete, 10 September 2026

The author approved the 1,623-word revised ending after the critic's review.
Book I V7 and its rebuilt, verified EPUB contain the REVISED standalone verbatim.
The 1,770-word original remains preserved alongside it in
`manuscript/book-1-provisional-chapters/COLLAPSE-RECORD-{BEFORE,REVISED}-2026-09-10.md`.
See `planning/BOOK-I-RECORD-REVIEW-2026-09-10.md` for provenance and trade-offs.

The ending reveals what Samira could not see during the catastrophe, preserves
uncertainty about rescue, and makes Pieter's continuing ability to defend his work
part of the loss. The current approval relies on assurance attributed to the
2011 dissolved consultancy; the renewed-credential mechanism is superseded.
The deferred Book I credential repair is now integrated. The distinct 2037
Veld & Co. entity and the explanation of the lineage remain for Book II.
Samira's refusal and the retrospective connection to the opening remain.

This completes the sequential Book I chapter-review pass. No provisional chapter
awaits approval. This is not a full fresh read-through or comprehensive trilogy
continuity audit. Books II and III are unchanged by this integration. Do not begin
new review or revision automatically. Earlier pending and resume statements below
are superseded.

## Provisional “The record” — awaiting approval, 10 September 2026

The author requested a revision under explicit ending guardrails: Book I must
hurt, partly earn the opening confession, and open Book II's mystery without
outside interference absolving Pieter. The 1,623-word REVISED standalone and exact
1,770-word BEFORE are in `manuscript/book-1-provisional-chapters/` as
`COLLAPSE-RECORD-{BEFORE,REVISED}-2026-09-10.md`. See
`planning/BOOK-I-RECORD-REVIEW-2026-09-10.md` for changes and trade-offs.

The pause is discovered here. Pieter recognizes work he can still defend; the
settlement/door distinction and transponder are clearer. A current approval relies
on assurance attributed to the 2011 dissolved consultancy, without a new signing
credential or an explanation of how the influence persists. Samira's question
prevents the discovery from offering absolution. The reconstruction refusal and
retrospective numbering remain. “Buffer” and the empty-square printer hook are
removed. Book I V7 and its EPUB remain unchanged pending author judgment.
The credential repair is proposed in this trial, not yet integrated. Book II is
unchanged. Approval would complete the sequential chapter pass, not a full new
read-through or comprehensive trilogy audit. Earlier resume statements are
superseded.

## Approved “Amsterdam Centraal” — integrated, 10 September 2026

The author approved the 1,915-word version withholding the pause and explicit
incorporation disclosure. It is integrated verbatim into Book I V7 and its
rebuilt, verified EPUB. The exact original and preceding trial remain in
`manuscript/book-1-provisional-chapters/`; the approved text is
`COLLAPSE-AMSTERDAM-CENTRAAL-REVISED-2026-09-10.md`. See
`planning/BOOK-I-AMSTERDAM-CENTRAAL-REVIEW-2026-09-10.md` for provenance.

Preserve the distinction between Samira's immediate uncertainty and the later
investigation's account of what her claim changed. The western stairs, telephone
correction, natural reassurance and unchanged ending remain. No trial is pending.
Resume the chapter review at **“The record — Amsterdam, October 2048,”** including
the deferred consultancy-credential repair. Earlier pending and resume statements
below are superseded.

## Provisional “Amsterdam Centraal”: withheld incorporation — 10 September 2026

The author chose to reserve the visible pause and confirmation of the claim's
incorporation for “The record.” The new 1,915-word REVISED standalone preserves
Samira's uncertainty about what acknowledgment accomplishes. Its final display
says the claim is retained for audit and rescue planning, without asserting that
it was excluded from the decision. The assistant offers practical reassurance
about rescue. The western stairs, telephone correction, crowd cuts, “Keep the
door open,” countdown and ending remain.

Files are in `manuscript/book-1-provisional-chapters/`:
`COLLAPSE-AMSTERDAM-CENTRAAL-REVISED-2026-09-10.md` is the current trial;
`COLLAPSE-AMSTERDAM-CENTRAAL-BEFORE-WITHHELD-INCORPORATION-2026-09-10.md`
preserves the preceding 1,935-word trial. The exact 1,989-word original remains
BEFORE. See `planning/BOOK-I-AMSTERDAM-CENTRAAL-REVIEW-2026-09-10.md`.
Book I V7 and its EPUB remain unchanged. Await author judgment before integration.
This explicitly supersedes the prior trial's early disclosure of incorporation.
After approval, review “The record,” including the deferred credential repair.

## Provisional “Amsterdam Centraal” — awaiting approval, 10 September 2026

The author requested a restrained trial following review. The 1,935-word revision
and exact 1,989-word original are in `manuscript/book-1-provisional-chapters/` as
`COLLAPSE-AMSTERDAM-CENTRAAL-{BEFORE,REVISED}-2026-09-10.md`. See
`planning/BOOK-I-AMSTERDAM-CENTRAAL-REVIEW-2026-09-10.md` for scope and trade-offs.

The trial clarifies why the western hall still needs protection after the eastern
zone empties, makes the claim's brief effect on the countdown visible, and replaces
the final “not composable” display with its inclusion in the isolation review.
Samira asks to keep the door open. Some repeated crowd and institutional detail
is trimmed; the countdown, family exchanges and ending remain. Book I V7 and its
EPUB are unchanged. Await the author's judgment before integration.
After approval, review “The record,” including the deferred credential repair.
Earlier no-pending-trial and resume statements below are superseded.

## Approved separation/civic revisions — integrated, 10 September 2026

The author approved all three revisions after reading them, including the final
48-word coordination addition in Nijmegen. Book I V7 and its rebuilt, verified
EPUB contain “The shared account” (1,134 words), “The city remembers” (1,142 words)
and “The right to opacity” (1,297 words) verbatim from the REVISED standalones.
The 3,573-word combined reading copy, originals and earlier trial remain in
`manuscript/book-1-provisional-chapters/`. See
`planning/BOOK-I-CIVIC-RECALL-SEQUENCE-REVIEW-2026-09-10.md` for provenance.

Preserve Jasper's release from continuing mutual rules, the city's useful
coordination and Pieter's partial view, and the distinction between consenting
to experience a reconstruction and committing it to an archive. The restaurant
ending is unchanged. Both Henk episodes remain in the earlier manuscript; the
approved callback selects the cursor reversal and lunch. The author also accepted
Recall's name first appearing without a naming scene in “The red mug.”

No trial remains pending. “The cheese is not neutral” was reviewed and retained
unchanged. Resume with **“Amsterdam Centraal — October 2048,”** then “The record.”
The known consultancy-credential continuity issue remains for that ending review.
Earlier pending and resume statements below are superseded.

## Provisional separation/civic revisions — awaiting approval, 10 September 2026

The author accepted the review of the next four chapters. “The cheese is not
neutral” is retained unchanged; its review is complete. The other three chapters
have new provisional standalones and a combined reading copy in
`manuscript/book-1-provisional-chapters/`:
`COLLAPSE-CIVIC-RECALL-SEQUENCE-{BEFORE,REVISED}-2026-09-10.md`.
Original: 3,856 words. Trial: 3,573 words. See
`planning/BOOK-I-CIVIC-RECALL-SEQUENCE-REVIEW-2026-09-10.md` for files and trade-offs.

“The shared account” has one clarifying Jasper line. “The city remembers” retains
successful evacuation while repairing Henk's callback and reducing explanations.
“The right to opacity” clarifies permitted reconstruction without storage,
locates the refuge in Amsterdam, and gives the station's alternative a credible
case. The emergency exception, refuge extension and restaurant ending remain.
Following critic feedback, the author requested a 48-word addition to Nijmegen:
Pieter sees coordinated journeys before he can trace how they came together.
The chapter is now 1,142 words; the preceding trial and bundle are preserved as
BEFORE-EMERGENCE-ADDITION comparisons. The other two trials are unchanged.
Book I V7 and its EPUB are unchanged. Await author approval of these trials.
After integration, resume “Amsterdam Centraal,” then “The record”; the known
credential repair remains separate. Earlier pending and resume statements below
are superseded.

## Approved early Recall sequence — integrated, 10 September 2026

The author approved all three revisions, including the restored household
automation distinction. Book I V7 and its rebuilt, verified EPUB contain
“No confirmation, no memory” (1,474 words), “The red mug” (1,370 words) and
“What survives translation” (1,288 words) verbatim from the REVISED standalones.
The 4,132-word approved sequence, original and earlier trial remain in
`manuscript/book-1-provisional-chapters/`. See
`planning/BOOK-I-EARLY-RECALL-SEQUENCE-REVIEW-2026-09-10.md` for provenance.

Preserve selective development: one difficult session, signs of recurring visits,
staged home use, the promise to Noor, public work and friendship. Household
automation precedes Recall; the restored sentence makes this explicit without
changing the dates. No trial remains pending. Resume sequential review with
**“The cheese is not neutral — Amsterdam, 2037.”** The wider structural reading
did not complete the later chapters' prose reviews. Earlier pending and resume
statements below are superseded.

## Provisional early Recall sequence — awaiting approval, 10 September 2026

The author requested a joint rewrite of “No confirmation, no memory” (2033),
“The red mug” (2034) and “What survives translation” (2036), with important
development shown and other visits apparent without a complete process chronicle.
The 4,132-word trial and 4,693-word original are available together as
`manuscript/book-1-provisional-chapters/COLLAPSE-EARLY-RECALL-SEQUENCE-{BEFORE,REVISED}-2026-09-10.md`.
Individual chapter comparisons are in the same directory. See
`planning/BOOK-I-EARLY-RECALL-SEQUENCE-REVIEW-2026-09-10.md` for scope and trade-offs.

The trial adds one difficult session in which Pieter's batching of confirmations
makes Samira's experience worse, establishes continued work and staged home use,
and reduces the municipal chapter's explanatory and philosophical exchanges.
The promise to Noor, municipal benefit, notebook and friendship remain.
The author subsequently approved restoring “None of this required the memory
prototype” in “The red mug” to distinguish existing household automation from
Recall. The chapter is now 1,370 words; prior trials are preserved as
BEFORE-AUTOMATION-CLARIFICATION comparisons. No technology dates changed.
Book I V7 and its EPUB are unchanged. Await the author's judgment on the sequence;
do not integrate individual trials automatically. Later chapters were read for
structure and dependencies, not revised. Earlier no-pending-trial and resume
statements below are superseded.

## Approved “The option” — integrated, 10 September 2026

The author approved the 1,354-word revision following the critic's review.
Book I V7 and its rebuilt, verified EPUB contain the REVISED standalone verbatim.
The original and approved revision remain in `manuscript/book-1-provisional-chapters/`
as `COLLAPSE-OPTION-{BEFORE,REVISED}-2026-09-10.md`. See
`planning/BOOK-I-OPTION-REVIEW-2026-09-10.md` for provenance and trade-offs.
The appointment concerns existing memory aids; the new memory device remains
experimental. Preserve the accurate kitchen callback, Pieter's broken promise
and Renske's final speech. No trial remains pending. Resume sequential review at
**“No confirmation, no memory — 2033.”** Earlier pending and resume statements
below are superseded.

## Provisional “The option” — awaiting approval, 10 September 2026

The author requested a trial after review. The 1,354-word revision and exact
1,559-word original are standalone files in `manuscript/book-1-provisional-chapters/`
as `COLLAPSE-OPTION-{BEFORE,REVISED}-2026-09-10.md`. Book I V7 and its EPUB
remain unchanged. See `planning/BOOK-I-OPTION-REVIEW-2026-09-10.md` for scope,
trade-offs and the provisional booking arrangement.
The trial repairs the callback to Renske's chosen disclosure, distinguishes an
existing memory-aid assessment from experimental memory work, and reduces repeated
interpretation while retaining Pieter's promise, workaround and Renske's final
speech. Await the author's judgment before integration. The next chapter after
approval is “No confirmation, no memory — 2033.” Earlier no-pending-trial and
resume statements below are superseded.

## Approved “Proof” — integrated, 10 September 2026

The author approved the 1,446-word revision with the restored sensory sentence
at the proposal's decisive moment. Book I V7 and its rebuilt, verified EPUB
contain the REVISED standalone verbatim. The original, earlier trial and approved
version remain in `manuscript/book-1-provisional-chapters/`; see
`planning/BOOK-I-PROOF-REVIEW-2026-09-10.md` for files and trade-offs.
The chapter distinguishes setup time from learning personal feedback and replaces
the delayed commercial launch with the proposed public-interest pilot.
No trial remains pending. Resume sequential review at **“The option — 2033.”**
Check its callbacks against the revised Renske encounters and its proposed
memory-support work. Earlier pending-trial and resume statements are superseded.

## Approved “Other people’s Pieter” — integrated, 10 September 2026

The author approved the 1,025-word revision. Book I V7 and its rebuilt, verified
EPUB contain the REVISED standalone verbatim. The original and approved version
remain in `manuscript/book-1-provisional-chapters/` as
`COLLAPSE-OTHER-PEOPLES-PIETER-{BEFORE,REVISED}-2026-09-10.md`.
See `planning/BOOK-I-OTHER-PEOPLES-PIETER-REVIEW-2026-09-10.md` for provenance,
trade-offs and the link into the hearing. No trial remains pending.
Resume sequential review with **“Proof — 2033.”** Earlier pending-trial and
resume statements below are superseded.

## Approved “Arriving in time” — integrated, 10 September 2026

The author approved the 1,177-word revision, including the location repair.
Book I V7 and its rebuilt, verified EPUB contain the REVISED standalone verbatim.
The chapter stays in Renske's viewpoint; she chooses to disclose the market
incident, and the flat faces a street rather than the market. They pass the market
on their walk towards the tram stop. Original, pre-location-repair trial and
approved REVISED standalones remain in `manuscript/book-1-provisional-chapters/`.
See `planning/BOOK-I-ARRIVING-IN-TIME-REVIEW-2026-09-10.md` for provenance.
No trial remains pending. Resume sequential review at
**“Other people’s Pieter — 2032.”** Earlier pending-trial and resume statements
below are superseded.

## Approved “Renske’s Tuesday” — integrated, 10 September 2026

The author approved the 994-word revision, including the clarified first
introduction of the laundry vote. Book I V7 and its rebuilt, verified EPUB now
contain the REVISED standalone verbatim. Original and approved versions remain
in `manuscript/book-1-provisional-chapters/` as
`COLLAPSE-RENSKES-TUESDAY-{BEFORE,REVISED}-2026-09-10.md`; the trial before the
laundry clarification is also preserved. See
`planning/BOOK-I-RENSKES-TUESDAY-REVIEW-2026-09-10.md` for provenance.
No trial remains pending. Resume sequential review at **“Arriving in time — 2031.”**
Check its viewpoint handling and market inference; the mother's study exclusion
is now explicit in the invitation. Earlier pending-trial and resume statements
below are superseded.

## Approved laboratory-visit bridge — integrated, 9 September 2026

The author approved the added paragraph with “the neural-interface company”
clarifying which stake is offered. The 1,793-word chapter is integrated verbatim
into Book I V7 and its rebuilt, verified EPUB. The addition is 64 words.
BEFORE, REVISED trial and APPROVED standalones are preserved in
`manuscript/book-1-provisional-chapters/` as
`COLLAPSE-SIGNALS-NOBODY-CAN-USE-{BEFORE,REVISED,APPROVED}-VISIT-BRIDGE-2026-09-09.md`.
See `planning/BOOK-I-LABORATORY-VISIT-BRIDGE-2026-09-09.md` for provenance.
Burgos, the eight-year gap and the institute removal remain intact.
No trial remains pending. Resume sequential review at **“Renske’s Tuesday — 2031.”**
Earlier pending-trial and resume statements below are superseded.

## Approved “Winter calibrations” — integrated, 9 September 2026

The author approved the 977-word revision. Book I V7 and its rebuilt, verified
EPUB now contain it verbatim. The original (965 words) and approved REVISED
standalones remain in `manuscript/book-1-provisional-chapters/` as
`COLLAPSE-WINTER-CALIBRATIONS-{BEFORE,REVISED}-2026-09-09.md`.
See `planning/BOOK-I-WINTER-CALIBRATIONS-REVIEW-2026-09-09.md` for the review
and trade-offs. Resume sequential review with **“Renske’s Tuesday — 2031.”**
No trial remains pending. Earlier resume positions below are superseded.

## Approved “Bad music” — integrated, 9 September 2026

The author approved the 746-word revision. Book I V7 and its rebuilt, verified
EPUB now contain it verbatim. The BEFORE (1,069 words) and approved REVISED
standalones remain in `manuscript/book-1-provisional-chapters/` as
`COLLAPSE-BAD-MUSIC-{BEFORE,REVISED}-2026-09-09.md`.
See `planning/BOOK-I-BAD-MUSIC-REVIEW-2026-09-09.md` for scope and trade-offs.
Resume sequential review with **“Winter calibrations — 2026–2031.”** No trial
remains pending. Earlier resume positions below are superseded.

## Current resume point — 9 September 2026

“The wrong product — 2026” has its author-approved 890-word revision integrated
verbatim into Book I V7 and its rebuilt, verified EPUB. The original and approved
REVISED standalone remain in `manuscript/book-1-provisional-chapters/` as
`COLLAPSE-WRONG-PRODUCT-{BEFORE,REVISED}-2026-09-09.md`.
See `planning/BOOK-I-WRONG-PRODUCT-REVIEW-2026-09-09.md` for the review and critic's
signal-versus-sound question. Resume with **“Bad music — 2026.”** Its experiments
should leave room to distinguish live feedback's usefulness from familiarity or
having something to listen for. This is a review question, not an instruction to
insert an explanation. No trial remains pending. Earlier resume positions below
are preserved history and superseded by this one.

## Relationship repair completed — 9 September 2026

The author authorized integrating Noor as Samira's close friend and Mila's
honorary aunt, with a separate partner for the separation. That partner is named
**Jasper**; Iris was considered and then retained in her existing role. No added
courtship chapters or Mila scenes. The passing daughter mention in “The record”
remains. The author subsequently chose a male partner and established Mila as the child
of an earlier, off-page relationship. Jasper's wider biography remains unspecified;
the prior Janne version is preserved for comparison.

Book I V7 now contains the revised separation, friendly game ending and 2032
mug-date repair. Book II V4 contains one “Aunt Noor” address and removes the
former-lover classification from the witnessing. Both EPUBs were rebuilt and
verified against their full manuscripts. Book III needed no changes.
See `planning/SAMIRA-NOOR-PARTNER-REVISION-PLAN-2026-09-09.md` for provenance,
comparison chapters, remaining private chronology questions and verification.
No relationship trial remains pending. Resume **“The wrong product — 2026”**;
its session-timing issue belongs to the continuing individual chapter review.

## Resume point — 9 September 2026

The sequential Book I prose review has completed “The room above the exchange —
2025.” All approved revisions through that chapter are integrated into V7 and
its verified EPUB; comparison drafts remain in `manuscript/book-1-provisional-chapters/`.
The approved Renske revision retains practical confidence, shared enjoyment and
the invitation-drafting vulnerability. Preserve viewpoint-specific attention
without making her generally tentative or the sentences cumbersome. See
`planning/BOOK-I-ROOM-ABOVE-THE-EXCHANGE-REVIEW-2026-09-09.md` for the experiment's
history and approved standalone. No trial remains awaiting integration.
Resume with **“The wrong product — 2026.”**
Review first, draft provisionally when requested, and integrate only after approval.
Do not fill the eight-year gap before the neural-company chapters: the author
explicitly values Pieter's selection of relevant experiences over complete biography.
See `planning/STATUS.md` for the chapter-by-chapter decisions and deferred threads.

## Active Manuscripts

- Book I active working copy: `manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7.md`
- Book II active working copy: `manuscript/COLLAPSE-BOOK-II-MANUSCRIPT-V4.md`
- Book I preserved reference: `manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V3.md`
- Book II preserved reference: `manuscript/COLLAPSE-BOOK-II-MANUSCRIPT-V2.md`

Current EPUB reading copies:

- `manuscript/COLLAPSE-BOOK-I-MANUSCRIPT-V7.epub` is the current Book I reading
  copy, rebuilt alongside approved V7 changes.
- `manuscript/COLLAPSE-BOOK-II-MANUSCRIPT-V4.epub` is the current Book II reading
  copy, rebuilt and verified against V4 after the 9 September relationship repair.

Book I V7 continues the no-Elias canon route. It removes the hidden-side /
Elias-world chapters from active Book I:

- `Yesterday they were younger`
- `There is now — 1997`
- `Leave the objection in`
- `Who shaped this? — 2047`

Those chapters remain quarry in V4 / git history, not current Book I chapters.
The active Book I opening is now the two-line confession followed directly by
Pieter in Berlin.

**Book I update — 8 September 2026:** Approved chapter revisions through HIP are
integrated. The institute and archival-meeting chapters are now removed from V7
and from Pieter’s biography, with the cut prose preserved separately. Do not
restore them or relocate their methods to satisfy the older plan. The consultancy
can first emerge at Amsterdam; Pieter’s co-authored algorithm comes from Recall’s
development. The author-approved business structural revision is also integrated,
after comparison with V1. Three standalone chapters are cut/merged, Formerly closes
The shape changed, and the Framewerk departure and Sidetone incident are rebuilt.
See `planning/BOOK-I-BUSINESS-REVISION-2026-09-08.md` for the implemented map,
restored V1 material and before/after comparison copies. The credential mismatch
between the two books remains a deferred repair. Consult `planning/STATUS.md`
and the 8 September decisions in `DECISIONS.md`.

Book II V2 is closed. Book II V4 is the current commercial/literary thriller-core
refactor target. The current Book II spine is the placement / assurance-list
thriller: a hidden method of preparing trust, not a general essay about future
governance.

Current Book II bridge decision, 28 August:

Do not make Dries hand over a second page, remnant or list-adjacent clue. The
list chase should grow from the Samira/Sanne meeting. At 09:00, Samira and Sanne
are counted because they are available. Their refusal defers the annex and creates
a human-assurance gap. The system then repairs that gap by widening toward other,
less direct humans who can still be made reachable enough. Pieter recognizes this
bridge pattern; Moth needs evidence outside the live system because current traces
can be cleaned or summarized away. That route leads to Anouk, Lommerwoud and a
partial dated placement / assurance list.

## Current Reading / Process State

The author has committed the prior state and is actively chiseling the Book II V4
commercial core before rereading both books from scratch.

Do not resume blind prose drafting unless explicitly asked. The current work is
chapter-by-chapter refactor and pressure testing: thriller clarity first, then
reintegrate Samira/Tariq depth, Mila/Book III setup and literary texture without
letting the book become three books fighting for one spine.
Possible later editorial passes:

- Book I middle compression and payoff check;
- Book II V4 procedural compression and commercial-core continuity;
- voice/cadence differentiation across both books;
- clarity vs obliqueness pass;
- over-polished aphorism / "Not X. Y." tic pass;
- ordinary-reader accessibility pass.

Book I next-pass seed is demoted: do **not** add a boring-JASON seminar seed
unless reader tests prove Pieter's Book II awareness cannot be carried off-page or
inside Book II. The no-Elias route works partly because Book I leaves the hidden
side unexplained.

## Book III: Current Strongest Shape

Book III provisional title: **Chrysalis**.

Current strongest form is no longer a straightforward linear post-JANUS thriller.
It is a **time-jump mosaic / inverse Canterbury** with interstitial world-noise
and a hidden Pieter frame that appears only at the end.

Primary files:

- `planning/BOOK-III-CHRYSALIS-TOUCHSTONE-2026-08-25.md`
- `planning/BOOK-III-CHRYSALIS-FORMAL-STRUCTURE-2026-08-25.md`
- `planning/BOOK-III-CHRYSALIS-FIRST-OUTLINE-2026-08-25.md`
- `planning/BOOK-III-JANUS-COMMON-REFERENCE-FRAME-2026-08-24.md`

High-level condition:

- Book III opens roughly eight to twelve years after Book II.
- Mila is a young adult, fully Recall-native, living in a less seamless Recall
  world.
- JANUS-style forecasting has been publicly banned, but rebuilt through necessary
  exemptions.
- Recall has been deliberately balkanized to slow convergence and preserve local
  plurality.
- Wealthy or connected people can often work around balkanization, creating a new
  continuity class structure.
- The world has not abandoned forecasting; it has publicly renounced a form of
  knowing it cannot stop needing.

Core formulations:

- **Book III is not about whether convergence can be stopped. It is about what
  must be kept of individual humanity so that convergent humanity remains
  essentially human.**
- **Humanity may become more continuous. But it must not become exhaustively
  available to itself.**
- **Humanity publicly renounces a form of knowing it cannot stop needing.**
- **JANUS-style forecasting is banned in principle and rebuilt in exceptions.**
- **The future has become over-represented.**
- **The need for continuity does not disappear when seamless infrastructure is
  banned. It migrates to people who can afford bridges.**

## Book III Form

Book III should not become Book II again. Avoid making Moth a major character
because her source/procedural discipline would pull the book toward another
investigation engine.

The book should feel at first like small stories, one after another, from a world
already changed by Book II. It is not an ensemble novel in the conventional sense.
Mila can be the strongest recurring anchor, but not the only route through the
book.

Open with an established character, probably Mila, to give the reader continuity
before revealing the formal experiment.

Use **attention handoff**:

- one story introduces a person, object, phrase, policy consequence, route,
  refusal or fragment that later becomes central elsewhere;
- do not make every handoff neat;
- some stories should remain only partly connected.

Working formulation:

> Crash-like contact plus Connections-like consequence.

## Body / Mind / Soul

Book III should provisionally be divided into three sections:

1. **Body**
2. **Mind**
3. **Soul**

Progression:

**Body:** the world needs coordination to keep people alive.

**Mind:** coordination requires memory, planning and prediction.

**Soul:** not everything that can be remembered, planned or predicted should
become available.

Body, Mind and Soul are stages of one developing historical event, not three
themed boxes. Convergence cannot be treated as alien: it was already present in
care, translation, adaptive routing, family context, institutional learning and
bodies being kept alive because systems shared enough state.

The hidden deep plot is a coming-of-age movement, but do not say this directly in
prose. The "young person" is emergent humanity itself, seen through many local
lives.

## Book III Must Do

- Make convergence visible through lived recurrence, not explanation.
- Show separate lives becoming harder to keep separate.
- In the Body movement, handoffs should be sensory before structural: food, hands,
  breath, pain, sleep, blood, water, weight, touch, hunger, fatigue, care, work,
  birth, aging, death.
- Show the future from inside many lives, cultures, places, social positions and
  life stages; do not let the Dutch egalitarian baseline quietly stand in for the
  world.
- Keep convergence visible as leakage: in every story, something local becomes
  usable elsewhere, benefiting someone and exposing, diminishing, misreading or
  absorbing someone else.
- Let each story be partial and belong to someone; the book becomes complex by
  refusing to make any one version sovereign.
- Do not give every viewpoint Mila's ability to edit system language. Some people
  can only be recorded, route around, endure, ignore, misuse, or add one small
  fact beneath an unchangeable classification.
- Show the full human range. The world is morally complex, but not every person
  has to be; some people are foolish, selfish, dangerous, careless, incurious or
  simply wrong.
- Let earlier local actions affect later stories in distorted, partial,
  recognizable ways.
- Give the reader a vantage point no character, institution or model owns.
- Preserve ordinary residue and genuine unconnected life.
- Show decentralized agency: many partial acts push the whole in different
  directions.
- Let no act say **we solved it**.
- Keep Pieter peripheral but gravitational.
- Let Pieter's final book be one insufficient act responding to plurality the
  reader has already experienced, not the reason the stories matter.

## Returning Characters

Likely useful:

- **Mila:** strongest opening and recurring anchor; young adult Recall-native.
- **Samira:** present through Mila, Tariq's public memory, family pressure and
  refusal ethics; not a main protagonist.
- **Noor:** practical, bodily, food/object/family counterweight; useful in small
  doses.
- **Anouk:** older, perhaps on an advisory board; can see public JASON forming.
- **Pieter:** rare appearances; old, functioning, physically limited; background
  memory/viewpoint requests; final physical book.
- **Elias:** disgraced but not stupid; contaminated witness, not oracle.
- **Amara, Tijn, Lio:** possible parts of Mila's generation, but not a teen
  investigation squad.

Probably avoid as major engine:

- **Moth:** valuable if briefly present, but her major return risks repeating
  Book II's investigative/procedural mode.

## First Approximation Outline

Use `planning/BOOK-III-CHRYSALIS-FIRST-OUTLINE-2026-08-25.md` as a chapter-board
test only.

It sketches about forty possible chapters across Body, Mind and Soul:

- Body: Recall boundaries, heat/care pressure, continuity passage, stewards,
  migration/care translation failures, weather/climate exemptions, first illegal
  kindness.
- Mind: illegal forecasting definitions, compliance visits, Recall-native
  "remembering forward," legal forecasting failures, raids, counterforecasting,
  Anouk's vote, the world hiding who may forecast.
- Soul: useless week, exit community, pro-convergence case, Samira refusing public
  use, Pieter's memory requests, refusals, bad art, partial permissions, the
  public exception everyone wants, many small acts, Pieter stops answering, the
  physical book.

## Critical Warnings

- The mosaic must not become clever fragments instead of a novel.
- The hidden Pieter frame must not colonize the preceding stories.
- The reader should experience recognition, not puzzle-solving.
- Body / Mind / Soul must not become a syllabus.
- Soul must not become a sermon about art or paper purity.
- Book III must not reveal that one person, one archive, one model or one hidden
  decision was secretly "the cause."
- Pieter can be morally implicated without being the causal center.
- Preserve the final Book II witnessing: do not make Tariq useful again.

## Best Next Work

Before drafting Book III prose, the strongest next step is to test candidate
stories against the outline:

- What does this person want locally?
- What pressure does the post-2048 world apply?
- What action, refusal, harm or gift occurs?
- What vector does it push into the larger system?
- What residue travels, if any?
- Does the story work if the reader ignores the macrostructure?
- Does it preserve some remainder, or does everything become too useful?
