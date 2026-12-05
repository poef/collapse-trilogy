# Storm trial with one interstitial

9 October 2026. **Author-authorized omission experiment, not integrated.**

This version removes the passenger-association notice and Belgian family messages
from the [three-interstitial storm trial](../book-i-storm-trial-2026-10-09/README.md).
The storm-time communications after “At the school” remain. Every surviving
chapter and fragment is unchanged. No omitted material is relocated.

Read the [full comparison EPUB](COLLAPSE-STORM-ONE-INTERSTITIAL.epub),
[full Markdown](BOOK-I-STORM-ONE-INTERSTITIAL.md), or
[Movements IV–V](READING-COPY.md). The [comparison assessment](COMPARISON.md)
explains the gains and losses. The accepted edition's
[Movements IV–V](BASELINE-MOVEMENTS-IV-V.md) are included for reference.

The novel has 45 chapters, five movements and one interstitial: **91,675 words
including narrative headings**, 283 fewer than the previous trial and 4,773 more
than the accepted edition. The separate trial label adds eleven words.

The three-interstitial edition, standalone fragments and accepted sources remain
unchanged. Editing authority remains `../book-i-collapse/`. This test narrows the
earlier documentary hypothesis; it does not accept the storm revision as official.

## Verification and rebuilding

Exact comparison confirms that only the two fragments and the trial label differ
in the full Markdown. All 371 protected files, including the complete earlier
storm trial, retain their recorded hashes. Source-to-EPUB text and structure and
internal links pass verification. EPUBCheck reports zero errors and warnings.
No visual e-reader inspection was performed.

The [manifest](comparison-manifest.json) records sources, counts and hashes.
The builder reads unchanged prose from the accepted edition and the earlier trial:

```sh
python3 final/book-i-storm-one-interstitial-2026-10-09/build-comparison.py
```

No integration or commit.
