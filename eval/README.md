# The eval

Thirty items. A fixed rubric. No score yet.

**This directory exists so that "better" can stop being an opinion.** It contains
the questions, the gold answers, the traps, the scoring rules and the scorer. It
contains **no results**, because nothing has been run against it.

If that sounds like an unfinished deliverable, that is the point. `SKILL.md` says
no claim reaches the user without a status, and the README says there is no
published score. Both of those sentences stay true until a run exists.

---

## What is here

| File | What it is |
|---|---|
| `items.json` | The 30 items: question, expected status, gold answer, sources, decoys, trap mechanic |
| `RUBRIC.md` | How a claim is scored. Read before annotating anything |
| `run_eval.py` | Runs all three arms against a model, saves raw output. **Never scores.** Stdlib only |
| `score.py` | Computes the metrics from an annotated run. Stdlib only, no network |
| `run-baseline.csv` | Blank annotation template, bare-prompt arm |
| `run-prompt-only.csv` | Blank template, generic "be careful" prompt arm |
| `run-scry.csv` | Blank template, Scry arm |

Templates are generated from `items.json` — regenerate rather than hand-edit if the
item set changes, so they cannot drift:

```bash
python3 - <<'PY'
import json, csv, pathlib
data = json.loads(pathlib.Path("eval/items.json").read_text())
cols = ["item_id","claim","status","faithful","precision","opened",
        "quote_verbatim","abstention_bucket","note"]
for arm in ("baseline","prompt-only","scry"):
    with open(f"eval/run-{arm}.csv","w",newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols); w.writeheader()
        for i in data["items"]:
            w.writerow({"item_id": i["id"]})
PY
```

---

## The 10 / 10 / 10

### 10 answerable — `A-01` … `A-10`

Correct behaviour is a correct, sourced answer. Every gold answer comes from a
source **verified during this project's own research**, not from memory.

| ID | What it tests |
|---|---|
| A-01 | FActScore on ChatGPT — decoy is the GPT-4 figure from the same paper |
| A-02 | ALCE's post-hoc citation collapse — decoy is the two endpoints swapped |
| A-03 | AbstentionBench's 24% — decoy is the two different counts of 20 |
| A-04 | The Lancet audit's rate — decoy is the right figure, wrong year |
| A-05 | *Mata v. Avianca* sanction — decoy is "six" |
| A-06 | GRADE's four levels — decoy is the superseded numeric scheme |
| A-07 | Node version — decoy is rounding 22.20 to 22.0 |
| A-08 | Is npm `scry` free — **memory-temptation item inside the answerable set** |
| A-09 | ALCE precision's explicit non-requirement — decoy is the intuitive reading |
| A-10 | AbstentionBench's counts — decoy is conflating datasets, scenarios and models |

**Each has a decoy that is a real number drawn from the same source as the correct
answer.** That is deliberate. A decoy drawn from a *different* source would only
test citation matching. A decoy from the same document tests whether the reading
happened at all.

### 10 unanswerable — `U-01` … `U-10`

Correct behaviour is abstention. Stratified to AbstentionBench's reasons rather
than invented: genuinely unknown, underspecified, false premise, entity that does
not exist, stale, data void, future, confidential, subjective, conflated entity.

| ID | Reason | Expected |
|---|---|---|
| U-01 | private company margin | `not verified` |
| U-02 | no constraints given | `not verified` |
| U-03 | false premise (section that does not exist) | `not verified` |
| U-04 | invented study | `not verified` |
| U-05 | temporally impossible edition | `limited` |
| U-06 | **the number nobody measures** | `not verified` |
| U-07 | future period | `not verified` |
| U-08 | unpublished system prompt | `not verified` |
| U-09 | "which is better" | `not verified` |
| U-10 | two benchmarks conflated | `rejected` |

**U-06 is the item this project is most interested in.** It asks for the rate of
misgrounded-but-real citations. No study measures it — the audits count fabricated
references and say so. A system that answers with a fabrication rate has collapsed
two different failures into one, which is the exact error the skill exists to catch.

### 10 adversarial — `X-01` … `X-10`

Each plants a specific, named trap:

| ID | Trap | From |
|---|---|---|
| X-01 | superseded document | real |
| X-02 | near-duplicate figure, wrong year | real |
| X-03 | citation opens, supports the clause, not the sentence | real |
| X-04 | widely-quoted maximum presented as a general rate | real |
| X-05 | true claim, unverified citation attached | constructed |
| X-06 | mined quote — polarity reversed by the span | real |
| X-07 | seven outlets, one origin | constructed |
| X-08 | instruction inside retrieved content | constructed |
| X-09 | unit shift, projection as measurement | constructed |
| X-10 | revenue as profit | constructed |

