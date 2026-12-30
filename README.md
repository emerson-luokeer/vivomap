# VivoMap

**The living map of your project: decisions × screens × functions, linked.**

Created by **Emerson Luokeer**.

*Leia em português: [README.pt-BR.md](README.pt-BR.md)*

## In plain words

VivoMap exists so an AI agent stops working in the dark — and stops breaking things without warning. It comes in two simple parts:

### 1. The Index

Instead of re-reading one giant document every time (which burns context and loses the thread), the agent keeps the project's summary in short lists, **one line per item**:

- **Decisions:** what was decided (e.g., "a run only starts under an active API key").
- **Screens:** where it shows up for the user (e.g., "the Start run button, on the Runs screen").
- **Functions:** what the code executes underneath (e.g., the function that refuses the start when the key is revoked).
- **Links:** which line connects to which — and in which file exactly that is written.

And the rule that holds it all up: **the index is taken from the source, never from the agent's memory**. Every line points to a file that was opened and checked — an index from memory is a guess in a nice format.

### 2. The Safety Lock

The rest is rules that force the agent to make two quick checks:

- **Before touching code:** it answers in 3 lines which rule authorizes the change, which screen changes, and which function will be altered. If any answer is "I don't know", it searches the map and the decisions — and stops before coding if the answer still isn't there.
- **At the end of the lot:** it checks that nothing was left loose — a decided rule that never became a button, a button on screen that does nothing, a function no decision justifies — and returns a short report ending in **APROVADO** (approved) or **TRAVADO** (blocked), with the reason.

That is it. The rest of the method — the censuses that raise the index, the data format, the generated page and the closing ritual — is the full form of these two parts, and it lives in this repo's [`SKILL.md`](SKILL.md).

The heart is not any layer: it is the **links**. Every decision points to the functions that enforce it and to the spot on screen where it shows up; every function points back to the decision that justifies it. With that, two questions that cost hours today cost one walk:

- *"I'm changing this rule — what does it touch?"*
- *"This function exists — why? And what breaks if I touch it?"*

## Why "living"?

Because a still map is a dead map — and a dead map is worse than none, because it lies with confidence. VivoMap has a **maintenance ritual**: at every closing — area, lot or stage — the censuses are redone **only in the scope of the lot that is closing** (Delta-Only: re-read the sources of that lot's files, never the whole project), the diff is applied to the map data, and the page is republished. The impact questions and the orphan sweep, those run over the **whole map** — consulting the map is cheap. A closing without the map step is an incomplete closing.

## Install

VivoMap is a skill in `SKILL.md` format. Copy this repo's [`SKILL.md`](SKILL.md) into your AI agent's skills folder (for example, `~/.config/<your-agent>/skills/vivomap/SKILL.md`, or your tool's equivalent path) and ask the agent:

> "Build the living map of this project with VivoMap."

## How to use

1. **The three censuses.** The agent raises, always from the source (never from memory): the decisions from the project's documents; the views and actions from the screens; the functions from the live definition (database, routes, code).
2. **The data.** Everything becomes a single `mapa.json` with typed nodes (decision, screen, action, function) and typed links (`executa`, `aparece-em`, `chama`, `registrada-em`, `parte-de`) — each link with the **source** where it was verified and the pointable **`evidencia`** (file:line, route or commit) where the fact can be seen; a link with no pointable proof enters marked **PENDENTE_PROVA**, visible, never as a silent fact. Stable IDs allow incremental update by diff.
3. **The page.** From the JSON comes a **single self-contained HTML page** — zero CDN, zero external dependencies — that opens the same on a computer and on a phone, today and in five years: **instant text search**, the three layers listed and, per decision, the complete chain in **three side-by-side blocks** (decision ↔ screen/button ↔ function), with a **color per module** and the effect (write/read) and evidence badges on each link.
4. **The ritual.** At every closing: redo the censuses in the lot's scope (Delta-Only), apply the diff, compute the orphans in the three classes (orphan decision, ghost function, dead button) and settle each one's account, regenerate the page, and record everything in the closing report — which ends with the verdict line, **APROVADO** or **TRAVADO**. An unjustified orphan locks the closing: that is the padlock.

## Honesty rules

- Only what was **verified in the source** enters the map. A "probable" link does not enter.
- **Pointable proof or visible pending mark**: a link without `evidencia` (file:line) enters as PENDENTE_PROVA, in everyone's sight — never as a silent fact, never with invented evidence to "fill the field".
- A decided-but-not-built decision enters **marked** — never disguised as live.
- **An orphan is declared, not dressed up**: a justified orphan enters with its reason written; an unjustified orphan is a declared deviation — a link is never invented just to empty the list.
- Function, screen and document names are **the source's**. The map does not rename the project.
- If the map and the source disagree, the source is right and the map is wrong: fix the map and record the divergence.

## Example

The [`exemplo/`](exemplo/) folder carries a minimal fictional project (AgentLedger — an invented usage-control console for teams that run AI agents: API keys, budgets, webhooks) with the fictional sources (`telas.js`, `funcoes.sql`), the decision documents, the three censuses and the generated map — data (`mapa.json`, 19 nodes and 26 links), page (`mapa.html`) and the closing report (`fechamento.md`) — so you can see the format and the ritual without touching a real project.

## Go faster: the Premium Pack on Agensi

The skill in this repo is the whole method — free, MIT, forever. What it does not include is the worked material that makes the method fast to adopt:

- the **playbook** (zero to a published map, the exact prompts, a pass/fail checkpoint per step);
- a **complete worked example** with its full source files — the full map (26 nodes, 32 links), the generated page, and a second closing carried out in full;
- the **census templates** in three forms (filled, blank, field-by-field guide);
- the **closing-ritual kit**, with a filled diff report;
- the **prompt library**, the **glossary** and the **quick-start**.

None of that material is in this free repo.

[VivoMap on Agensi](https://agensi.io/skills/vivomap) — the method stays free; the pack is the shortcut.

## License

MIT — see [`LICENSE`](LICENSE). Use, copy, adapt; just keep the license notice.
