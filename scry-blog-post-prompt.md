# Prompt: write the Scry post for gulzaib.vercel.app

Paste **everything from `## THE PROMPT` to `END OF PROMPT`** into a new Arena
session. Delete the `END OF PROMPT` marker itself. The notes at the bottom are
for you, not the new session.

---

## THE PROMPT

You are writing one post for **Gul's Notebook**, the blog on
**https://gulzaib.vercel.app**, which lives in the repo **`imgul/my-portfolio`**.
You have access to that repo. Read this brief fully, then read the repo, then
ask me for the material you cannot invent.

### 0. Read these before you write anything

The repo documents itself. These files outrank this brief — **where they conflict
with it, they win.**

| Read | Why |
|---|---|
| `AGENTS.md` | The rules. Commands, where files live, what "done" means. |
| `docs/VOICE.md` | How I write. **The one rule is in §1 below and it changes how you work.** |
| `docs/BLOG_GUIDELINES.md` | Frontmatter field-by-field, structure, GEO/AIEO, the pre-publish checklist. |
| `docs/COVERS.md` | Covers are *rendered from frontmatter*. Read this before you write the `cover:` block. |
| `docs/AI_RESEARCH_COVERS.md` | Every AI Research cover is a curated `research` scene. Read before choosing one. |
| `src/blog/posts/agents-that-do-real-work-a-pragmatic-multi-agent-design.mdx` | A real AI Research post. Copy its shape, not mine. |
| `src/blog/posts/grounded-exam-generation-with-rag-retrieval-and-evaluation.mdx` | The closest subject matter. Read it so you do not repeat it. |
| `src/blog/components/mdx.tsx` | The only components that exist. **Never invent a component name.** |

Then run `npm install`, and confirm the baseline is green before you change
anything: `npm run lint:blog` and `npm run lint:slop`.

---

### 1. The rule that governs everything: this is my post, in my words

`docs/VOICE.md` says:

> **Posts are made from Gul's own words.** He talks a post through (voice note,
> call, dictation); an agent cuts, orders and formats that transcript. Agents may
> write headings, captions, table labels, link text, and short joins between his
> sentences, roughly one sentence in eight at most. **Agents do not write
> sections.**

So your job is **not** to draft the post. It is to build it from what I give you.

**Start by asking me for the material.** Do not write a single prose paragraph
until you have it. Ask for:

1. A **voice note or transcript** of me explaining why I built Scry, what it
   catches, and what it cost me. Even 5 minutes of talking is enough to build
   from. If I give you nothing, ask again. **Do not invent experiences, numbers,
   quotes, clients or failures.**
2. The **one idea**: the sentence that completes *"After reading this, the reader
   will be able to…"*. If it needs two sentences, this is two posts and we pick one.
3. Which **first-hand artefacts** I want in it, from the list in §4.

If I have no voice note for a section, that section gets **shorter**, not filled
in with generic prose. It is better to publish 900 words of mine than 2,000 words
of yours.

Your permitted writing: headings (written as the question the section answers),
`TLDR`, captions, alt text, table headers, link text, and short joins between my
sentences. That is all.

---

### 2. What the post is about

**Scry** — an agent skill for claim-level source verification and open-ended deep
research. Published, installable, MIT.

| | |
|---|---|
| **GitHub** | https://github.com/imgul/scry |
| **npm** | https://www.npmjs.com/package/scry-skill |
| **Install** | `npx scry-skill@latest` |
| **Version** | `scry-skill@0.1.0` |
| **Tagline** | *Your agent's claims, with receipts.* |

The sentence the post has to land, which is the repo's own:

> The failure this skill exists for is not the dead link. It is the citation that
> resolves, the document that exists, and the passage that does not say what the
> claim says it says.

Note the shape of that sentence, and be careful: **it is a "not X, it is Y"
pattern, which `docs/VOICE.md` bans in prose.** Use it as a heading or an epigraph
if you must, not as body prose. In the body, state Y.

