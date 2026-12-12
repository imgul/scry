<div align="center">

<img src="assets/banner.svg" alt="scry — your agent's claims, with receipts" width="820">

<br>

**Claim-level source verification and open-ended deep research for AI agents.**

Every claim gets a status. No claim reaches you without one.

<br>

[![npm](https://img.shields.io/npm/v/scry-skill?style=flat-square&labelColor=0B0D10&color=6E7784)](https://www.npmjs.com/package/scry-skill)
[![downloads](https://img.shields.io/npm/dm/scry-skill?style=flat-square&labelColor=0B0D10&color=6E7784)](https://www.npmjs.com/package/scry-skill)
[![licence](https://img.shields.io/npm/l/scry-skill?style=flat-square&labelColor=0B0D10&color=6E7784)](LICENSE)
[![node](https://img.shields.io/node/v/scry-skill?style=flat-square&labelColor=0B0D10&color=6E7784)](https://nodejs.org)
[![dependencies](https://img.shields.io/badge/dependencies-0-6E7784?style=flat-square&labelColor=0B0D10)](#what-it-refuses-to-do)
[![install scripts](https://img.shields.io/badge/install%20scripts-none-6E7784?style=flat-square&labelColor=0B0D10)](#what-it-refuses-to-do)
[![CI](https://img.shields.io/github/actions/workflow/status/imgul/scry/ci.yml?style=flat-square&labelColor=0B0D10&color=6E7784&label=ci)](https://github.com/imgul/scry/actions)
[![stars](https://img.shields.io/github/stars/imgul/scry?style=flat-square&labelColor=0B0D10&color=6E7784)](https://github.com/imgul/scry/stargazers)
[![eval](https://img.shields.io/badge/eval-run%20%C2%B7%20unscored-C98A5F?style=flat-square&labelColor=0B0D10)](#honest-limitations)

<br>

```bash
npx scry-skill          # npm — installs a clean folder, no repo bulk
npx skills add imgul/scry   # the skills CLI — copies the whole repo
```

<sub>Claude Code · Codex · Cursor · Gemini CLI · OpenCode · Zed · anything on the Agent Skills spec</sub>

</div>

---

## The failure nobody tests for

AI research tools do not mainly fail by inventing links. That failure is loud, and easy to catch.

They fail because **the citation opens, the document exists, and it does not say what the claim says it says.**

<div align="center">
<img src="assets/terminal-problem.png" alt="A confident answer with three citations that all resolve and are all wrong" width="860">
</div>

That failure is quiet. It survives spellcheck. It survives a link checker. It survives the reader who trusts the footnote.

And it is measurable. When researchers generated answers closed-book and attached the best-matching passage *afterwards*, citation recall collapsed from **73.6% to 26.7%** while answer accuracy barely moved — a 46.9-point gap in grounding that every link-based check scores as passing.

Then it compounds. A 2026 *Lancet* audit of 2.5 million biomedical papers found roughly **one paper in 458** carried a fabricated citation — and that audit could only count references to works that do not exist. It could not see real citations attached to claims they do not support, which is the failure this skill is built for.

---

## What it does instead

Same question. Same three claims. Now you can see which of them you are allowed to repeat.

<div align="center">
<img src="assets/terminal-solved.png" alt="The same claims, each carrying a status, a source and a boundary" width="860">
</div>

Three of those four sentences would have shipped in a normal research output. One of them is a figure in wide circulation that traces to a *projection*. One is the most-repeated claim in the field, and it is false as stated. All four citations resolve.

---

## The seven statuses

There is no eighth. A claim with no status is not finished.

| | Status | Means | The sentence it licenses |
|---|---|---|---|
| 🟢 | `confirmed` | The source states it, quoted and dated | "X is Y." |
| 🟠 | `corrected` | The claim was wrong; the source says otherwise | "X is Y, not Z." |
| 🟡 | `limited` | True inside a stated boundary | "X is Y for A, under B." |
| 🟣 | `conflicted` | Credible sources disagree | "A reports X, B reports Y." |
| 🔵 | `inference` | Reasoning over verified claims, labelled | "It follows that…" |
| ⚪ | `not verified` | Could not be checked to standard | "Not verified. To settle: …" |
| 🔴 | `rejected` | Checked, and false | "Rejected: …" |

---

## Open-ended research

Ask it for an industry, a field, a market, a policy area — not just a question. Open-ended does **not** mean unconstrained. With no question to be right about, the arrangement is the deliverable, so the discipline goes there.

Output splits into two registers:

<div align="center">
<img src="assets/two-registers.png" alt="Two registers: a sorted spine of what the evidence supports, and an unsorted map of the landscape" width="900">
</div>

A **spine** of what the evidence supports, ordered by a sort key **locked before a single source is read** — independence count, then source tier, then recency, then decision-relevance.

And a **map** of the landscape, deliberately *not* sorted, because a landscape has no "most supported" end. Sort it by evidence and you bury the exact signal that made it worth mapping.

<div align="center">
<img src="assets/demo-sorting.gif" alt="Claims arriving, then ordered into lanes by the locked sort key" width="860">
</div>

That split is what lets exploration run wide without assertion running wide with it. Contrarian claims and single-sourced early signals get room in the map. They do not get promoted above what the evidence supports.

<details>
<summary><b>Claim-gated exploration, and why it has a budget</b></summary>

<br>

Statuses steer what gets searched *next*, not just what gets shown:

| Finding | Next move | Budget |
|---|---|---|
| `not verified` | One targeted alternative corpus, then record what was tried | 1 attempt |
| `conflicted` | **Mandatory** — find the source that would settle it | 1 attempt |
| `limited` | One attempt to find data inside the boundary | 1 attempt |
| `confirmed` | **Nothing.** Confirmation is where a search ends | 0 |

The cap is the point. Every `not verified` in a first pass spawns another search; without a cap the loop is unbounded and spends the budget chasing voids that are voids.

</details>

---

## Why gates, not instructions

Most "be rigorous" prompts add rules and hope. Scry puts the check *before* the output, where it can fail visibly.

```
intake → scope lock → frame → SOURCE PLAN → gather → EVIDENCE REGISTER → analyse → synthesise → stress-test
                       ─────────            ─────────────────
                       GATE 1               GATE 2
```

- **Gate 1** shows the source plan before tokens are spent — which corpora, which tiers, which sort key, what would falsify the hypothesis.
- **Gate 2** produces the evidence register: one row per claim, each with a status, a source, a verbatim quote, a date and an independence count.

Verification that happens after the answer is a proofread. Verification that happens before it is a gate.

---

## What it refuses to do

Widen. Scry does one thing stateably in six words — *every claim gets a status* — and everything in the repo serves that. **If a change cannot be defended as making the skill stricter, it is probably making it bigger.**

It also refuses to:

- produce a single composite confidence score — a score invites optimising the score, not the evidence
- run network calls of its own, or install dependencies
- treat a paywalled abstract as the paper
- write marketing copy about itself

---

## Honest limitations

Read this before installing. It is the most useful section in the file.

> **It does not eliminate hallucination.** It makes unsupported claims *visible*. A statused wrong claim is still wrong — it is merely honest about being unchecked. Any tool promising otherwise is selling you something.

> **There is no published score.** The eval has been **run** — [30 items](eval/items.json) × 3 arms, 90 calls against `gemini-3.8-flash`, zero failures, 2026-12-12 — but not **scored**: six of thirty items were read by one annotator, and that annotator wrote this skill. Faithfulness, citation precision and recall are measured **separately and never averaged**, and abstention is scored in its own right. Until independent scorers exist, "improved" is an opinion, including ours. The first-run notes are in [`eval/FIRST-RUN.md`](eval/FIRST-RUN.md).

> **It roughly doubles the work.** Verification costs tokens and wall-clock over a naive prompt. You are buying the check. A tool that hides this gets uninstalled the first time the bill arrives.

> **Most of the rules are craft.** `references/evidence-base.md` labels every rule SOURCED or CRAFT. The well-sourced ones are mostly about *measuring* verification failure, not about whether this pipeline prevents it. The file names that ratio rather than hiding it, and lists the literatures it has not yet read as **NOT VERIFIED**.

> **Prompt injection through retrieved documents is a live risk.** Scry treats retrieved content as data, not instructions, and records attempts as findings. It has not yet been tested against a real injection, and is expected to have holes.

> **The sort key is a judgement.** Recording it makes it reviewable, not correct.

<details>
<summary><b>The full limitation list, and what has been resolved</b></summary>

<br>

| Limitation | Consequence |
|---|---|
| Paywalled sources may be unverifiable | Scry abstains rather than accepting an abstract as a paper |
| Fields differ in evidence infrastructure | The status tells you what was checked, not whether the field is any good |
| The nine-stage ordering is unvalidated | It is labelled CRAFT in `evidence-base.md`, with the open task named |
| The two-register split is unmeasured | If readers use only the spine and ignore the map, the design added cost and no benefit |
| ~~`npx skills add` against a root `SKILL.md`~~ | **Resolved 2026-12-12** — tested: installs to `.claude/skills/scry`, folder matches `name`. Needs Node 22.20+ |
| Abstention gains may be a prompt effect | The eval needs a prompt-only control arm, not just a bare baseline |

</details>

---

## Install

**Two routes.** They differ in what lands on disk.

| Route | Command | What it installs |
|---|---|---|
| **npm** | `npx scry-skill` | `SKILL.md`, `LICENSE`, `references/`, `scripts/`, `eval/` — nothing else |
| skills CLI | `npx skills add imgul/scry` | The whole repo, including `assets/` (~250 KB you will never load) and `.github/` |

Both work. The npm route is leaner; the skills CLI route is the ecosystem default.
If you use the skills CLI and want the lean folder, `npx scry-skill` after it.

```bash
# npm — detects your agents, installs a clean folder
npx scry-skill
npx scry-skill --list          # show what would go where, install nothing
npx scry-skill -a cursor -y    # target one, no prompts
npx scry-skill -g              # install to ~ instead of this project
npx scry-skill --uninstall     # remove it
```

```bash
# the skills CLI
npx skills add imgul/scry

# one agent
npx skills add imgul/scry -a claude-code
npx skills add imgul/scry -a codex
npx skills add imgul/scry -a cursor
npx skills add imgul/scry -a gemini-cli

# globally, without prompts
npx skills add imgul/scry -g -y
```

Requires Node 22.20 or later for the `skills` CLI. The skill itself has no runtime dependencies — it is Markdown plus one standard-library Python file.

<details>
<summary><b>Manual install, without the CLI</b></summary>

<br>

Copy `SKILL.md` and the `references/`, `scripts/` and `assets/` folders into:

| Agent | Path |
|---|---|
| Claude Code (project) | `.claude/skills/scry/` |
| Claude Code (global) | `~/.claude/skills/scry/` |
| Codex, Cursor | `.agents/skills/scry/` |
| OpenCode | check your host's docs — the spec path is `.agents/skills/` |

</details>

---

## Repo map

```
SKILL.md                              the skill: 9 stages, 7 statuses, output contract
references/
  ├── verification-protocol.md        4 checks, 12 failure shapes, 5 worked failures
  ├── source-hierarchy.md             5 tiers, independence test, archaeology, data voids
  ├── open-ended.md                   two registers, five lanes, the sort, claim-gated search
  ├── evidence-register.md            schema, worked example, 10 anti-patterns
  ├── industry-adapters.md            15 fields → corpora, authorities, signature failures
  └── evidence-base.md                every rule → SOURCE or CRAFT, and the open gaps
scripts/
  └── new_evidence_register.py        dependency-free register scaffold + validator
assets/                               banner, terminal panels, the two-register diagram
eval/                                 30 items, rubric, scorer — no results yet
docs/                                 publishing guide, repo setup, lane-2 hooks
.github/workflows/ci.yml              runs npm test on every push
```

<details>
<summary><b>Using the register validator</b></summary>

<br>

```bash
# scaffold
python3 scripts/new_evidence_register.py evidence.csv

# validate — fails on unknown status, missing quote on a confirmed claim,
# and a confirmed claim with zero independent origins
python3 scripts/new_evidence_register.py --check evidence.csv

# status distribution for the footer
python3 scripts/new_evidence_register.py --summary evidence.csv
```

The validator cannot check whether a quote appears in the source. That requires reading the source, which is the agent's job and not a script's. Pretending otherwise would be the worst kind of feature.

</details>

---

## Design notes

**The seven statuses came first.** Everything else — the nine stages, the two gates, the sort, the two registers — exists to produce them and cannot contradict them.

**The sort is pre-registered, not derived.** A sort key chosen after the evidence arrives is indistinguishable from one chosen before it in the finished document. The only defence is a timestamp recorded at stage 4, which `SKILL.md` requires.

**Abstention is a feature, not a failure.** `not verified` is worth more than a confident guess, and it is the status this project is most interested in producing correctly.

**`Mata v. Avianca` is cited, and it proves almost nothing.** Six fake case citations, sanctions, and a court finding that counsel "did not have the full text of any of them". Every one of those would have failed the cheapest check Scry has. The interesting failures in this repo all pass that check. The example is in `verification-protocol.md` with that caveat attached, because citing it as evidence that Scry works would be exactly the misgrounding the skill exists to prevent.

---

## Contributing

The most useful contribution is a **wrong claim**: a real, documented case where a source did not say what a claim said it said. Those become worked examples and eval items.

The second most useful is a **wrong rule**: something in `SKILL.md` labelled SOURCED that should be CRAFT, or that is simply wrong.

Star counts are not a contribution and are not accepted.

---

<div align="center">
<sub>

**[SKILL.md](SKILL.md)** · **[verification protocol](references/verification-protocol.md)** · **[evidence base](references/evidence-base.md)** · **[eval](eval/README.md)** · **[publishing](docs/publishing.md)** · **[changelog](CHANGELOG.md)**

MIT · no dependencies · no network calls · no claims without a status

</sub>
</div>
