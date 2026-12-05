# Book I — Collapse

Author-accepted canonical memoir edition; Markdown and EPUB updated 5 December 2026.

The author requests that the memoir edition with the two additions in
`manuscript/COLLAPSE-BOOK-I--.md` become canonical and replace the final Book I
EPUB. This supersedes the October 5 edition and the October 28 memoir draft's
“not yet accepted” status. Earlier records remain provenance.

The current edition has 44 narrative chapters in five movements and 54,906
narrative words including frames and confession. The 5 December repairs remove
Leila’s maternal relationship, recover the household setup, clarify the notebook
and restore bounded signal-analysis consent. See [repair notes](OCTOBER-REPAIRS-2026-12-05.md).
The official EPUB now includes all four repairs and matches the assembled
Markdown. It passes EPUBCheck and complete text/structure verification.
Following the HIP restoration,
the author approved the 14-word memory of the Neer horn in “Financial wizard.”
Read the [assembled Markdown](EMERGENCE-BOOK-I.md). The [official EPUB](../EMERGENCE-BOOK-I.epub) includes the corrected
yellow puffin-mug cover: **Emergence Book I / Collapse / Auke van Slooten**.

Edit the files in `chapters/` and `frames/`, plus `opening.md` and `afterword.md`.
`structure.json` specifies order and retained source provenance. The assembled
Markdown and EPUB are generated copies; `manifest.json` records counts and hashes.
The chapter and frame files here supersede both the older `final/book-i-collapse/`
and the October 28 memoir-draft sources as the editable authority for Book I.

Rebuild and publish the validated EPUB from the repository root:

```sh
python3 final/book-i-collapse-memoir/build.py --epub
```

The build checks protected comparison files, chapter coverage, key retained details,
EPUBCheck, complete EPUB reading-order text and the embedded cover bytes before
copying the EPUB to `final/EMERGENCE-BOOK-I.epub`.

## Scope and provenance

At initial acceptance, only the first movement introduction and “Including zero”
differed from the October 28 memoir draft. The introduction adds Pieter's lifetime effort to do right, his
question about a good or just life, and uncertainty about how much his intentions
should count. “Including zero” adds his question about whether knowing Janus's
origins gives him authority over its future. Those additions retain the exact wording of
the author's comparison manuscript.

The additions make his moral self-questioning more explicit; this also reduces
some of the earlier opening's restraint. Accepting the memoir edition adopts its
chronological life and compressed technical/business material in place of the
October edition's historical braid and longer neighbourhood material. This is a
new author decision, not a retroactive claim that the earlier draft was accepted.

The October edition's EPUB, sources and final index are preserved in
[the pre-memoir archive](../archive/book-i-before-memoir-2026-11-04/README.md).
The original `final/book-i-collapse/` sources, October 28 memoir draft and trial,
V7 and other comparison manuscripts remain unchanged. Following acceptance, the
author requested restoration of the HIP peg exchange. It is now present in the
Monday teardown, with 164 narrative words recovered from V7. The Renske material
and phone-call ending are unchanged. See [restoration notes](HIP-PEG-RESTORATION-2026-11-04.md).
The pre-restoration canonical sources and EPUB are preserved in
`../archive/book-i-before-hip-peg-2026-11-04/`.
The [December archive](../archive/before-december-revisions-2026-12-04/)
contains the preceding edition with the HIP restoration.

The cover corrects the old series/book titles on the selected yellow cover using
imagegen. The December cover adds “Book” to the series line. See [November cover provenance](../../cover-art/EMERGENCE-BOOK-I-COLLAPSE-COVER-2026-11-04.md).

## Reading order


Movement I: [introduction](frames/01-movement-i.md).