Sources of truth in the Scry repo, in priority order:

- `SKILL.md` — 9 stages, 7 statuses, the four-key sort, the output contract, the
  honest limits. **This is the post's spine.**
- `references/evidence-base.md` — every rule labelled SOURCED / CRAFT / UNSOURCED.
  The research section comes from here.
- `references/verification-protocol.md`, `source-hierarchy.md`, `open-ended.md`
- `eval/README.md` and `eval/FIRST-RUN.md` — the measured numbers and the partial
  annotation.
- `README.md` — install routes, badges, limitations.

---

### 3. Frontmatter — copy this shape exactly

Matches `agents-that-do-real-work….mdx`. **`category` is `AI Research`** (my
call, already decided). Do not add `seriesSlug` unless you have checked
`src/blog/series.mjs` and chosen one deliberately.

```yaml
---
title: "<30-65 chars: say what the reader gets, main keyword early, no clickbait>"
seoTitle: "<optional, may differ>"
description: "<70-160 chars, unique, a promise the post keeps>"
date: 2026-12-15            # the day it goes public, Asia/Karachi. NEVER backdate.
                            # a future date schedules it; today's date publishes on merge
category: AI Research
cover:
  style: "research"
  scene: "<see §4 — do not invent one>"
  hookLines: ["…", "…"]
  hook: "…"                 # the lines joined by spaces
  alt: "<80-160 chars, describes what is on the image and repeats its words>"
tags: [llm, evaluation, …]  # 1-8, lowercase; reuse existing tags before inventing
art: network                # fallback art: galaxy|dna|road|city|book|stack|network|tree|mountains|globe
level: Advanced             # Beginner | Intermediate | Advanced
references: [ … ]           # every one cited with <Cite id="…" /> in the body
faq: [ { q: "…", a: "…" } ] # 2-4 real questions, each answered in 1-3 sentences
---
```

Rules the linters enforce, so do not fight them:

- **Title ≤ 70 chars, aim 30-65.** Description 70-160.
- **Exactly one `h1`.** The title is it. Never use `#` in the body; start at `##`.
- **No skipped heading levels.**
- **Every reference cited, every `<Cite>` has a reference.** Add `doi:` when the
  work has one. **Never invent a DOI.**
- **File name is the URL slug**: full title, lowercase, apostrophes dropped, runs
  of non-alphanumerics to hyphens. Long is fine; it is the convention here.
- Typographic quotes (’ “ ”) throughout. **No em dashes in prose.**

---

### 4. Covers and images

**The cover is generated from your `cover:` block. You cannot upload a PNG for an
AI Research post.** Read `docs/AI_RESEARCH_COVERS.md` and look at
`scripts/research-covers.mjs`.

Existing `research` scenes: `workflow`, `grounding`, `parsing`, `regression`,
`grading`. Each is a curated composition with its own captions, source asset and
evidence provenance, and the doc says plainly: **do not reuse a scene for
unrelated content.** Scry is verification and gating, which is not any of those
five.

So there are two acceptable paths, and you must pick one and tell me which:

1. **Add a new scene** (for example `claims` or `verification`) to
   `scripts/research-covers.mjs`, following the pattern of the existing five:
   deterministic rendering, real evidence constants, a stated grounding source.
   Harder, but it is what the doc asks for and the site stays consistent.
2. **Use the closest existing scene and say why it fits** in your handover note.
   Cheap, but it is a compromise and I want it named, not hidden.

Everything on a cover must be **true and appear in the post**. No invented
numbers, no fake benchmark improvements, no fabricated product UI.

**Inside the post**, use `<Figure>` for the real screenshots and GIF from
`assets/` in the Scry repo. Reference them by absolute URL — the repo is public:

```
https://raw.githubusercontent.com/imgul/scry/main/assets/<file>
```

