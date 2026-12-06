# Book I polish pass integration — 6 December 2026

**AUTHOR-ACCEPTED / OFFICIAL BOOK I EDITION UPDATED.** Following a full read-through critique of Book I (*Collapse*), the author approves four targeted repairs and declines any broad dialogue-loosening pass or removal of the two minor repeated phrases (*“colour of old paper”* and *“Those are not opposites.”*).

## Scope of changes

1. **Noor’s flat continuity repair (`chapters/41-the-cheese-is-not-neutral-amsterdam-2037.md`):**
   - Establishes on line 1 that the game takes place at Noor’s flat (*“The game began at Noor’s flat because rain cancelled the picnic and she refused to spend the afternoon choosing a film.”*).
   - Adjusts Samira’s offer (*“We can buy you another one”*) and changes *“The household channel”* to *“The group channel”*, resolving the 2037 / 2039 / 2048 clash with Samira’s five-year Utrecht partnership with Jasper (`The shared account — Utrecht, 2039`) and Noor’s March 2048 move-in (`Room for the bowl — Amsterdam, March 2048`).
2. **Leila clinical-familiarity refinement (`chapters/39-the-red-mug-amsterdam-3-april-2034.md`):**
   - Changes *“You are dressed”* to *“You are ready”*.
   - Replaces the duplicated *“Leila washed a clean plate and then washed it again”* (echoing Renske’s *“washed a clean spoon”* in `Renske’s Tuesday`) with *“Leila checked the battery level on the case and then checked it again.”*
   - Clarifies *“Leila reached for her bag”* to *“Leila started towards the hooks by the door.”*
3. **Centered scene breaks across Markdown and EPUB:**
   - Converts all 11 raw `\* \* \*` breaks across 5 chapters (`09`, `17`, `20`, `27`, `43`) to `<p class="scene-break">&#42; &#42; &#42;</p>`, matching the 12 existing scene breaks (23 total).
   - Adds `.scene-break { text-align: center; margin: 1.2em 0; }` to `final/book-i-collapse-memoir/reading.css`. (Because `final/build-sequels.py` shares this stylesheet, Books II and III will inherit centered scene breaks on any future rebuild; their current EPUBs were left untouched here.)
4. **British English spelling harmonization (28 source chapter files):**
   - Standardizes 20 `-ize`/`-iz-` forms to `-ise`/`-is-` (`unauthorised`, `authorised`, `authorisation`, `recognise/d`, `organisation`, `organiser`, `centralised`, `decentralised`, `reorganising`, `synchronised`, `summarised`, `stabilised`), 2 `percent` → `per cent`, 29 `toward` → `towards`, 10 `afterward/Afterward` → `afterwards/Afterwards`, and 3 adverbial `upward` → `upwards`. Computer `programs` (`06`) and `Enkhuizen` (`42`) are preserved.

## Explicitly left unchanged

- Pre-Recall vs. Recall-era dialogue cadence across Movements I–V (preserved as authentic shared-context/nerd banter and 2058 retrospective memory).
- Repeated phrases *“the colour of old paper”* (`22`, `30`) and *“Those are not opposites.”* (`39`, `40`).
- Chapter count (44), movement structure (5), cover art, CC BY 4.0 licence, Afterword, and Books II and III EPUBs/Markdown.

## Verification & provenance

- **Archive of preceding 5 December Book I edition:** `final/archive/before-book-i-polish-2026-12-06/`
- **Word count:** 54,930 narrative words (including frames and confession; +12 net words from 54,918).
- **Protected comparison files unchanged:** 535/535 verified by `final/book-i-collapse-memoir/build.py`.
- **EPUBCheck (`final/EMERGENCE-BOOK-I.epub`):** 0 fatals, 0 errors, 0 warnings, 0 infos.
- **EPUB/Markdown integrity:** Complete spine text matches Markdown rendering; all 23 scene breaks use `<p class="scene-break">` with centered CSS; 0 unstyled `<p>* * *</p>` breaks; embedded yellow cover and CC BY 4.0 rights metadata verified; `final/EMERGENCE-BOOK-I.md` matches `final/book-i-collapse-memoir/EMERGENCE-BOOK-I.md` byte for byte.
