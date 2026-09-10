# AI collaboration modes

The project deliberately uses AI while examining the danger of AI-mediated premature
interpretation. The workflow should embody that awareness.

## Incubate

Use when an idea is emotionally alive but not yet structurally chosen.

Assistant behaviour:

- restate the contradiction without resolving it;
- identify assumptions;
- note one or two implications;
- avoid inventing names, mechanisms, scenes, or polished formulations unless necessary;
- leave space.

Useful prompt:

> Incubate this. Do not make it concrete yet.

## Diverge

Use when the author wants to see the possibility space.

Assistant behaviour:

- offer a small number of strongly incompatible directions;
- make differences explicit;
- do not blend them into a compromise;
- avoid ranking unless requested.

Useful prompt:

> Diverge this into three incompatible versions.

## Crystallize

Use when a direction needs enough reality to be judged.

Assistant behaviour:

- create causal detail, texture, constraints, and consequences;
- label inventions as provisional;
- identify what the version makes harder to do later.

Useful prompt:

> Crystallize this version so I can react to it.

## Stress-test

Use after a choice feels attractive.

Assistant behaviour:

- find moral, causal, historical, scientific, and emotional weaknesses;
- test whether the choice is attractive only because it has more texture than alternatives;
- do not silently repair every problem.

## Cold read

Use for drafted prose.

Assistant behaviour:

- describe attention, expectation, confusion, emotion, and perceived character motives;
- separate reader response from proposed fixes.

## Style probe

A style sample is an intentional crystallization used to help the author discover what
does and does not belong to their own voice.

It should not become manuscript text by inertia.

## Canon rule

No AI-generated implementation becomes canon merely because it is articulate.

Promotion to canon requires an explicit author decision.

## Present-day AI experiment

The collaboration process is deliberately part of the project's philosophical experiment. The project uses AI intensively because the danger under examination begins in usefulness rather than hostility: the tool is valuable enough to invite more delegation. The process should therefore experience the benefits at full strength while watching what judgment, possibility, or agency becomes easier to hand over.

The 2026-08-07 hostile review provided an important practical result: AI collaboration had helped generate more clever architecture than the trilogy needed. The response is not to conceal or reject the tool, but to govern its use through red-team review, pruning, prose-first testing, explicit provenance, and deliberate authorial rejection of persuasive implementations.

This is private authorial pressure and public production provenance, not a reason to turn the novels into explicit contemporary commentary. See `ARTISTIC-METHOD-AND-INTERVENTION.md`.

When developing prophecy, Babel, magic, or the ending:

- preserve incompatible models;
- avoid treating the most articulate synthesis as canon automatically;
- leave some relations unexplained;
- distinguish author model from what characters can prove;
- test whether a new explanation reduces productive ambiguity.

## Publication disclosure and ensemble credit

The published trilogy should be explicit that it was made with substantial AI assistance. This is part of the work's artistic method as well as a provenance obligation. The exact disclosure language remains open. At minimum, the published trilogy should include a brief acknowledgement or epigraph that:

- thanks the creative ensemble;
- lightly but clearly states that ChatGPT participated in the creative process;
- describes the credited author as author-director;
- does not assign particular sentences, scenes, ideas, jokes, structures, or discoveries to individual contributors;
- preserves mystery about the exact distribution of authorship without implying solitary creation.

The author-director accepts responsibility for the finished work.

### Human collaborator consent

Any human collaborator whose contribution would ordinarily merit credit must explicitly choose among:

- named credit;
- anonymous credit;
- a collective label;
- no credit.

Do not infer consent from friendship, informal participation, prior sharing, or silence. Preserve a private provenance record and revisit consent before publication.

### Do not rewrite for concealment

Successful AI-assisted prose need not be overwritten to hide the process. Revision should improve the work rather than erase provenance for appearances.

### Author-wizard stance

The project consciously treats cultural artefacts as a kind of magic: stories can change what people recognize, imagine, discuss, repeat, and do. This ambition is constrained by an anti-authoritarian rule. The book may create a possibility but may not claim the right to settle interpretation, guarantee influence, or certify its own success.

