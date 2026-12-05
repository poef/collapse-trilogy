# Book I storm drafting trial

9 October 2026. **Author-authorized draft for comparison, not an accepted replacement.**
The accepted editing sources remain `../book-i-collapse/`. The official EPUB,
earlier comparisons, versioned manuscripts and Books II/III are unchanged.

Start with [the revised Movements IV and V](READING-COPY.md), which include the
unchanged neighbouring chapters and station ending. Compare with the
[accepted Movements IV and V](BASELINE-MOVEMENTS-IV-V.md).

For continuous reading: [full comparison EPUB](COLLAPSE-STORM-TRIAL.epub) or
[full comparison Markdown](BOOK-I-STORM-TRIAL.md).

Read the [editorial assessment](REVIEW.md) for pacing, independence, continuity,
February's disposition, the protection of Centraal and the remaining weaknesses.
The [Nadia note](NADIA.md) records the circumstances established before drafting.

## Scope

Two existing chapters receive new prose in this comparison only: “The winter
hours” and “At the school.” Two narrative units and three documentary interstitials
are inserted. “The part I wrote” is unchanged. “Room for the bowl,” “The long way
back,” “Ten minutes,” “At home” and “The record” retain their exact narrative text.
The comparison renumbers chapters; it does not revise those protected passages.

The full February experiment was drafted and assessed, then compressed. Its
1,036 words mostly repeated the recovery conflict and a polished recognition. The
main reading copy uses 443 words instead. Both versions remain available; neither
is accepted prose. This changes the expected length of February, within the
author's explicit instruction to test, compress or relocate it if necessary.

The author accepted the storm proposal as a drafting hypothesis, including a
successful emergency response and lasting displacement. This experiment reopens
part of the neighbourhood-aftermath compression accepted on October 5; it does
not restore “The Thursday room,” overrule the August 24 standards-chapter removal,
or promote new housing or storm details into canon.

## Trial sources and placement

| Source | Placement | Words before assembly numbering |
|---|---|---:|
| [The winter hours](01-the-winter-hours.md) | Replaces current chapter 34 | 1,784 |
| [At the school](02-at-the-school.md) | Replaces current chapter 35 | 3,411 |
| [Storm communications](03-storm-communications.md) | Immediately after the completed school sequence | 185 |
| [The rooms below](04-the-rooms-below.md) | June 2047, after “The days they chose” | 2,124 |
| [Service notice](05-service-notice.md) | After the unchanged “The part I wrote” | 153 |
| [The rooms available](06-the-rooms-available.md) | Short opening chapter of Movement V, February 2048 | 443 |
| [Family messages](07-family-messages.md) | After the short February chapter, before “Room for the bowl” | 130 |

[The full February test](06-the-rooms-available-full-test.md) is retained outside
the main reading order. It is not additional material in the comparison EPUB.

## Size and validation

45 narrative chapters, five movements, three interstitials. Narrative text plus
headings: **91,958 words**, an increase of **5,056** over the accepted 86,902.
The comparison's separate nine-word trial label brings its full Markdown count
to 91,967. The interstitials total 468 words. Movement IV grows about 31.3%; the
whole-book increase of 5.8% understates how concentrated the expansion is.

All 353 protected source files match the hashes captured before drafting.
Source-to-EPUB text and structure comparisons and internal-link checks pass.
EPUBCheck: **zero errors and warnings**, using
`java -jar /usr/share/java/epubcheck.jar COLLAPSE-STORM-TRIAL.epub`.
No new typography is introduced; an e-reader visual inspection was not performed.

The [comparison manifest](comparison-manifest.json) records exact sources,
reading order, hashes and counts. The [before hashes](protected-baseline.json)
cover the accepted chapter folders, versioned manuscripts and official EPUBs.

Rebuild only this comparison:

```sh
python3 final/book-i-storm-trial-2026-10-09/build-comparison.py
```

The builder uses the repository's existing conversion helpers and accepted
stylesheet. Edit standalone trial sources, then rebuild. No official source is
overwritten. No commit is authorized or made.