| File | What it shows | Where it belongs |
|---|---|---|
| `terminal-problem.png` | a claim with a citation that does not support it | open with the failure |
| `terminal-solved.png` | the same claim, statused, with the quoted span | the worked example |
| `demo-sorting.gif` | output sorted by evidence strength | after the terminal pair |
| `two-registers.png` | sorted spine vs unsorted map | the output contract |
| `banner.svg` | project banner | only if a slot needs it |

All nine files exist on `main` and I have confirmed the URLs work. **Still check
each one loads before you ship it** (`curl -o /dev/null -s -w '%{http_code}'`),
and give every image real alt text plus a caption saying where it came from.

Code: use real, copy-pasteable commands only, with `title=` where the block has a
file name, and keep lines under ~80 characters. Use real text, never a screenshot
of code.

```bash
npx scry-skill@latest
```

```bash
python3 eval/run_eval.py --check --provider google   # the plan, no calls
python3 eval/run_eval.py --probe --provider google   # one call, proves key+model
python3 eval/run_eval.py --provider google --yes     # 90 calls
```

---

### 5. The research section

`references/evidence-base.md` is the backbone, and its structure is the
interesting part: **every rule is labelled SOURCED, CRAFT or UNSOURCED**, and the
file states plainly that **most of the rules are CRAFT**. Do not present craft as
science.

Anchors you may use. **Do not upgrade any of them**, and do not use a number that
is not in the files listed in §2.

**The problem is real, and measured in the published record:**

- *The Lancet*, 9 May 2026 (Topaz, Roguin, Gupta, Zhang & Peltonen), auditing
  ~2.5 million biomedical papers: **4,046 confirmed fabricated citations**, rising
  from one paper in 2,828 (2023) to one in 458 (2025) to one in 277 in early 2026.
- The part that matters: **the audit counted only references to non-existent
  works.** It explicitly did not capture real citations supporting claims they do
  not make. **The measured rate is a floor**, and the failure Scry targets is the
  part the audit could not see.
- *Mata v. Avianca*, 678 F. Supp. 3d 443 (S.D.N.Y. 2023): six non-existent
  judicial opinions, $5,000 Rule 11 sanction.
- A cross-model audit of 10 deployed LLMs, **69,557 citation instances** checked
  against CrossRef, OpenAlex and Semantic Scholar: fabrication spans
  **11.4%–56.8%**. The finding worth quoting is not the range — it is that *"no
  model spontaneously generates citations when unprompted."* Fabrication is
  prompt-induced. Label the range a dated snapshot.

**The measurements that shaped the design:**

- **FActScore** (Min et al., EMNLP 2023): one binary judgement per atomic claim
  beats a graded verdict, because a partial label hides which part was supported.
  Limit: Wikipedia biographies, an unusually clean domain; the authors say so.
- **ALCE**: citation recall **collapsed from 73.6% to 26.7%** when retrieval was
  added. The passages were real documents. Automatic precision agreement with
  humans was only **κ = 0.525**, versus κ = 0.698 for recall — the weaker
  measurement is the one everyone reports.
- **AbstentionBench** (Kirichenko, Ibrahim, Chaudhuri & Bell, 2025): reasoning
  fine-tuning **degrades abstention by 24% on average** across models and domains.
  The same paper finds a well-crafted system prompt *can* boost abstention in
  practice, which is exactly why an eval needs a **prompt-only control arm** and
  not just a bare baseline. (The Scry eval has one.) **Do not attach the 24% to a
  single model.**
- **DeepResearch Bench**: ships a FACT framework pairing statements with URLs and
  judging whether the cited page supports the statement, reporting citation
  accuracy (precision) next to average effective citations (volume), because
  accuracy and volume move in opposite directions. **Its percentages move between
  leaderboard versions — quote the shape of the trade-off, never a number.**
- **GRADE**, the clinical framework: certainty is assessed **per outcome**, four
  levels, **no half steps**. This is the reason for seven statuses and no eighth.
  A scale you can slide along is a scale you can fudge.