- [There was no back — 9 November 1989](chapters/01-there-was-no-back-9-november-1989.md)
- [Almost there is not there](chapters/02-almost-there-is-not-there.md)
- [One important ingredient](chapters/03-one-important-ingredient.md)
- [The crypt is still broken — 1991](chapters/04-the-crypt-is-still-broken-1991.md)
- [The information stopped — Canterbury, 1992](chapters/05-the-information-stopped-canterbury-1992.md)
- [Not an access problem](chapters/06-not-an-access-problem.md)
- [Two rectangles and a line](chapters/07-two-rectangles-and-a-line.md)
- [Including zero](chapters/08-including-zero.md)
- [Call when nothing happens — HIP, August 1997](chapters/09-the-first-thing-we-built-was-a-queue.md)

Movement II: [introduction](frames/02-movement-ii.md).

- [At first there was no we](chapters/12-at-first-there-was-no-we.md)
- [The apple is divisible](chapters/13-the-apple-is-divisible.md)
- [Heating works when the building believes in winter](chapters/14-heating-works-when-the-building-believes-in-winter.md)
- [The Saturday blast — 13 May 2000](chapters/15-the-saturday-blast-13-may-2000.md)
- [Cash damage](chapters/16-cash-damage.md)
- [The first service provided by finance is regret](chapters/17-the-first-service-provided-by-finance-is-regret.md)
- [Any channel. Now. — 11 September 2001](chapters/18-any-channel-now-11-september-2001.md)

Movement III: [introduction](frames/03-movement-iii.md).

- [The Neer Camp — Third Day](chapters/19-the-neer-camp-third-day.md)
- [Financial wizard — 2002–2003](chapters/20-financial-wizard-2002.md)
- [The shape changed — 2004–2011](chapters/22-the-shape-changed-2004-2011.md)
- [This is not meaningful — 2012](chapters/23-this-is-not-meaningful-2012.md)
- [Mostly money at the moment — 2015](chapters/24-mostly-money-at-the-moment-2015.md)
- [Half a second later — Burgos, 2017](chapters/25-half-a-second-later-burgos-2017.md)
- [Signals nobody can use — 2025](chapters/26-signals-nobody-can-use-2025.md)

Movement IV: [introduction](frames/04-movement-iv.md).

- [Terms — 2025](chapters/27-terms-2025.md)
- [The room above the exchange — 2025](chapters/29-the-room-above-the-exchange-2025.md)
- [The wrong product — 2026](chapters/30-the-wrong-product-2026.md)
- [Winter calibrations — 2026–2031](chapters/32-winter-calibrations-2026-2031.md)
- [Renske’s Tuesday — 2031](chapters/33-renske-s-tuesday-2031.md)
- [Arriving in time — 2031](chapters/34-arriving-in-time-2031.md)
- [Other people’s Pieter — 2032](chapters/35-other-people-s-pieter-2032.md)
- [Proof — 2033](chapters/36-proof-2033.md)
- [The option — 2033](chapters/37-the-option-2033.md)

Movement V: [introduction](frames/05-movement-v.md).

- [No confirmation, no memory — 2033](chapters/38-no-confirmation-no-memory-2033.md)
- [The red mug — Amsterdam, 3 April 2034](chapters/39-the-red-mug-amsterdam-3-april-2034.md)
- [What survives translation — Amsterdam, 2036](chapters/40-what-survives-translation-amsterdam-2036.md)
- [The cheese is not neutral — Amsterdam, 2037](chapters/41-the-cheese-is-not-neutral-amsterdam-2037.md)
- [Enkhuizen — 2038](chapters/42-enkhuizen-2038.md)
- [The shared account — Utrecht, 2039](chapters/43-the-shared-account-utrecht-2039.md)
- [The city remembers — Nijmegen, February 2043](chapters/44-the-city-remembers-nijmegen-february-2043.md)
- [The right to opacity — Rotterdam, 2047](chapters/45-the-right-to-opacity-rotterdam-2047.md)
- [Room for the bowl — Amsterdam, March 2048](chapters/45b-room-for-the-bowl-amsterdam-march-2048.md)
- [Ten minutes — Amsterdam Centraal, October 2048](chapters/46-amsterdam-centraal-october-2048.md)
- [The news — Amsterdam, October 2048](chapters/46b-the-news.md)
- [The record — Amsterdam, October 2048](chapters/47-the-record-amsterdam-october-2048.md)
