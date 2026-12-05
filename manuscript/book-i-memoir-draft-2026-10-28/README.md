# Collapse — memoir draft

28 October 2026. **Author-authorized draft for reading and literary judgment.**
This is the implementation of the completed chapter review, not an accepted
replacement for the October edition.

Read the [EPUB](COLLAPSE-BOOK-I-MEMOIR-DRAFT.epub) or the
[complete Markdown manuscript](COLLAPSE-BOOK-I-MEMOIR-DRAFT.md).
The [implementation notes and source map](IMPLEMENTATION.md) record the choices,
lengths, source versions and remaining cross-book continuity work.

## Shape and length

The book begins with the unchanged two-line confession, the approved first memoir
introduction and Berlin in 1989. The life then proceeds chronologically through
Amsterdam in 2048. Five movement introductions speak from Pieter's unfinished
world in 2058. The four later introductions retain the existing trial wording;
they remain draft prose rather than separately author-approved passages.

There are **43 chapters in five movements**, with **54,237 narrative words**
including frames and confession. V7 has 66,117 on the same measure: a net reduction
of **11,880 words, about 18%**, despite the added framing. Counts exclude chapter
headings, front matter, Afterword and formatting; they retain dialogue labels,
chat contents and frame datelines. This differs from the old 66,712 whole-file
count, which includes headings and markup.

HIP's three chapters now form one. The financial-wizard pair forms one. The
laboratory encounter remains at the end of Movement III; the investment terms
and first working day share the opening chapter of Movement IV. The two first
feedback experiments share a chapter. A brief notification chapter follows
“Ten minutes.” These are draft layout choices made in assembling the approved
prose units, not claims that the earlier review had already fixed the layout.
Filenames retain V7 source numbers for comparison; the reading copy has clean
unnumbered chapter titles.

## What changed

StudentNet, the office move and much of Vitrine use memoir compression. Other
sequences have selective scenic cuts. Later source versions supply HIP, Neer,
the financial-wizard sequence, parts of Framewerk, the laboratory investment,
first feedback experiments, the co-parenting version of “The shared account,”
“Ten minutes” and “The record,” with the restorations specified in the review.

The opening's offered Recall walk, Neer's deception and aftermath, Renske's
refusal, the unrecorded red-mug selection, Samira's ordinary friendships and
Jasper's parentage of Mila remain. The opacity hearing is removed. Amsterdam
uses the maintenance history and named human authority. The notification is
brief and there is no developed homecoming. The ending uses the emergency
option and authorization already available nine months before the crisis.

## Sources and editing

The chapter files in [chapters](chapters/) and introductions in [frames](frames/)
are this draft's editable sources. [structure.json](structure.json) specifies
reading order and provenance; [manifest.json](manifest.json) records counts and
hashes. The assembled Markdown and EPUB are generated reading copies.

The [intact framing trial](../book-i-memoir-trial-2026-10-28/README.md),
[V7](../COLLAPSE-BOOK-I-MANUSCRIPT-V7.md),
[accepted October Book I](../../final/book-i-collapse/README.md), other experiments,
and Books II/III are preserved. No commit has been made.

Rebuild from the repository root:

```sh
python3 manuscript/book-i-memoir-draft-2026-10-28/build.py --epub
```

The build checks all 475 protected comparison files, complete chapter coverage
through the source map, the opening and ending, and protected story details.
EPUBCheck reports no errors or warnings; the EPUB's full reading-order text
matches the Markdown rendering. E-reader visual typography has not been assessed.