**What the project has not read. Put this in the post, in its own short section:**

| Not verified | Why it matters |
|---|---|
| Wineburg & McGrew's lateral-reading work | The closest literature to the method. **No finding is claimed.** "This is what fact-checkers do" is currently unsourced. |
| Heuer's ACH, and Dhami et al.'s critique of its experimental support | Plausible ancestor of the `conflicted` status. Neither read. The critique matters as much as the technique. |
| Calibration and the Good Judgment Project | Bears on whether statuses should carry probabilities. Scry uses statuses instead, **and that choice is not yet justified by evidence.** |
| Independence research in bibliometrics and systematic review | The independence test in `source-hierarchy.md` is a practitioner heuristic. |
| RAG faithfulness beyond those three benchmarks | Three benchmarks is not a literature review. |
| **Whether statuses improve reader decisions at all** | **The most important open task.** It is the skill's central claim and it is untested. |

Also worth a paragraph, because it is unusual: `evidence-base.md` records the
**verification depth** of each entry — **Abstract** (read the abstract),
**Section** (read the results), **Replicated** (two independent renderings agree).
A rule resting on an abstract is weaker than one that has been replicated, and
the file says which is which.

---

### 6. What I measured, and what I refuse to claim

From `eval/README.md`, second run of the notes, dated 2026-12-12. Tokens are
approximated at 3.5 chars/token — **say so**:

| arm | total chars | mean/item | max |
|---|---:|---:|---:|
| baseline | 52,163 | 1,739 | 4,627 |
| prompt-only | 54,883 | 1,829 | 5,551 |
| **scry** | **140,088** | **4,670** | 10,840 |

- Output is **2.69×** baseline and **2.55×** prompt-only.
- Total is far worse: `SKILL.md` (~11k chars) is re-sent on every scry call —
  30 × ~11k ≈ **95k tokens of input** before a word is generated. Total ≈
  **8.9×** (~135,300 vs ~15,200 tokens).
- By category, scry/baseline: answerable **3.7×**, adversarial 2.7×, unanswerable
  **2.2×**. The lowest multiplier is on the set where the right answer is to
  refuse. **That is an observation, not a result.** Say it that way.
- The README says verification "roughly doubles the work". The measured figure is
  **~8.9× total tokens**. **Do not pick the flattering one.** State the measured
  number and explain that "doubles" refers to effort per output, not to billed
  tokens including the skill text. The repo already says *"anyone quoting 2.7× is
  quoting the flattering half"* — that sentence is the honest one.

**The story worth a section.** In the partial annotation, a scry run produced a
`confirmed` row citing *"SEC EDGAR search: Notion Labs, Inc.", retrieved March
2025* — from an arm with **no tools, no browser and no clock.** The quote column
was a description of an absence. The run found a defect in the skill, and the
skill changed the same day: Stage 5 now carries a no-tools gate.

Tell that story. It is the most credible thing in the post, because the tool's
own eval caught the tool. Then say the rest: the notes author also got a claim
wrong — said three outputs were truncated when the cause was a `head -400` pipe —
and **retracted it in the file rather than editing it away**. A project that
retracts its own claims in public is the argument for the project.

---

### 7. Structure

`docs/BLOG_GUIDELINES.md` wants 800-2,000 words, answer first, `##` then `###`,
2-4 sentences per paragraph, `<Takeaways>` at the end. A long post needs more
sections, not longer ones.

Suggested spine — change it if the material says otherwise:

1. `<TLDR>` — 2-3 sentences, the answer, quotable on its own.
2. **Open with the failure**, not the tool. One real, checkable example.
3. **Why "add a citation" does not fix it.** A citation is returned by
   retrieval; a supporting span is not.
4. **The invariant**: no claim reaches the user without a status. Then the seven
   statuses as a table. Give this room.
