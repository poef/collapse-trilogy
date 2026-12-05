# Book I — chronological memoir experiment

28 October 2026. **Separate experiment. Revised Movement I introduction approved
for this trial; movements II–V remain drafts.**

Start with the [five introductions](INTRODUCTIONS.md), or read them in the
[complete Book I comparison](COLLAPSE-BOOK-I-MEMOIR-TRIAL.md).
An [EPUB reading copy](COLLAPSE-BOOK-I-MEMOIR-TRIAL.epub) is also available.

The first introduction now combines the author's reflective reckoning with the
Recall walk. The woman explicitly offers to record it for Pieter; the incidental
shopping is removed. His “history books” remark concerns his own attachment to
paper. The transition ends: “Berlin, November 1989. I remember how much we
expected of the morning.” The world endings remain unnamed. This is an approved
refinement within the trial, not acceptance of the complete edition. The
[earlier introduction](archive/before-first-intro-author-revision-2026-10-28/01-movement-i.md)
and its assembled reading copies and manifest are preserved in that archive.

## The starting text

The baseline is [Book I V7](../COLLAPSE-BOOK-I-MANUSCRIPT-V7.md), byte-for-byte
identical to that file at commit `f9885e0`, the last September 12 commit before
the October restructuring. It has 47 chapters, five movements and 66,712
whitespace-delimited words including headings and markup. The source hash and
individual frame hashes are in [manifest.json](manifest.json).

The author chooses to begin with this intact version, add memoir introductions,
then assess possible compression. This supersedes the October 5 future opening
and historical braid **as the direction for the new experiment**. It also sets
aside the assistant's earlier selective-rebuild and cut-first approach. The
October 5 edition remains the last accepted edition and is preserved in
`final/book-i-collapse/`. The October 9 storm trials are preserved too.

All 47 source chapters remain unedited and in their original order. Neer remains.
No scene has been summarized or cut. The only changes in the assembled text are
the current Book I title, *Collapse*, and five marked insertions. Removing the
insertions and reversing that title change reproduces the source exactly.

## The new framing

**Author decision:** Book III Pieter looks back while the world is still changing
in ways he cannot foresee. His retrospective knowledge is bounded. This is not an
account from a settled civilization that can certify the meaning of his life.

**Assistant experiment:** Five first-person passages use Amsterdam, 2058 as their
dateline. The first follows the unchanged confession and precedes Berlin; the
other four precede the first chapter of their movement. This deliberately reopens
the earlier requirement that the confession lead immediately into Berlin.
The confession remains the first narrative text, preserving the closing Book III
echo. The frames now add 1,161 words including their datelines; the revised first
introduction is 268 words on the same measure.

The route recording, packing recollection, assistance
update and conversations about the account are new draft inventions. Their
specifics are not promoted to canon. Adela, continuing contact with Renske and
Samira, and the unfinished work of 2058 are grounded in Book III's current ending.
The frames do not identify the later institutional discoveries or label the
three world endings. They do not claim to explain every independent viewpoint
as Pieter's documented reconstruction.

## What this restoration reopens

The structural gain is a continuous accumulation of life and technology. Its
cost is losing the later edition's immediate dramatic future opening, historical
braid, neighbourhood material and subsequent scene revisions. Those later
achievements have not been judged expendable merely because this baseline is
earlier and shorter. Any restoration of them needs a separate reason after this
version has been read.

There is a specific unresolved conflict with the October 5 acceptance: V7's
“The right to opacity” places Samira's proposal, the station refuge and its
emergency exception in a hearing before the disaster. Later work deliberately
removed that construction. The intact baseline restores the chapter as text;
it does **not** silently re-approve its moral and causal arrangement. Review it
against the August 24 protection against designing the tragedy in advance and
the October 5 decision that Samira is not the author of the station amendment.
See [the acceptance record](../../planning/BOOK-I-ACCEPTANCE-2026-10-05.md).

## Reading questions before compression

1. Does the opening establish a science-fiction novel strongly enough? The date
   and mediated walk make the future explicit; they do not supply a new external
   plot. The added passage also delays Berlin's physical opening. That is a real
   cost to test, not a solved problem.
2. Do the frames sound like Pieter, with his continuing appetites and evasions,
   or like an editor providing the correct interpretation? II and IV are most
   exposed to the second risk because they precede work and control decisions.
3. Does the short third frame leave Neer's immersion intact? It is intentionally
   about shared life rather than an explanation of what the role-playing means.
4. Do repeated meals, visits and memory corrections make the frames too similar?
   III avoids borrowing the cupboard correction from Book III's ending, but II
   and V still need to earn their separate places. Five movement boundaries do
   not guarantee five equally useful interventions.
5. Does showing later contact with Renske and Samira weaken uncertainty about
   their relationships? Survival and continued contact are disclosed; the
   intervening damage is not repaired by that disclosure. Judge the actual loss
   of suspense rather than treating retrospective narration as cost-free.

**Next pass, not performed here:** assess compression across the trilogy. For
each candidate, identify what a reader must experience, what can be told by the
older narrator, what later books depend on, and what specific lived texture would
be lost. A later payoff can justify a chapter; ordinary life need not have a payoff
to deserve survival. Several episodes that make the same argument may still
change different relationships. Conversely, a necessary fact does not always
require its present chapter length.

Compactness is an author aim, not a licence to optimize away the remainder.
Neer is an unresolved author choice, not a queued cut. Earlier numerical cut maps
and any target length remain provisional. No trilogy-wide cut verdict is claimed
by this framing pass.

## Rebuilding

Initial verification: all 443 pre-existing manuscript, final-edition and book
files covered by the session's protection manifest remain unchanged. V7 matches
the pre-restructure commit exactly. The EPUB passes EPUBCheck with no errors or
warnings, and its complete reading-order text matches the rendered Markdown.

Run `python3 manuscript/book-i-memoir-trial-2026-10-28/build.py` from the repository
root. Edit the five numbered introduction files, then rebuild; the assembled
Markdown, standalone introductions and manifest are generated outputs. The
builder refuses a changed baseline and checks exact reversibility and structure.
It does not write to the source manuscript, accepted editions or other books.
Add `--epub` to rebuild the reading EPUB with Pandoc and validate it with
EPUBCheck and a full text comparison against rendered Markdown. E-reader visual
inspection is not part of this pass; this is a reading copy, not final typography.

No integration into the accepted edition and no commit.
