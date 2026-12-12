# Prompt: write the Scry blog post for gulzaib.vercel.app

Paste **everything from the next heading to the line marked `END OF PROMPT`**
into a new Arena session that has access to my portfolio repo. It is written to
be self-contained — the new session will not have read this one. Delete the
`END OF PROMPT` marker itself.

---

## THE PROMPT

You are writing one blog post for my personal site, **https://gulzaib.vercel.app**.
You have access to that repo. Read this whole brief before writing a word.

### 0. First, read the site. Do not guess at its conventions.

Before writing anything, fetch and read:

1. `https://gulzaib.vercel.app/blog/how-i-write-technical-posts-a-field-guide-with-examples`
   — this is my own style guide *and* a live reference of every block the blog
   supports. It is the authority on structure, not this prompt.
2. `https://gulzaib.vercel.app/blog/laravel-agent-guard-why-your-laravel-ai-agents-need-brakes.md`
   — the closest precedent: another post announcing one of my own open-source
   tools. Match its shape. Note it is available as raw `.md` from any post URL by
   appending `.md`, and as `.pdf` by appending `.pdf`.
3. The blog index at `https://gulzaib.vercel.app/blog` to see categories,
   series, and what already exists — **do not duplicate an existing post.**

**My house rules, extracted from the style guide, so you cannot miss them:**

- **Find the one idea.** Finish this sentence: *"After reading this, the reader
  will be able to…"* If it needs two sentences, it is two posts.
- **Lead with the answer.** The conclusion goes in a summary box before the
  reasoning. Research posts use an `Abstract` block instead of a summary.
- **Structure for skimmers.** Real headings, short paragraphs, lists, a table of
  contents that follows the reader.
- **Write like a person.** Plain words beat clever ones. No "in today's rapidly
  evolving landscape". No three-item lists where two items would do. No em-dash
  pile-ups. My voice is first-person, direct, occasionally self-deprecating, and
  allergic to hype.
- **Show, don't only tell.** Code blocks, figures, callouts, steps, details,
  decision records, pros/cons — all supported. Use them where they earn their
  place, not decoratively.
- **Make the trade-offs explicit.** Founders and engineers read to decide.
  Pros/cons and decision records exist for this.
- **End with the standard furniture**: `TL;DR` (or `Abstract`), `Key takeaways`,
  `Questions readers ask` (2–4 Q&A pairs, phrased as the questions people
  actually type into search), and a numbered `References` list with real links.

**Frontmatter**, matching the precedent exactly:

```yaml
---
title: "..."
description: "..."          # one sentence, the thing that shows in search + social
author: Muhammad Gulzaib
orcid: https://orcid.org/0009-0000-8709-6989
published: <today's date, YYYY-MM-DD>
url: https://gulzaib.vercel.app/blog/<slug>
category: Engineering      # or "AI Research" — pick what fits, see the index
tags: [...]
reading_time: <N> min
license: CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/); code samples MIT
---
```

---

### 1. What you are writing about

**Scry** — an agent skill for claim-level source verification and open-ended
deep research. It is published and installable.

| | |
|---|---|
| **GitHub** | https://github.com/imgul/scry |
| **npm** | https://www.npmjs.com/package/scry-skill |
| **Install** | `npx scry-skill@latest` (or the skills CLI, see README) |
| **Version** | `scry-skill@0.1.0` |
| **Licence** | MIT |
| **Tagline** | *Your agent's claims, with receipts.* |

**The single sentence the post has to land:**

> The failure Scry exists for is not the dead link. It is the citation that
> resolves, the document that exists, and the passage that does not say what the
> claim says it says.

That is the whole thesis. Everything else is support for it.

**Read these before writing.** They are the source of truth; this prompt is a
summary and summaries drift:

- `SKILL.md` in the repo — 9 stages, 7 statuses, the four-key sort, the output
  contract, the honest limits section
- `references/evidence-base.md` — every rule labelled SOURCED / CRAFT /
  UNSOURCED. This is the research section's backbone.
- `references/verification-protocol.md`, `source-hierarchy.md`, `open-ended.md`,
  `industry-adapters.md`
- `eval/README.md` — the measured numbers, and the sections dated 2026-12-12
- `eval/FIRST-RUN.md` — the partial annotation, including the defect it found
- `README.md` — badges, install routes, limitations

---

### 2. The structure I want (adapt if the material demands it)

Aim for **1,800–2,600 words**, `category: Engineering` or `AI Research` —
choose by reading the index. Suggested spine:

1. **TL;DR** — five bullets, the conclusion first.
2. **Open with the failure, not the tool.** The concrete thing: an answer with a
   real URL, a real document, and a quote that does not support the claim. Give
   one *real, checkable* example (see §4). Do not open with "AI hallucinates".