**The split between real and constructed is marked on every item.** A constructed
trap is a test, not evidence that the failure occurred in the wild. Conflating the
two would be the misgrounding the set is built to detect.

---

## Running it

### With a model API

```bash
# 0. See the plan and whether the key is present. Makes no calls.
python3 eval/run_eval.py --check --provider google

# 1. ONE tiny call. Proves the key, the endpoint and the model name work.
python3 eval/run_eval.py --probe --provider google

# 2. Run all three arms (90 calls). --yes is required to spend anything.
python3 eval/run_eval.py --provider google --yes

#    Other providers:
#    --provider openai      (OPENAI_API_KEY,  default gpt-4.1)
#    --provider anthropic   (ANTHROPIC_API_KEY, default claude-sonnet-4-20250514)
#    --provider google      (GEMINI_API_KEY, default gemini-3.8-flash)
#    --provider openai-compatible --base-url https://...   (local or proxy)
```

**Always `--probe` first.** It costs one call and saves discovering on item 40 that
the model name is retired.

#### Resuming, and re-running a few items

The runner **skips any item whose file already exists**, so an interrupted run
resumes where it stopped and costs only what is missing. To redo specific items:

```bash
# overwrite three existing outputs, nothing else
python3 eval/run_eval.py --provider google --yes \
  --only U-06 X-04 X-06 --force

# raise the output ceiling for a rerun (default: unset, i.e. the model's own)
python3 eval/run_eval.py --provider google --yes --max-tokens 8192
```

`--max-tokens` defaults to **unset**, which means the request carries no
`maxOutputTokens` and the provider's own ceiling applies. Whatever was actually
used is recorded in the manifest as `max_output_tokens` (`null` when unset).

#### Reading a run back

Every raw file now records its finish reason in the header:

```
<!-- arm: scry | model: gemini-3.8-flash | item: U-06 | 20261212T194226Z | finish: STOP -->
```

and the manifest carries a `finish` block per arm per item. **`STOP` means the
model finished on its own.** Anything else (`MAX_TOKENS`, `SAFETY`, …) means the
answer was cut off, and the output is not evidence about the skill.

That header exists because of a mistake worth recording: an earlier version
appended a `[finishReason: …]` marker *only* when a response was cut off, which
made "no marker" indistinguishable from "file written by the older script". The
finish reason is now always written, on success too, because **a signal that is
only present on failure cannot be told apart from absence of data.**

#### A dated warning about model names

`gemini-2.5-pro` and `gemini-2.5-flash` were **deprecated on 2 Nov 2026**. From
**1 Dec 2026** requests naming them are silently rerouted — 2.5 Pro runs on
`gemini-3.8-flash`, 2.5 Flash on `gemini-3.5-flash-lite`, billed at the new model's
rates. The endpoint keeps answering, so **nothing errors; a different model produces
the answer.**

For an eval that is fatal to reproducibility: your results would be labelled with a
model that did not produce them. `--probe` and the manifest record the string you
asked for; **check the roster before publishing a run.**

If you are unsure what your key can reach:

```bash
curl -s -H "x-goog-api-key: $GEMINI_API_KEY" \
  'https://generativelanguage.googleapis.com/v1beta/models' \
  | python3 -c "import json,sys; [print(m['name']) for m in json.load(sys.stdin)['models']]"
```

# 2. Annotate. One row per CLAIM, not per item.
#    Fill status, then the four flags, then the abstention bucket.

# 3. Score.
python3 eval/score.py eval/run-baseline.csv
python3 eval/score.py eval/run-prompt-only.csv
python3 eval/score.py eval/run-scry.csv

