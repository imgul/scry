# scry

**Your agent's claims, with receipts.**

Claim-level source verification and open-ended deep research for AI agents.

---

## The failure nobody tests for

AI research tools do not mainly fail by inventing links. That failure is loud and
easy to catch.

They fail because **the citation opens, the document exists, and it does not say
what the claim says it says.**

That failure is quiet. It survives spellcheck, it survives a link checker, it
survives the reader who trusts the footnote. And it is measurable. When
researchers generated answers closed-book and attached the best-matching passage
afterwards, citation recall collapsed from 73.6% to 26.7% while answer accuracy
barely moved — a 46.9-point gap in grounding that every link-based check scores as
passing. In a 2026 audit of 2.5 million biomedical papers, roughly one paper in 458
carried a fabricated citation — and that audit could only count references to works
that do not exist. It could not see real citations supporting claims they do not
make.

That second failure is the one Scry is built for.

## The invariant

**No claim reaches you without a status.**

| Status | Means |
|---|---|
| `confirmed` | The source states it. Quoted, dated, located. |
| `corrected` | The claim was wrong. The source says something else, and here is the delta. |
| `limited` | True inside a stated boundary — population, period, geography, method. |
| `conflicted` | Credible sources disagree. Both quoted. Plus what would settle it. |
| `inference` | Reasoning over verified claims. Not itself sourced. Labelled. |
| `not verified` | Could not be checked to standard. Here is what would settle it. |
| `rejected` | Checked, and false. |

There is no eighth option. A claim with no status is not finished.

## Before / after

*Illustrative, not a real incident. The numbers are invented to show the shape of
the difference — presenting a made-up example as a documented case would be the
exact failure this skill exists to prevent.*

**Without Scry:**

> Grid-scale battery storage is now the largest source of new US generating
> capacity, and costs have fallen 89% since 2010. The industry says storage is
> already cheaper than new gas peakers.

Three confident sentences. All three defensible-sounding. All three wrong in a way
a link check cannot catch.

**With Scry:**

> Battery storage now supplies the largest share of new **utility-scale** US
> generating capacity — `limited`: the figure excludes behind-the-meter
> installations, which changes the comparison.
>
> Storage costs fell **89% between 2010 and 2023** — `not verified`. The figure is
> in wide circulation but traces to a 2019 *projection*, not a measured series. The
> closest published cost series measures a different quantity. To settle: EIA or
> BNEF levelised cost data, by year, with methodology disclosed.
>
> "Storage is cheaper than new gas peakers" — `rejected`. The comparison that
> circulates prices 2-hour systems against peakers; the claim as stated drops the
> duration constraint, which is the whole comparison.

Same facts. Now you can see which of them you are allowed to repeat, and which
would embarrass you.

## Install

```bash
npx skills add imgul/scry
```

For a specific agent:

```bash
npx skills add imgul/scry -a claude-code
npx skills add imgul/scry -a codex
npx skills add imgul/scry -a cursor
```

Claude Code, Codex, Cursor, Gemini CLI, OpenCode and anything else implementing the
Agent Skills specification. No dependencies, no install-time scripts, no network
calls of its own — it is Markdown plus one standard-library Python file.

## What it does

Two jobs, one discipline.

**Deep research.** A nine-stage gated pipeline: intake → scope lock → frame → source
plan → gather → verify → analyse → synthesise → stress-test. Two gates matter:

- **Stage 4** shows you the source plan before tokens are spent — which corpora,
  which tiers, which sort key, what would falsify the working hypothesis.
- **Stage 6** produces the evidence register: one row per claim, each with a
  status, a source, a verbatim quote, a date and an independence count.

**Open-ended research.** No question, no answer to check. So the arrangement is the
deliverable, and the discipline goes there. Output splits into two registers: a
**spine** of what the evidence supports, ordered by a sort key **locked before any
source is gathered** — and a **map** of the landscape, which is deliberately *not*
sorted, because a landscape has no "most supported" end.

That split is what lets exploration run wide without assertion running wide with
it. Contrarian and early-signal claims get room in the map. They do not get
promoted above what the evidence supports.

## Why gates, not instructions

Most "be rigorous" prompts add rules and hope. Scry puts the check *before* the
output, where it can fail visibly:

- The source plan is shown before the research budget is spent.
- The evidence register is an artefact with columns, not a promise.
- The sort key is fixed before evidence arrives, so it cannot be chosen to flatter
  what was found.

Verification that happens after the answer is a proofread. Verification that happens
before it is a gate.

## Honest limitations

Read these before installing. They are the most useful section in this file.

- **It does not eliminate hallucination.** It makes unsupported claims *visible*.
  A statused wrong claim is still wrong — it is merely honest about being unchecked.
  Any tool promising otherwise is selling you something.
- **It roughly doubles the work.** Verification costs tokens and wall-clock time
  over a naive prompt. That is the trade, stated plainly. You are buying the check.
- **The sort key is a judgement.** Independence → tier → recency → relevance is this
  project's choice. Recording it makes it reviewable, not correct.
- **Most of the rules are craft.** Of the rules in `SKILL.md`, the well-sourced ones
  are about *measuring* verification failure, not about whether this pipeline
  prevents it. `references/evidence-base.md` labels every rule SOURCED or CRAFT and
  names the open tasks. The ratio is not flattering.
- **There is no published score yet.** The eval — 10 answerable, 10 should-abstain,
  10 adversarial, with faithfulness and citation precision/recall measured against
  it — is the next thing this project builds. Until that score exists, "improved" is
  an opinion. That is the honest state of it.
- **Paywalled and gated sources may be unverifiable.** Scry abstains rather than
  treating an abstract as a paper.
- **Prompt injection through retrieved documents is a live risk.** Scry treats
  retrieved content as data, not instructions, and records attempts as findings.
  This has not yet been tested against a real injection, and is expected to have
  holes.

## What it refuses to do

Grow. Scry does one thing stateably in six words — *every claim gets a status* — and
everything in the repo serves that. Feature requests that widen the scope are
presumptively wrong. If a change cannot be defended as making the skill *stricter*,
it is probably making it bigger.

It also refuses to: produce a single composite confidence score (a score invites
optimising the score, not the evidence); run network calls; install dependencies; or
write marketing copy about itself.

## Repo map

```
SKILL.md                              the skill: 9 stages, 7 statuses, output contract
references/verification-protocol.md   four checks, 12 failure shapes, 5 worked failures
references/source-hierarchy.md        5 tiers, independence test, archaeology, data voids
references/open-ended.md              two registers, five lanes, the sort, claim-gated search
references/evidence-register.md       schema, worked example, 10 anti-patterns
references/industry-adapters.md       15 fields → corpora, authorities, signature failures
references/evidence-base.md           every rule → source or CRAFT, and the open gaps
scripts/new_evidence_register.py      dependency-free register scaffold + validator
```

## Contributing

The most useful contribution is a **wrong claim**: a real, documented case where a
source did not say what a claim said it said. See `.github/ISSUE_TEMPLATE/`. Those
become worked examples in the protocol.

The second most useful is a **wrong rule**: a rule in `SKILL.md` that is labelled
SOURCED and should be labelled CRAFT, or that is simply wrong.

Star counts are not a contribution and are not accepted.

## Licence

MIT.