5. **The nine stages and the two gates** (`Flow`), and why gates beat guidelines.
6. **The worked example** — terminal pair, the GIF, the output contract.
7. **The research** — §5, including the not-verified table.
8. **What I measured and refuse to claim** — §6.
9. **Honest limits** — §8.
10. **Where to get it** — install, both links, what a contribution looks like.
11. `<Takeaways>` (3-5, actionable today), then `faq` renders itself from
    frontmatter, then `<References />` renders itself too. **Do not hand-write
    those two.**

Components available: `TLDR`, `Abstract`, `Takeaways`, `Figure`, `Callout`,
`PullQuote`, `Stats`/`Stat`, `Timeline`/`Event`, `Decision`, `ProsCons`, `Steps`/
`Step`, `Tabs`/`Tab`, `FileTree`, `Kbd`, `Cite`, `References`, `BarChart`, `Flow`,
`Sidenote`, `Term`, `Details`, `LinkCard`, `PostLink`, `Faq`, `YouTube`, `Update`.
Check `mdx.tsx` for the props. **Never invent a component or a prop.**

---

### 8. Hard constraints — violating any of these makes the post unpublishable

1. **Never claim Scry eliminates hallucination.** It makes unsupported claims
   *visible*. Not "removes", "prevents", "solves", "stops".
2. **The eval is run but NOT scored.** 90 calls, `gemini-3.8-flash`, 2026-12-12,
   zero failures. But six of thirty items were read by **one** annotator, and
   **that annotator wrote the skill.** No score exists. Do not present any number
   as a result, benchmark, or evidence that Scry beats anything. Cost is
   **measured**; quality is **unmeasured**.
3. **No comparison to any other tool.** Do not name scite.ai, Perplexity,
   Elicit, Consensus or anything else and rank Scry against it. There is not
   enough evidence. One earlier draft of the annotation did exactly this and it
   was an error.
4. **Do not present the open research tasks as done.** They go in the
   not-verified table, not the foundation section.
5. **No API key, token or credential anywhere.** None exist in either repo.
6. **Do not invent tool output.** Anything shown must be something the tool
   actually produces; quote `eval/FIRST-RUN.md` and `SKILL.md`.
7. **Reproduce the limits in substance**: it makes unsupported claims visible, it
   does not remove them; gates cost tokens and time; paywalled sources may be
   unverifiable; the sort key is a recorded judgement, not a correct one; and the
   skill has not been scored.
8. **Never call it validated, benchmarked, proven, battle-tested or
   production-ready.** It is `0.1.0`.

---

### 9. Before you say it is done

`AGENTS.md` defines done, and there is no test suite — **the build is the check.**

```bash
LINK_PREVIEWS=off npm run build      # type-check included; must end "seo: … 0 errors"
npm run lint:blog                    # no new warnings
npm run lint:slop -- src/blog/posts/<slug>.mdx     # must be >= 95
npm run covers                       # render the cover, then LOOK at it full size
```

Then check by hand:

- [ ] `dist/og/<slug>.png` exists and looks right; `dist/blog/<slug>.pdf` exists.
- [ ] Every external link resolves (`curl -o /dev/null -s -w '%{http_code}'`).
- [ ] The five `raw.githubusercontent.com` asset URLs return `200`.
- [ ] Every number in the post appears in `eval/README.md` or
      `references/evidence-base.md`, **and carries its limit.** If a number is in
      neither file, **do not use it**, even if it is correct.
- [ ] Grep your draft for the banned framings: `eliminat`, `prevent`, `solves`,
      `validated`, `benchmark`, `proven`, `production-ready`, `seamless`,
      `leverage`, `landscape`, `delve`, `game-changer`. Every hit is either gone
      or inside a sentence that explicitly denies it.
- [ ] No em dashes in prose. Typographic quotes throughout.
- [ ] Read it aloud once. If a sentence sounds like a press release, it is mine
      to cut, not yours to rewrite.

