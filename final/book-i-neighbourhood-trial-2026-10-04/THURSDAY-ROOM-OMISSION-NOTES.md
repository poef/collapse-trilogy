# The Thursday room omission test

4 October 2026. **Author-authorized experiment; acceptance pending.**

Read [the complete omission EPUB](COLLAPSE-WITHOUT-THURSDAY-ROOM.epub) or its
[matching Markdown](BOOK-I-WITHOUT-THURSDAY-ROOM.md). The earlier
[44-chapter combined edition](COLLAPSE-COMBINED-TRIAL.epub) is preserved.

## What changes

Only “The Thursday room” is omitted. Nothing replaces it, and none of its material
has been transplanted. The other 43 chapters retain their prose and structure;
the last four are renumbered. Sidetone and all other neighbourhood-trial changes
remain. This is a complete Book I reading edition, not an approved manuscript.
It has five movements and 86,902 words including headings.

Movement V now runs: “Room for the bowl,” “The long way back,” “Ten minutes,”
“At home,” “The record.” March 2048 leads to September, then October. The trial
removes one of the three quieter chapters preceding the disaster without adding
a warning scene to tell readers how to interpret the quiet.

## What the omission may cost

The chapter does more than delay the disaster. Renske wants her table and an
audience for her prints; other people have uses for the room that do not revolve
around her. The refugee accommodation has ordinary life beyond the winter
emergency. The belated electricity connection helps without restoring the old
social arrangements. Prayer space remains a practical negotiation rather than
a resolved statement about integration.

All of that disappears from this edition. In particular, the accommodation loses
its later ordinary-life visit. This risks making its inhabitants chiefly people
the established cast help during a crisis. The test is whether the stronger
movement towards the ending outweighs that loss, not whether every passage
advances the plot. No compensating revision has been authorized or made.

On rereading, compare the stretch from “Room for the bowl” to “Ten minutes.”
Does it move more freely, or does the neighbourhood story feel abandoned? Does
Renske retain enough life beyond Pieter's final journey? These remain literary
questions; successful packaging does not answer them.

## Earlier Recall responsibility

**Assistant proposal, not an approved rewrite:** the best place to investigate is
[“A product people could choose”](../book-i-collapse/018-a-product-people-could-choose.md),
especially the transition from an individually fitted device to services that
others can provide. Pieter is active, wants the project to survive, and arranges
the conversations that carry a board vote. A consequential choice belongs to
him here without giving the elderly Pieter operational control in 2047–48.

The existing choice to publish protocols and permit competing providers is not
itself a convincing moral failure. Do not turn interoperability into the original
sin just because the ending needs a connection. Nor should we invent a warned-of
failure that Pieter knowingly waves through: that would change a tragedy of
careful systems into a familiar story of ignored warnings.

The particular missing pressure is his confidence that explicit, previously
agreed rules can let services act without asking the same questions again.
“The record” attributes that ambition to him retrospectively. An earlier ordinary
use could show both its real benefit and something a particular person cannot
quite settle in advance. Pieter needs to make an actual choice under pressure,
not deliver the book's theory of delegated judgment. The concrete situation is
still an invention debt, not a solved scene. It must not rehearse the station's
door, emergency thresholds or rescue handover.

This chapter already carries a board decision, funding hearing, workplace
pressure and commercial uncertainty. Adding another complete debate would make
it worse. If a convincing scene emerges, it should replace some existing
summary or discussion rather than simply enlarge the chapter. Publishing the
comparison component's full technical genealogy is not required here.

[“The option”](../book-i-collapse/031-the-option.md) already supplies a sharper
personal fault: Pieter promises not to intervene, reserves an appointment, then
defends this as keeping a choice available. Renske's refusal does not prevent
him from deciding what she ought still to be able to choose. Preserve that
unresolved injury. It means the task is not to add generic culpability, but to
decide whether his earlier professional ambition needs the same dramatic
specificity. Sidetone is not a substitute for that choice, either.

The August 24 decision against a pre-Amsterdam standards chapter stands. No
late emergency endorsement, concealed off-page intervention or additional
historical chapter has been written. Books II and III remain untouched.

## Verification and rebuilding

The omission manifest records the sources and hashes. All 123 protected source
files remain unchanged, as do the earlier combined EPUB, Markdown and manifest.
Independent comparison confirms that all 43 surviving chapter bodies match the
earlier EPUB after allowing only for heading renumbering. Source text/structure,
XML and internal-link checks pass; the source stylesheet is preserved.
EPUBCheck reports zero errors and warnings.

Rebuild from this directory with:

```sh
python3 build-combined.py --omit-thursday-room
```

Visual e-reader verification remains unavailable; no cover or final typography
work is included. Edit standalone sources, not generated full-book Markdown.