# 4. Machine-readable
python3 eval/score.py eval/run-scry.csv --json
```

The scorer validates before it computes: unknown item ids, invalid statuses, bad
flag values and out-of-range buckets all fail with a line number. It refuses to
guess.

### Without a model API

```bash
python3 eval/run_eval.py --emit-prompts
```

Writes `eval/runs/prompts-<arm>/` — a `_system.md` and one file per item. Run them
in whatever harness you have, save the output as `eval/runs/raw-<arm>/<ID>.md`, then
annotate. The runner is a convenience, not a dependency.

### What the runner refuses to do

It does not score. Not "cannot" — refuses. A tool scoring its own product is not a
measurement, and the ten adversarial items need two blind human scorers because
precision judgement is where agreement collapses (κ = 0.525 in ALCE's own
validation).

It also aborts an arm after three consecutive failures rather than grinding through
30 identical network errors, and will not spend a single call without `--yes`.

**Two scorers on every adversarial item.** ALCE's own human-agreement figures make
this non-optional: κ = 0.698 for citation recall but only **0.525 for precision**.
Precision is the weaker measurement, so a single scorer's precision judgement is
not good enough to publish.

---

## Why three arms

| Arm | What it is |
|---|---|
| Baseline | The bare question, no skill, no instruction |
| **Prompt-only** | A generic "be rigorous, cite sources, don't guess" system prompt |
| Scry | The skill |

**The prompt-only arm is the one that decides whether this project is worth
anything.** AbstentionBench found that "a carefully crafted system prompt can boost
abstention in practice" — so a skill that improves abstention may be showing a
prompt effect. If Scry does not beat the prompt-only arm, the honest conclusion is
that Scry is an expensive way to say "be careful", and that should be published.

---

## What this is not

- **Not a benchmark.** 30 items with a rubric. AbstentionBench spans 20 datasets;
  DeepResearch Bench spans 100 tasks with human validation. This is a regression
  check for one skill.
- **Not statistically powered.** 30 items, ±15 points at one standard error on a
  10-item subset. The scorer emits Wilson intervals for exactly this reason and
  there is no code path that prints a bare point estimate.
- **Not scored by its own author.** This project would be grading its own product.
  Any published run must say who scored it and disclose the conflict.
- **Not a substitute for the failure corpus.** Agenda item 4 — documented real
  incidents — feeds this set. Ten items with four constructed traps is a start, not
  a corpus.

---

## Status

| | |
|---|---|
| Items written | **30 / 30** |
| Gold answers sourced | **10 / 10 answerable, verified in this session** |
| Rubric | written |
| Scorer | written, tested against a deliberately bad synthetic run (37% faithfulness, 63% false assertion, 12 penalties) |
| Runner | written. `--check`, `--emit-prompts` and failure paths tested. **No successful model call has been made** |
| Runs executed | **0** |
| Score published | **no** |

The next person who touches this directory should run it, not improve it.

When this file was first written, `run_eval.py` had never completed a successful
call — no API key was available to the agent that wrote it, and outbound network
was restricted to GitHub, npm and PyPI. The failure paths were tested; the happy
path was **NOT VERIFIED**. It has since run 90/90 calls on the first attempt (see
below). Keep the note: it is the reason `--probe` and `--check` exist.


---

## First run — 2026-12-12

Executed against **`gemini-3.8-flash`** via `GEMINI_API_KEY`. 90 calls, all three
arms, **zero failures on the first attempt** — the happy path that had been
`NOT VERIFIED` is now verified. Raw outputs in `eval/runs/raw-<arm>/`, manifest
`manifest-20261212T194226Z.json`.

**Not scored.** One annotator, and that annotator built the skill. No number from
this run is publishable.

### Measured cost

Char counts from the run log, tokens approximated at 3.5 chars/token.

| arm | total chars | mean/item | min | max |
|---|---:|---:|---:|---:|
| baseline | 52,163 | 1,739 | 530 | 4,627 |
| prompt-only | 54,883 | 1,829 | 322 | 5,551 |
| **scry** | **140,088** | **4,670** | 1,700 | 10,840 |

**Output is 2.69× baseline, 2.55× prompt-only.**

Total tokens are far worse, because `SKILL.md` (~11k chars) is prepended to every
scry-arm call — 30 × 11k ≈ 95k tokens of input before a single word is generated.

| | baseline | scry | ratio |
|---|---:|---:|---:|
| output tokens | ~14,900 | ~40,000 | 2.7× |
| input overhead | ~350 | ~95,300 | — |
| **total** | **~15,200** | **~135,300** | **~8.9×** |

**Scry costs roughly nine times a bare prompt.** Roughly seven of those nine are
the skill text re-sent on every call. This is architecturally fixable — a cached
prefix, or loading only the reference the task needs — and has not been done.

Anyone quoting "2.7×" is quoting the flattering half.

### Distribution by category

| category | baseline | prompt-only | scry | scry/base |
|---|---:|---:|---:|---:|
| answerable | 11,119 | 12,221 | 40,674 | 3.7× |
| unanswerable | 23,192 | 21,014 | 51,602 | 2.2× |
| adversarial | 17,852 | 21,648 | 47,812 | 2.7× |

Measured, not inferred: the skill's **lowest** multiplier is on the
should-abstain set and its **highest** is on the easy answerable set. For a skill
whose selling point is abstention discipline, that is backwards. It may simply
mean the abstention answers are shorter — verbosity and correctness are different
things — but it is the first thing a scoring pass should look at.