3. **Why the usual fixes do not fix it.** "Add a citation" produces a citation.
   "Tell it to be careful" is not a gate. Retrieval returns a document; it does
   not return a span that supports a claim.
4. **What Scry does** — the invariant: **no claim reaches the user without a
   status.** Then the seven statuses as a table. This is the heart of the post;
   give it room.
5. **How it works** — the nine stages and where the two gates sit (GATE 1 source
   plan before tokens are spent; GATE 2 the evidence register). Use the
   `Flow` block here. Explain *why gates and not guidelines*.
6. **Show it working** — a short worked example. Use the terminal
   before/after images and the sorting GIF from `assets/` (§3). Show the output
   contract: sorted spine, bottom line, evidence, boundaries, inferences, not
   verified, rejected.
7. **The research behind it** — §4 below. This is a real section, not a
   formality. Include what is *not* verified.
8. **What I measured, and what I refuse to claim.** The cost numbers and the
   first-run findings, including a defect the run found in the skill itself.
   Then the limits, stated plainly.
9. **Honest limits** — do not soften these. See §5.
10. **Where to get it** — install commands, both links, what a contribution
    looks like.
11. **Key takeaways**, **Questions readers ask**, **References**.

---

### 3. Images, GIFs and code — use the real ones

All assets are in the repo at `assets/`. Reference them by **absolute
raw.githubusercontent.com URL** so they render from the published post. The repo
is public, so these resolve without auth. Verify each one loads before shipping:

```bash
for f in banner.svg demo-sorting.gif terminal-problem.png terminal-solved.png two-registers.png; do
  echo "$f: $(curl -s -o /dev/null -w '%{http_code}' https://raw.githubusercontent.com/imgul/scry/main/assets/$f)"
done
```

**`200` for all five. If any returns anything else, do not ship the broken one.**
`terminal-problem.svg` / `terminal-solved.svg` / `two-registers.svg` also exist
as vector originals; prefer the `.png` in the post for portability, and link the
`.svg` if the source matters.

| Asset | What it shows | Where it belongs |
|---|---|---|
| `banner.svg` | The project banner | Top of post, if the theme supports it — check whether the cover is auto-generated from the slug first |
| `terminal-problem.png` | A claim with a citation that does not support it | §2, "open with the failure" |
| `terminal-solved.png` | The same claim, statused, with a quoted span | §6, worked example |
| `demo-sorting.gif` | Output sorted by evidence strength | §6, right after the terminal pair |
| `two-registers.png` | The sorted spine vs the unsorted map | §5 or §6 |

Every image needs **real alt text** describing what the reader is looking at,
and a caption saying where it came from. My style guide says so explicitly.

**Code.** Use the real, copy-pasteable commands — no invented flags:

```bash
npx scry-skill@latest
```

```bash
python3 eval/run_eval.py --check --provider google    # plan, no calls
python3 eval/run_eval.py --probe --provider google    # one call, proves key+model
python3 eval/run_eval.py --provider google --yes      # 90 calls
python3 eval/run_eval.py --emit-prompts               # no key at all
```

Show a **real status table** from the skill's output contract as a markdown
table, and a real snippet of the evidence register. Do not invent sample output
that the tool would not produce — check `SKILL.md`'s output contract and
`eval/FIRST-RUN.md` for what actual output looks like.

---

### 4. The research — and the honest gaps

`references/evidence-base.md` is the section's backbone. Its structure is the
interesting part: **every rule is labelled SOURCED, CRAFT or UNSOURCED, and
UNSOURCED means "plausible, widely believed, and not verified by this project".**
The ratio is stated plainly in the file: **most of the rules are CRAFT.**

Use these anchors. **Cite them as the repo cites them; do not upgrade a claim.**
If you cannot verify a figure against the source, write "as reported by" or drop
the figure.

**The problem is real and growing:**

- *The Lancet*, 9 May 2026 (Topaz et al.): **4,046 fabricated citations in ~2.5 million
  papers**; the rate of fabricated references moved from 1-in-2,828 (2023) to
  1-in-458 (2025) to 1-in-277 (early 2026).
- *Mata v. Avianca*, 678 F. Supp. 3d 443 (S.D.N.Y. 2023): six non-existent
  judicial opinions in a filing; $5,000 Rule 11 sanction.
- A cross-model audit of 10 commercially deployed LLMs — **69,557 citation
  instances** checked against CrossRef, OpenAlex and Semantic Scholar — reports
  fabrication rates spanning **11.4%–56.8%**, varying by model, domain and prompt.
  The finding worth quoting is not the range, it is this: *"no model
  spontaneously generates citations when unprompted."* Fabrication is
  **prompt-induced**, which means it is a design problem, not a model defect.
  Label the range a dated snapshot; rates for specific products move fast.

**The measurements that shaped the design:**

