# Agency: Recall-aware voice pass trial

6 December 2026. Separate Markdown comparison trial built from the current official `final/book-ii-agency/` edition (post–clarity-v2 integration); awaiting author judgment. Official sources and all EPUBs remain unchanged.

## Reading files

- Complete book (voice trial): [AGENCY-VOICE-TRIAL.md](AGENCY-VOICE-TRIAL.md)
- Frozen current official baseline: [baseline/AGENCY-BASELINE.md](baseline/AGENCY-BASELINE.md)
- Exact before/after passages with notes: [CHANGES.md](CHANGES.md)
- Only the 11 revised chapters: [REVISED-CHAPTERS.md](REVISED-CHAPTERS.md)
- Unified diff against current official baseline: [revision.diff](revision.diff)

## Governing idea

Per [STYLE-GUIDE.md](../../STYLE-GUIDE.md) (*Era dialogue gradient*), condensed, telegraphic speech in 2049 is a feature of Recall’s shared semantic substrate—**provided the novel makes the contrast audible when Recall is absent, restricted, or crossing languages.**

This experiment therefore **protects** condensed connected dialogue and concentrates 22 local edits across 11 chapters (+375 net words) on four levers:

1. **Early subtle Recall-substrate cues (no exposition):** two brief, unforced beats in *Aftercare* (`002`) and *Correct* (`005`) showing how the household layer carries unspoken referents (and what shifts when Pieter calls without it open).
2. **Audible offline / cross-language contrast:** loosening staccato ping-pong in explicitly offline or cross-language rooms—*The Protected Man* (`012`), *Maud’s Table* (`014`), *The Woman in Lille* (`019`), and *Bad With Context* (`024`)—so characters occasionally have to spell out premises, check referents aloud, or wave off a hesitant translation gloss.
3. **Differentiating overlapping voice pairs:**
   - **Tijn/Lio vs. Tariq** (`010`): shifting Tijn and Lio’s banter away from Tariq’s mock-legalistic puns (*grief jurisprudence*, *procedurally weak*) toward concrete teen absurdity, keeping mock-bureaucratic wit distinctive to Tariq and his household.
   - **Maud vs. Noor** (`014`): shifting Maud from epigrammatic ping-pong (*Terrible manners. Correct instinct.*, *philosophy with crackers*, *Be available and underqualified*) toward brisk, warm, practical Dutch directness.
   - **Dries vs. Ruben** (`012` vs. `024`): giving Dries a slower, winded, slightly older cadence while making Ruben rougher, blunter, and less polished.
4. **Eliminating uniform house tics:** replacing all seven occurrences of the *“That isn’t an answer / That isn’t what I asked / That was not the question”* template across `002`, `009`, `014`, `022`, `024`, and `026`, and reducing standalone `“I know.”` beats from 24 to 21.

## Scope & trade-offs

29 narrative chapters—including *The Wrong Engine*, *Ask Badly*, *Name One*, *The Floor Opens*, *What We Saw*, all of *Afterward*, and the *Coda*—remain byte-identical to `final/book-ii-agency/`. Zero factual, evidential, or clarity-v2 edits are altered.

**Trade-off to test on comparison reading:** loosening the offline rooms (*The Protected Man*, *Maud’s Table*, *Bad With Context*) trades a few memorable aphorisms (*“philosophy with crackers,”* *“I warned the sentence,”* *“Beside. / Not under. / Good.”*) for stronger character differentiation and an audible contrast between mediated and unmediated speech.

## Verification

Run `python3 manuscript/book-ii-voice-trial-2026-12-06/assemble.py` from the repository root. It verifies frozen baseline hashes against `final/book-ii-agency/`, exact replay of all 22 edits across 11 chapters, 29 byte-identical narrative chapters, heading/chapter counts, and byte-for-byte inverse recovery of `final/book-ii-agency/EMERGENCE-BOOK-II.md`. No EPUB generated.
