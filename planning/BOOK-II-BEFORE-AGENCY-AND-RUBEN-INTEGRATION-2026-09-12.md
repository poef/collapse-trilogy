# Book II: Before Agency, Ruben and Amsterdam casualty correction

## Status

**AUTHOR-REQUESTED / IMPLEMENTED.** Add the author's “Before Agency” recap
before the first movement and “Aftercare”; integrate the approved B2V02 Ruben
reply. The author also corrects the assistant's reliance on a contradictory
Book II sentence: **Tariq is the only person who dies at Amsterdam Centraal.**
Repair that sentence rather than changing the established Book I outcome.

Active manuscript: `manuscript/COLLAPSE-BOOK-II-MANUSCRIPT-V5.md`.
Active EPUB: `manuscript/COLLAPSE-BOOK-II-MANUSCRIPT-V5.epub`.
Pre-pass comparison:
`manuscript/COLLAPSE-BOOK-II-MANUSCRIPT-V5-BEFORE-RECAP-AND-RUBEN-2026-09-12.md`.

Current manuscript: **51,689 words, 37 narrative chapters**, plus the new
unnumbered recap. The recap has 176 prose words (179 including its Markdown
heading). Net increase across the pass: 180 whitespace-delimited words,
including the additional separator. No commit.

## Recap treatment and source

The author supplied the recap twice in the same message, with a third version
of the final paragraph appended. Use the first complete five-paragraph version
once, retaining its more precise “assurance attributed to” wording. Remove the
duplicated paste and redundant final variant. No expansion or stylistic revision
of the supplied recap is made.

The assistant initially proposed “The person below died” because “Cleared”
referred to plural deaths. The author explicitly rejected that inference:
Book I establishes that only Tariq dies. Restore the author's exact “One person
died” and correct “Cleared.” The intermediate state remains in the temporary
verification directory as provenance, not as a new story decision.

The recap front-loads technology and the incident's known findings before the
grief opening. This offers orientation for readers entering at Book II, at the
cost of delaying the kettle opening and revealing some information before its
later dramatization. The author requests this placement. The chapter's new
received Recall exchange remains in place: a factual recap does not replace
experiencing the interface from Samira's viewpoint.

## Ruben — approved B2V02

In “Bad With Context,” replace:

> “Because people make injury into character before they know what else to do with
> it.”

with:

> “I'd rather not spend the morning talking about my hand. Can we sit down?”

Moth's question and Ruben sitting down afterward remain unchanged. The line
refuses the immediate conversation without asserting a theory of characterization
or inventing an injury history. One word removed.

## Amsterdam continuity correction

In “Cleared,” replace:

> At Amsterdam, people had died while jurisdictions worked out who could answer
> for a particular stretch of infrastructure.

with:

> At Amsterdam, people had needed help while jurisdictions worked out who could
> answer for a particular stretch of infrastructure.

The surrounding argument for named emergency contacts remains. One word added.
This repairs an erroneous implication of multiple fatalities. It does not
change the uncertain rescue counterfactual, the eleven-second interval, the
second receiver or Pieter's responsibility. A targeted Book II casualty-language
scan found no other explicit assertion of additional Amsterdam deaths. References
to other affected families do not themselves assert fatalities and are retained.

## EPUB and verification

The recap has a separate XHTML document and an entry in both EPUB contents
formats. It follows the book title and precedes the first movement / “Aftercare.”
The first movement heading moves from the title document to the beginning of
“Aftercare” so it still introduces the story after the recap. Existing chapter
IDs and destinations remain stable; no narrative chapter is added or renumbered.

Changed content: the title document's movement-heading placement, the matching
heading at “Aftercare,” Ruben's reply and the sentence in “Cleared.” Added content:
`EPUB/text/before-agency.xhtml`. The manifest, spine and both navigation documents
include the recap. All other archive entries remain byte-identical.

Verification confirms the exact recap insertion and two prose replacements
against the pre-pass manuscript; the full EPUB reading text matches the final
Markdown. ZIP integrity, XML, internal links and navigation order pass.
EPUBCheck reports no errors or warnings. Books I and III are unchanged by this
pass. Verification and source snapshots:
`/tmp/collapse-book-ii-recap-ruben-2026-09-12/`.

## Review handoff

B2V02 is integrated. B2V01 (Moth's “Reality was persuaded” answer) remains
unapproved; the request to continue did not approve it. B2V03, Lena's warning
in “The Protected Man,” is the next unpresented finding. Do not treat the
recap approval or the casualty correction as approval of other voice changes.