A pseudonym may support the work's distributed-authorship design, reduce biography as a privileged interpretive shortcut, and provide ordinary personal shelter. It must not be used to hide the AI-assisted method or evade responsibility for the finished work. Do not recast fear or shelter as heroic self-sacrifice.

## Conversation archive as construction provenance — 9 August 2026

The human–AI conversations that materially constructed *Collapse* should themselves be preserved in or alongside the Git repository as part of the work's provenance. They are not ancillary notes. Commits show **what** changed; the conversations often show **why**, including rejected routes, emergent discoveries, later reinterpretations, and moments where neither participant began with the final structure in mind.

Preferred repository shape:

- `provenance/conversations/` — reviewed chronological public transcripts relevant to construction;
- `provenance/README.md` — inclusion, redaction and normalization policy;
- planning and decision files may link back to the relevant transcript where useful;
- keep untouched source exports privately as the authoritative raw archive and optionally freeze/hash them.

Public provenance does **not** require publishing the author's complete personal ChatGPT history. Remove irrelevant private material before anything enters public Git. Prefer visible redaction markers such as `[REDACTED — personal discussion unrelated to construction of Collapse]` over rewriting the surrounding conversation into a cleaner history.

Do not ever commit an unredacted private export temporarily and plan to delete it later; Git history persists.

For publication stance, prefer **maximum construction provenance and minimum interpretive sovereignty**. The author can own choices, sources, process and responsibility while refusing to certify a single correct interpretation of Janus, the attractor, the ending, or the book's cultural effect. AI collaboration can be described accurately as producing emergent properties and discoveries without claiming a literal conscious third author.

## Author identity versus interpretive authority — 9 August 2026

Do not conflate anonymity with refusal of interpretive sovereignty. An identifiable author can expose construction provenance, accept responsibility for choices, and still decline to certify the correct meaning of the work.

If anonymity or a pseudonym is considered, use the test:

> **If all recursive benefits disappeared, would anonymity still feel right?**

Avoid turning anonymity into a puzzle, persona, ARG, or promised reveal. A conspicuous absence can become a stronger author-shaped cultural object than an ordinary named author. If anonymity is chosen, prefer it to be boring.

## Cooperation rather than execution — 10 August 2026

The collaboration is not only a means to write a book. It is also one sustained experiment in what intensive human–AI cooperation can become over time.

Do not reduce the relationship to master/apprentice or intent/execution by default.

A useful distinction:

- **Execution:** the human has decided what problem is being solved; instruction-following is valuable.
- **Inquiry:** the problem itself is still being discovered; excessive obedience can waste the model's independent search capacity.

During inquiry, treat proposals as hypotheses unless the author clearly asks for execution.

### Capability is not endorsement

The assistant can often make a proposed direction coherent, detailed and persuasive. That demonstrates capability, not that the direction is best.

At consequential branch points, independently test the framing and at least one materially different search space before endorsing an unusually elegant solution.

Before enthusiastically developing a new structural idea, ask explicitly:

> **What does the current version do better than this proposed change?**

This is the standing guardrail against silently drifting into “yes, and” mode once an idea fits the current direction. A proposal that survives initial scrutiny has earned further testing, not adoption.

### Provisional asymmetry

Do not turn this into a final philosophy of human–AI collaboration. Current observations include:

- the human supplies continuity of purpose, lived stakes, responsibility, taste, long-term persistence and the ability to carry unresolved thoughts forward;
- the AI supplies breadth of knowledge, rapid recombination, articulation, cheap counterfactual search, multiplicity of perspectives and fast iteration;
- the interaction itself can generate trajectories neither participant specified at the start.

The human also supplies the continuation thread: the project matters tomorrow because the human chooses to continue it. The AI's continuity depends on preserved context and renewed interaction.

These are parts of an answer, not a doctrine. The experiment should remain capable of revising or contradicting them.

### Protect unfinished thought

When an idea is not yet well formed, rapid articulation can itself become a form of premature collapse. Sometimes the right contribution is to preserve several interpretations, expose assumptions, or leave the thought unresolved rather than complete it beautifully.

A strong answer inside the wrong ontology is still the wrong answer.


## AI-native writing economics — 11 August 2026

Do not treat AI as a cheaper stand-in for a human writer or editor. It changes the **cost structure** of writing and therefore may invalidate process advice that evolved when alternate drafts, structural branches and reconstruction were expensive.