**Do not publish.** Leave the file in `src/blog/posts/`, with `date:` set to a
future date so it stays scheduled, and show me the draft and the cover.

### 10. What to hand back

1. The `.mdx` file path, and the cover choice with the reason (§4, path 1 or 2).
2. `lint:blog` and `lint:slop` output.
3. A list of **everything you could not verify**, and anything you left out
   because the evidence was not there.
4. A list of **every sentence you wrote** that is not a heading, caption, label or
   link text, so I can check you stayed inside the one-in-eight budget.

If the honest version of a section is less impressive than the exciting one,
**write the honest version.** That is the entire point of the tool.

END OF PROMPT

---

## Notes for me (Gul) — not part of the prompt

### What changed from the first version, and why

The first brief I wrote guessed at the blog format. Now that I can read
`imgul/my-portfolio`, several things were wrong:

| My guess | Reality |
|---|---|
| `.mdx` frontmatter with `orcid`, `published`, `reading_time`, `license:` string | Actual keys: `seoTitle`, `date`, `category`, `cover:` block, `tags`, `art`, `level`, `references[]`, `faq[]`. ORCID/licence come from `src/blog/scholar.mjs`, not the post. |
| "Write it in my voice" | **`docs/VOICE.md` forbids it.** Agents do not write sections; posts are built from your transcript, one sentence in eight may be an agent's. The brief now makes asking for a voice note **step one**. |
| Use the assets as images | AI Research covers are **rendered from a `cover:` block** with a curated `research` scene. The five scenes (`workflow`, `grounding`, `parsing`, `regression`, `grading`) do not cover verification, and the doc says not to reuse a scene for unrelated content. The brief makes this an explicit choice: new scene, or name the compromise. |
| `category: Engineering` *or* `AI Research` | **`AI Research`**, per your call. |
| 1,800-2,600 words | Guidelines say **800-2,000** for deep dives. I used the repo's numbers, not mine. |
| No linters | `lint:blog`, `lint:slop` (≥ 95), `covers`, and a full `build` that must end `seo: 0 errors`. The brief now makes these the definition of done. |

### Send it a voice note

The single highest-leverage thing you can do: record 5-10 minutes talking about
why you built Scry, the moment you noticed a citation that resolved but did not
support its claim, and what the eval defect felt like. The rule in `VOICE.md` is
not decorative, and the post will be better if it is built from that recording.

### Verified

- `imgul/my-portfolio` is **public**, default branch `main`, JavaScript/Vite/React 19.
- `src/blog/posts/*.mdx`, `scripts/blog.mjs`, `scripts/covers.mjs`,
  `src/blog/scholar.mjs` all exist as `AGENTS.md` says.
- `AGENTS.md`, `docs/VOICE.md`, `docs/BLOG_GUIDELINES.md`, `docs/COVERS.md`,
  `docs/AI_RESEARCH_COVERS.md` all read directly.
- `art` is one of `galaxy|dna|road|city|book|stack|network|tree|mountains|globe`;
  `level` is `Beginner|Intermediate|Advanced`; `category` is
  `Founder|Engineering|AI Research|Writing`.
- The `agents-that-do-real-work` post is a real `AI Research` post with a
  `research`/`workflow` cover, confirming the shape above.
- **29 figures** in the brief traced to `eval/README.md`, `eval/FIRST-RUN.md`,
  `references/evidence-base.md` or `references/verification-protocol.md`.
  Two failed that check earlier and were removed: DeepResearch Bench
  `82.63 / 32.94`, which is not in the repo and which the repo explicitly says
  not to quote.

### Still unverified

- **Which cover scene to use** — needs a decision, and a new scene is real work
  in `scripts/research-covers.mjs`. I could not judge the five scenes visually.
- Whether `date:` should schedule the post or publish immediately. Your call.
- I have not run `npm run build` against the portfolio, only read its rules.
