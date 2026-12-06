# Agency: selective Recall-aware voice pass trial (v2)

6 December 2026. Selective Markdown comparison trial built from the current official `final/book-ii-agency/` edition (post–clarity-v2 integration), incorporating the cold-reader review and author choices on [Trial v1](../book-ii-voice-trial-2026-12-06/README.md). Official sources, Trial v1, and all EPUBs remain unchanged.

## Reading files

- Complete book (voice trial v2): [AGENCY-VOICE-TRIAL-V2.md](AGENCY-VOICE-TRIAL-V2.md)
- Frozen current official baseline: [baseline/AGENCY-BASELINE.md](baseline/AGENCY-BASELINE.md)
- Exact before/after passages with notes: [CHANGES.md](CHANGES.md)
- Only the 10 revised chapters: [REVISED-CHAPTERS.md](REVISED-CHAPTERS.md)
- Unified diff against current official baseline: [revision.diff](revision.diff)

## What v2 keeps vs. restores (16 edits across 10 chapters, +323 net words)

**Kept and refined:**
- *Aftercare* (`002`): shared household layer beat fixed to *“what Samira was staring at”* (before the first panel opens), preserving *lightly*, plus Noor’s directness.
- *The Correction* (`009`): Moth’s specific question by name (*“I asked who let it count as a review, Marc.”*).
- *What She Meant* (`010`): Tijn and Lio’s grounded teen humour (smudged ink crown and pear).
- *The Protected Man* (`012`): Dries’s fuller offline speech with **“Say the uglier thing”** restored; duplicate paper-folding removed and an observable visual cue added (*Moth’s eyes flicked once to the sheet*).
- *Maud’s Table* (`014`): the offline shared-surface sentence (*“Without a shared surface between them…”*) and Samira’s direct reply to Pieter.
- *The House Rests* (`017`): *“You might.”*
- *The Woman in Lille* (`019`): dramatized French–Dutch Recall gloss and Hélène waving it away.
- *What Her Father Knew* (`022`): Elias’s paternal deflection, and Anouk’s earned *“Independent of you, Elias. I’m not questioning whether they could do the work.”*
- *Bad With Context* (`024`): Ruben’s rougher loyalty (using *“a long time”*), **“I warned the sentence”** merged into his bitterness, and his impatient source refusal.
- *No Blessing* (`026`): Samira pressing Pieter over the courtyard heat pumps.

**Restored verbatim from `final/book-ii-agency/`:**
- *Correct* (`005`) untouched (Pieter’s ambiguous pause preserved).
- *The Protected Man* (`012`): the *“Beside.” / “Not under.” / “Good.”* ritual.
- *Maud’s Table* (`014`): Maud’s greeting (*“Terrible manners. Correct instinct.”*), *“It is a philosophy with crackers”* (preserving the later callback in *The House Rests*), *“Be available and underqualified,”* and Pieter’s pear arrival.

30 narrative chapters, front matter, recap, movement dividers, CC BY 4.0 licence, and Afterword remain byte-identical to `final/book-ii-agency/`.

## Verification

Run `python3 manuscript/book-ii-voice-trial-v2-2026-12-06/assemble.py` from the repository root. All 16 edits replay cleanly across 10 chapters, all 7 recurring *“That isn’t an answer / not what I asked”* tics are removed, all continuity/restoration assertions pass, and inverse replacement recovers `final/book-ii-agency/EMERGENCE-BOOK-II.md` byte for byte. No EPUB generated.

*(Note: following author acceptance on 6 December 2026, these 10 revised chapters were promoted into `final/book-ii-agency/` and rebuilt into the official `final/EMERGENCE-BOOK-II.epub`; this trial folder remains preserved as provenance.)*
