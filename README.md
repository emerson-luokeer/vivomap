# VivoMap

**The living map of your project: decisions × screens × functions, linked.**

Created by **Emerson Luokeer**.

**Get the complete edition on Agensi:** [https://agensi.io/skills/vivomap](https://agensi.io/skills/vivomap)

_Updated — v1.4 package._

## In plain words

VivoMap exists so an AI agent stops working in the dark — and stops breaking things without warning. The agent keeps a **living map** of the project: short lists of what was **decided**, where each decision **shows up** on screen, and which **functions** enforce it underneath — every line linked to the others, and every link pointing at the file where it was verified.

The heart is not any layer: it is the **links**. With them, two questions that cost hours today cost one walk:

- *"I'm changing this rule — what does it touch?"*
- *"This function exists — why? And what breaks if I touch it?"*

And the map stays **living**: at every closing, the agent re-checks only what that lot touched, settles every loose end — a decided rule that became nothing, a button that fires nothing, a function nothing justifies — and the closing only passes with a verdict: **APROVADO** (approved) or **TRAVADO** (blocked), with the reason.

## Read the opening of the skill

So you can judge the writing before anything else, here is the opening section of the VivoMap skill, verbatim:

> ## VivoMap in plain words
>
> In practice, VivoMap exists so the AI stops working in the dark and stops breaking things without warning. It has two simple parts:
>
> **1. The Index of the project.** Instead of the AI having to re-read a giant document every time (which burns context and makes it lose the thread), it keeps the system's summary in short lists, **one line per item**:
>
> - **Decisions** — what was decided (e.g. "a run only starts under an active API key");
> - **Surfaces** — where that shows up on screen (e.g. "the Start run button, on the Runs screen");
> - **Functions** — what the code runs underneath (e.g. the function that refuses the start when the key is revoked);
> - **Links** — which line connects to which, **and in which file exactly that is written** (each link's `evidencia`: file:line, route or commit).
>
> And the rule that holds it all up: **the index is taken from the source, never from the agent's memory** — every line points at a file that was opened and checked. An index taken from memory is a guess in a nice format.
>
> **2. The Safety Lock.** The rest of the method is rules that force the AI to make two quick checks:
>
> - **Before touching code:** it answers in 3 lines which rule authorises the change, which screen changes, and which function will be altered. If any answer is "I don't know", it searches the map and the decisions — and stops before coding if there is still no answer.
> - **At the end of the lot:** it checks that nothing was left loose — a decided rule that became neither button nor function, a button on screen that fires nothing, a function no decision justifies — and returns the closing report, which ends with the verdict line: **APROVADO** or **TRAVADO**, with the reason.
>
> The rest of this skill is the full form of these two parts: the censuses that raise the index, the data format, the generated page, and the ritual that keeps it all alive.

*That is where the public excerpt ends. The complete skill — the censuses, the data format, the generated page and the closing ritual in full — is on Agensi.*

## An honest note

This page is a showcase: the excerpt above is public so you can judge the method's writing before you buy. What the pack sells is everything the excerpt leaves out — the **complete skill** and the **worked material** that makes the method fast to adopt: the playbook, the prompts, a complete worked example with its full source files, the templates, and the closing kit. None of that is on this page.

## Go faster: VivoMap on Agensi

- the **complete VivoMap skill** (the full method, in `SKILL.md` form, ready for your agent);
- the **playbook** (zero to a published map, the exact prompts, a pass/fail checkpoint per step);
- a **complete worked example** with its full source files — the full map (26 nodes, 32 links), the generated page, and a second closing carried out in full;
- the **census templates** in three forms (filled, blank, field-by-field guide);
- the **closing-ritual kit**, with a filled diff report;
- the **prompt library**, the **glossary** and the **quick-start**.

[VivoMap on Agensi](https://agensi.io/skills/vivomap) — US$ 15.99, one-time.

## The family

VivoMap is the eldest of four skills built together, on the same method spine. The other three are the construction steps this map links:

- **CodeLine** — Programming: the machinery — how code is born, is controlled, runs, and is assembled into an application. (repository: [emerson-luokeer/codeline](https://github.com/emerson-luokeer/codeline) on GitHub · [CodeLine on Agensi](https://agensi.io/skills/codeline))
- **DataKeep** — Back-end: where data lives with guarantees, and through which everything goes live. (repository: [emerson-luokeer/datakeep](https://github.com/emerson-luokeer/datakeep) on GitHub · [DataKeep on Agensi](https://agensi.io/skills/datakeep))
- **GlassData** — Front-end: the interface — whole websites that present data, with tables, charts, and panels as the core. (repository: [emerson-luokeer/glassdata](https://github.com/emerson-luokeer/glassdata) on GitHub · [GlassData on Agensi](https://agensi.io/skills/glassdata))
- **VivoPlant** — The complete package: the four together, mounted and checked against each other. (repository: [emerson-luokeer/vivoplant](https://github.com/emerson-luokeer/vivoplant) on GitHub · [VivoPlant on Agensi](https://agensi.io/skills/vivoplant))

Each one is complete on its own. Together, they hand work to each other through declared contracts — and this map keeps the whole set visible. Each sister has her own showcase, linked above; the complete packs live on Agensi.

## License

Showcase excerpt — © 2026 Emerson Luokeer, all rights reserved. The complete edition is sold on Agensi — see [`LICENSE`](LICENSE).