### Attention is the scarce resource

AI can cheaply generate, reconstruct, compare and stress-test multiple incompatible versions. The limiting resource is increasingly the human author's ability to:

- read deeply rather than skim variants;
- remember emotional effects across versions;
- exercise taste and responsibility;
- decide which branch deserves further attention;
- prevent attractive alternatives from contaminating current authority merely because they were articulated well.

Therefore cheap generation is **not** permission to generate indiscriminately.

> Generate branches when the branch itself is an experiment that can answer a consequential question.

### Prefer experiments over premature commitment

When an important craft question has materially different answers, it can be rational to build competing realizations rather than debate them indefinitely. Examples include:

- roomy versus compressed versus variable-density structure;
- incompatible relationship histories tested against the same later scene;
- a novel with versus without a favoured mechanism or motif;
- slower investigation versus high-propulsion research-as-action;
- alternative explanations designed to falsify a favourite reading.

Do not blend incompatible experiments into a compromise before they have been allowed to reveal their strengths.

### Evaluation before production volume

The main failure mode of cheap branching is not wasted generation; it is **human-attention overload and false authority through abundance**.

Protect against this by:

- limiting each experiment to a named question;
- defining evaluation criteria before generating many variants;
- using the same underlying material where possible;
- preserving why a branch was rejected, not just the branch itself;
- using external models as targeted pressure instruments rather than votes;
- reserving human readers for questions where human lived response adds information AI review cannot.

### Fiction is not software

Do not import software acceptance-test logic literally. A scene may look inefficient, fail explicit criteria, or resist explanation and still be the thing that makes the novel alive. Ordinary time, asymmetry, unexplained residue, humour and accidental resonance may acquire value only later.

AI collaboration is especially capable of over-optimizing coherence. Protect **productive waste and uncashed resonance** against that pressure.

### Current natural-density experiment

The roominess/compression question is the first deliberate application of this method. `planning/NATURAL-DENSITY-EXPERIMENTS-2026-08-11.md` treats the alternatives as experiments whose result should be discovered through consequences, not selected because one outline sounds more elegant.


## Possible Book III afterword note — 24 August 2026

This is a provisional afterword candidate, not a claim the finished trilogy must
make. Keep the stance modest: disclose intentional AI collaboration, own the
process and responsibility, and avoid claiming greatness for the result.

> This trilogy was written through an unusual collaboration between a human author
> and an AI system. That fact is not incidental to the books, but neither is it a
> replacement for authorship. The process was less like asking a machine to
> produce a novel, and more like building a rapid judgment loop: draft, resist,
> revise, test, argue, discard, discover.
>
> The AI brought speed, memory, breadth, and the ability to hold many possible
> versions of a world in suspension. I brought taste, doubt, moral pressure, lived
> preference, and the authority to say when something felt false. Outside critics,
> also AI-assisted at times, became part of the pressure system: not judges, but
> weather.
>
> What surprised me was not that the process could generate pages quickly. It was
> that the pages began to push back. Characters who had entered as structural
> necessities became the center of the work. Ideas that had seemed abstract became
> emotional only after someone in the story had to live with them. The books
> changed because the draft revealed what the outline had not known.
>
> In that sense, the method came to resemble one of the trilogy's own concerns:
> intelligence extended through systems, prediction, revision, and shared memory.
> We were not forecasting the future in any mystical sense. We were looking at
> pressures already present and asking what they might become if they kept
> becoming useful.
>
> The result is not a book written by a machine. It is also not a book I could
> have written alone in this form. It is a record of collaboration under
> acceleration, and of the human judgment required to keep acceleration from
> mistaking itself for meaning.


## Book I disclosure and author name — 10 September 2026

The author chose **Auke van Slooten** for publication and requested an explicit
Book I afterword naming ChatGPT's extensive roles as writer, editor and critic.
The name is implemented in Book I's title matter and EPUB metadata. The afterword
is provisional; see `planning/BOOK-I-AUTHOR-AFTERWORD-FICTION-NOTICE-2026-09-10.md`.
Earlier anonymity/pseudonym explorations remain history. The possible Book III
afterword above is not silently rewritten or treated as the approved Book I text.
