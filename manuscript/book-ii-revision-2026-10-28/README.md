# Agency — separate revision

28 October 2026. **Author-authorized draft for reading and literary judgment.**
This revision aligns Book II with the memoir Book I and makes “The Interview”
and “The Open Position” less exhaustive. It preserves the current accepted
Book II as a comparison rather than replacing it.

Read the [EPUB](EMERGENCE-BOOK-II-REVISION-2026-10-28.epub) or
[complete Markdown](EMERGENCE-BOOK-II-REVISION-2026-10-28.md).

There are still **40 narrative chapters**, plus the recap, title and movement
material. Narrative chapters contain **60,921 words**, down from 62,370 on the
same measure. The recap has another 200 words. Counts exclude headings and
horizontal rules and include datelines.

## Changes

The emergency package and its authorization now predate Amsterdam by nine months
throughout the investigation. The crisis permits use of an existing option.
The revision removes the 13:58 package arrival without inventing an activation
time. The earlier message handling and later isolation decision remain separate.

“The Interview” retains Elias's warning, responsibility, defensiveness and desire
to influence the discussion. It removes some of the exhaustive rebuttals and his
most complete diagnosis of his own conduct. Vermeer leaves questions unanswered.

“The Open Position” retains the cooperative's complaint, Anouk's attraction to the
work, her departure from her old office, the agency's establishment and the research
conflict with Moth. The policy survey is shorter. The disclosure discussion stops
without an agreed remedy; later requests do not all produce a worked-out response.

“The Unfinished Run” and “Allowed To End” are unchanged. These were not the two
chapters the author intended to revise.

See [revision notes](CHANGES.md) for the exact continuity map, literary trade-offs
and remaining limits, or [the complete prose diff](revision.diff) for comparison.

## Editing and provenance

The files in [chapters](chapters/) are the editable sources for this draft.
[structure.json](structure.json) retains the original order and source EPUB paths.
[manifest.json](manifest.json) identifies every changed document and records
baseline/current hashes and word counts. The whole-book Markdown and EPUB are
generated reading copies.

Baseline: [the October Book II edition](../../final/book-ii-agency/README.md).
Continuity partner: [the new memoir Book I](../book-i-memoir-draft-2026-10-28/README.md).
Book III and all previous manuscript editions remain unchanged. The new prose
has not been accepted, and no commit has been made.

Rebuild from the repository root:

```sh
python3 manuscript/book-ii-revision-2026-10-28/build.py --epub
```

The build checks all 533 protected source files, preserves chapter order and
headings, compares every EPUB document's text and structure with its Markdown,
and runs EPUBCheck. The original EPUB styling and navigation are preserved;
metadata identifies this as a distinct revision. EPUBCheck reports no errors or
warnings. Device-specific visual typography has not been assessed.