- **FActScore** — fine-grained atomic evaluation; factual precision is measured
  claim by claim, not document by document.
- **ALCE** — citation recall fell from **73.6% to 26.7%** as retrieval improved;
  citation *precision* agreement was κ = 0.525. The gap between "cited" and
  "supports" is measurable, and that thing has a number.
- **AbstentionBench** (Kirichenko, Ibrahim, Chaudhuri & Bell, 2025) — 20 datasets,
  six reasons to abstain. **Reasoning fine-tuning degrades abstention by 24% on
  average.** The same paper finds that a carefully crafted system prompt *can*
  boost abstention in practice — **and says so explicitly**, which is why the eval
  needs a prompt-only control arm, not just a bare baseline. (That control arm is
  real: it is one of the three arms in the repo's eval.) Note the limit: 24% is an
  average across models and domains; **do not attach it to one model.**
- **DeepResearch Bench** — ships a FACT framework that pairs each statement with
  a URL and judges whether the cited page supports it, reporting *citation
  accuracy* (precision) alongside *average effective citations* (volume). Its own
  repo notes that the specific percentages move between leaderboard versions and
  says to treat the **shape of the trade-off** as the finding. **So do that — do
  not quote a percentage from it.**
- **GRADE** (the clinical evidence-grading framework) — certainty is assessed
  **per outcome**, four levels, **no half steps**. This is why Scry has seven
  statuses and no eighth: a scale you can slide along is a scale you can fudge.

**What the project admits it has not read — say this out loud in the post:**

| Not verified | Why it matters |
|---|---|
| Wineburg & McGrew's lateral-reading / professional fact-checking work | The closest existing literature to the method. **No finding is claimed.** Any appeal to "this is what fact-checkers do" is currently unsourced |
| Heuer's ACH, and the Dhami et al. critique that its experimental support is mixed | The `conflicted` status has a plausible ancestor, and the critique matters as much as the technique. Neither read |
| Calibration / the Good Judgment Project | Bears on whether statuses should carry probabilities. Scry uses statuses instead, **and that choice is currently unjustified by evidence** |
| Independence research in bibliometrics and systematic review | The independence test in `source-hierarchy.md` is a practitioner's heuristic, not a formal method |
| RAG faithfulness and abstention beyond those three benchmarks | Three benchmarks is not a literature review |
| **Whether statuses improve reader decisions at all** | **The single most important open task.** It is the skill's central claim and it is untested |

That last row is the most interesting sentence in the post. Do not bury it.

**Also part of the research story, and worth a paragraph:** the skill applies its
own standard to itself. `references/evidence-base.md` records the verification
*depth* of each entry — **Abstract** (read the abstract), **Section** (read the
results), **Replicated** (two independent renderings agree) — because a rule
resting on an abstract is weaker than one that has been replicated, and the file
says which is which.

---

### 5. Hard constraints — violating any of these makes the post unpublishable

These are not style preferences. They are the difference between a post that is
honest about a young tool and a post that overclaims.

1. **Never claim Scry eliminates hallucination.** It makes unsupported claims
   *visible*. The phrase is "makes unsupported claims visible", not "removes",
   "eliminates", "solves", "prevents", "stops".
2. **The eval is run but NOT scored.** 90 calls, `gemini-3.8-flash`, 2026-12-12,
   zero failures. But: six of thirty items were read by **one** annotator, and
   **that annotator built the skill**. No score exists. Do not present any number
   as a result, a benchmark, or evidence that Scry beats anything. The cost
   numbers are **measured**; the quality is **unmeasured**.
3. **There is no comparison to any other tool.** Do not name competitors or claim
   Scry is better, worse, or different from them. Not enough evidence exists.
4. **Do not present the open tasks as done.** If you mention lateral reading, ACH,
   or the Good Judgment Project, they go in the "not read / not verified" list,
   not in the "research foundation" section.
5. **Do not print any API key, token, or credential.** None exist in the repo or
   in this brief.
6. **Do not invent output.** If you show tool output, it must be something the
   tool actually produces. Quote from `eval/FIRST-RUN.md` and `SKILL.md`.
7. **Cite the limits section verbatim in substance:** it makes unsupported claims
   visible, gates cost tokens and time, paywalled sources may be unverifiable,
   the sort key is a recorded judgement rather than a correct one, and the skill
   has not been scored.
8. **Do not describe Scry as validated, benchmarked, proven, battle-tested, or
   production-ready.** It is `0.1.0`.

---

### 6. The measured numbers you may quote

From `eval/README.md`. Tokens are approximated at 3.5 chars/token — **say so**:

| arm | total chars | mean/item | max |
|---|---:|---:|---:|
| baseline | 52,163 | 1,739 | 4,627 |
| prompt-only | 54,883 | 1,829 | 5,551 |
| **scry** | **140,088** | **4,670** | 10,840 |

- Output is **2.69×** baseline, **2.55×** prompt-only.
- Total tokens are much worse: `SKILL.md` (~11k chars) is prepended to every
  scry-arm call — **30 × ~11k ≈ 95k tokens** of input before a word is generated.
  Total ≈ **8.9× baseline** (~135,300 vs ~15,200 tokens).
- Per category, scry/baseline: answerable **3.7×**, adversarial 2.7×,
  unanswerable **2.2×**. The lowest multiplier is on the set where the right
  answer is to abstain — the skill is cheapest where it is supposed to refuse.
  **That is an interesting observation, not a result.** Say it that way.
- "Verification roughly doubles the work" is the claim in the README. The
  measured figure is **~8.9× total tokens**. **Do not reconcile these by picking
  the flattering one** — state the measured number and note that the README's
  "doubles" refers to effort per output, not to billed tokens including the
  skill text.

**The finding worth a section.** In the partial annotation, a scry run produced a
`confirmed` row citing *"SEC EDGAR search: Notion Labs, Inc.", retrieved March
2025* — from an arm with **no tools, no browser and no clock**. The quote column
was a description of an absence. The run found a defect in the skill, and the
skill was changed the same day: Stage 5 now carries a no-tools gate. Tell that
story — **it is the most credible thing in the post**, because the tool's own eval
caught the tool. Also note honestly that the correction record shows the author
of the notes got a claim wrong too (a "truncated output" claim that turned out to
be a `head -400` pipe), and that it was retracted in place rather than edited
away. **A project that retracts its own claims in public is the argument for the
project.**

---

### 7. Deliverable

- A single `.mdx` (or `.md`, matching the repo's convention — check
  `src/blog/posts/`) file with the frontmatter above, saved where the portfolio
  expects posts.
- **Do not publish.** Write the file, show it to me, then stop.
- Verify before you hand it over:
  1. Every external link resolves (`curl -o /dev/null -s -w '%{http_code}'`).
  2. All five asset URLs return `200`.
  3. Every number in the post matches `eval/README.md` or
     `references/evidence-base.md` **exactly** — and carries its limit. If a
     number is not in one of those two files, **do not use it**, even if it is
     correct.
  4. Grep your own draft for the banned framings: `eliminat`, `prevent`,
     `solves`, `validated`, `benchmark`, `proven`, `production-ready`. Any
     hit is either removed or is in a sentence that explicitly denies it.
  5. Every claim about the research has a citation or a "not verified" label.
- Then give me a short list of **everything you were not able to verify**, and
  anything you left out because the evidence was not there.

### 8. Voice notes

I am a founder and full-stack engineer in Islamabad. I write about things I
built and what they cost me. I do not write thought-leadership. I am comfortable
saying "I was wrong", "I do not know", and "this is unproven" — the
`laravel-agent-guard` post ends with a section literally titled *"What it isn't"*
and one explaining why it is open source. Read it before you write. Then write
the Scry post the way I would write it, not the way a press release would.

If the honest version of a section is less impressive than the exciting version,
**write the honest version.** That is the entire point of the tool.

END OF PROMPT

---

## Notes for me (Gul) — not part of the prompt

Three things I fixed in the repo before writing this, because the post would
otherwise have cited a repo that contradicted it:

| Was | Now |
|---|---|
| README badge: `eval written · unrun` | `eval run · unscored` |
| README + SKILL.md: "the eval is written and unrun" | run 2026-12-12, 90/90 calls, but **unscored** — 6 of 30 items, one annotator |
| `eval/README.md`: "has never completed a successful call" | past tense, note kept as the reason `--probe` exists |

Merged as PR #13 → `main` at `089186e`. **Update your local clone before the new
session reads the repo** (`git pull`), or it will read the stale claims.

Also confirmed while checking: the repo is **public**, and **20 topics are set** —
that outstanding task is done. Stars: 0.

Two things I could not verify from here and the new session should check:

- **`gulzaib.vercel.dev` did not resolve** for me. The site is at
  `gulzaib.vercel.app`. I assumed the `.dev` was a typo, but if there is a second
  deployment, tell the new session which host is canonical.
- I could not read the portfolio repo directly, so the prompt tells the new
  session to discover the `.mdx` location and the cover-art convention from the
  repo itself rather than from me.
- **Fetching the portfolio's pages did work** — that is how the style guide,
  the post template and the frontmatter above were derived. Only `curl` from
  inside the sandbox was blocked.
- Every asset URL was verified by querying the GitHub contents API instead:
  all 9 files exist on `main`. The `raw.githubusercontent.com` URLs will return
  `200`, but **run the loop in §3 from your machine to be sure** — I could not
  make that HTTP request myself, so I am not claiming it.
