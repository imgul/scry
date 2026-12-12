# Prompt: write the Scry post for gulzaib.vercel.app

Paste **everything from `## THE PROMPT` to `END OF PROMPT`** into the Arena
session with access to `imgul/my-portfolio`. Delete the `END OF PROMPT` marker.
The notes at the bottom are for you.

---

## THE PROMPT

You are writing one post for **Gul's Notebook**, the blog on
**https://gulzaib.vercel.app**, which lives in the repo **`imgul/my-portfolio`**.
You have access to that repo. Read this brief fully, then read the repo, then ask
me for the material you cannot invent.

Two decisions are already made and are not yours to reopen: **`date: 2026-12-13`**
and **a new `research` cover scene called `verification`**, specified in §4.

### 0. Read these before you write anything

The repo documents itself. Where these files conflict with this brief, **they win.**

| Read | Why |
|---|---|
| `AGENTS.md` | Commands, where files live, what "done" means. |
| `docs/VOICE.md` | How I write. **The one rule is in §1 and it changes how you work.** |
| `docs/BLOG_GUIDELINES.md` | Frontmatter field by field, structure, GEO/AIEO, the checklist. |
| `docs/COVERS.md` | Covers are rendered from frontmatter. Read before §4. |
| `docs/AI_RESEARCH_COVERS.md` | Every AI Research cover is a curated `research` scene. |
| `scripts/research-covers.mjs` | The renderer you will edit. Read all five scenes. |
| `src/blog/posts/agents-that-do-real-work-a-pragmatic-multi-agent-design.mdx` | A real AI Research post. Copy its shape, not mine. |
| `src/blog/posts/grounded-exam-generation-with-rag-retrieval-and-evaluation.mdx` | Closest subject. Read it so you do not repeat it. |
| `src/blog/components/mdx.tsx` | The only components that exist. **Never invent one.** |

Then `npm install`, and confirm the baseline is green before you change anything:
`npm run lint:blog` and `npm run lint:slop`.

---

### 1. The rule that governs everything: this is my post, in my words

`docs/VOICE.md` says:

> **Posts are made from Gul's own words.** He talks a post through (voice note,
> call, dictation); an agent cuts, orders and formats that transcript. Agents may
> write headings, captions, table labels, link text, and short joins between his
> sentences, roughly one sentence in eight at most. **Agents do not write sections.**

So your job is **not** to draft the post. It is to build it from what I give you.

**Start by asking me for the material.** Do not write a prose paragraph until you
have it. Ask for:

1. A **voice note or transcript** of me explaining why I built Scry, what it
   catches, and what it cost me. Five minutes is enough to build from. If I give
   you nothing, ask again. **Do not invent experiences, numbers, quotes, clients
   or failures.**
2. The **one idea**: the sentence that completes *"After reading this, the reader
   will be able to…"*. If it takes two sentences, it is two posts and we pick one.
3. Which **first-hand artefacts** from §4 I want in it.

If I have no voice note for a section, that section gets **shorter**, not filled
in with generic prose. Nine hundred words of mine beat two thousand of yours.

Your permitted writing: headings (as the question the section answers), `TLDR`,
captions, alt text, table headers, link text, and short joins between my
sentences. Nothing else.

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

**Careful with the shape of that sentence.** It is a "not X, it is Y" pattern, and
`docs/VOICE.md` bans that in prose. Use it as the epigraph or a heading if it earns
it; in the body, state Y.

Sources of truth in the Scry repo, in priority order:

- `SKILL.md` — 9 stages, 7 statuses, the four-key sort, the output contract, the
  honest limits. **The post's spine.**
- `references/evidence-base.md` — every rule labelled SOURCED / CRAFT / UNSOURCED.
  The research section comes from here.
- `references/verification-protocol.md`, `source-hierarchy.md`, `open-ended.md`
- `eval/README.md`, `eval/FIRST-RUN.md` — measured numbers and the partial annotation
- `README.md` — install routes, badges, limitations

---

### 3. Frontmatter — this exact shape

Matches `agents-that-do-real-work….mdx`. **`date` is `2026-12-13`**, today in
Karachi time. Do not backdate, do not schedule it for later.

```yaml
---
title: "Scry: every claim gets a status before it reaches you"   # 30-65 chars
seoTitle: "<optional, may differ; ≤ 70 chars>"
description: "<70-160 chars, unique, a promise the post keeps>"
date: 2026-12-13
category: AI Research
cover:
  style: "research"
  scene: "verification"
  hookLines: ["Resolves. Supports nothing.", "So it is not verified."]
  hook: "Resolves. Supports nothing. So it is not verified."
  alt: "<80-160 chars: describe what is on the image and repeat its words>"
tags: [llm, evaluation, citations, abstention]   # 1-8, lowercase, reuse existing first
art: network
level: Advanced
references: [ … ]            # every one cited in the body with <Cite id="…" />
faq: [ { q: "…", a: "…" } ]  # 2-4 real questions, each answered in 1-3 sentences
---
```

The title above is a starting point. If the voice note gives you a better one,
take it, but keep it 30-65 characters, specific, keyword early, no clickbait.

Linter-enforced rules, so do not fight them:

- Description 70-160 chars. Title ≤ 70, aim 30-65.
- **Exactly one `h1`** — the title. Never `#` in the body; start at `##`. No
  skipped heading levels.
- **Every reference cited, every `<Cite>` has a reference.** Add `doi:` when the
  work has one. **Never invent a DOI.**
- **The file name is the URL slug**: the full visible title, lowercase,
  apostrophes dropped, runs of non-alphanumerics to hyphens. For the title above
  that is `scry-every-claim-gets-a-status-before-it-reaches-you.mdx`.
- Typographic quotes (’ “ ”). **No em dashes in prose.**

---

### 4. The cover and the images

#### 4a. Add the `verification` research scene (decided, not optional)

AI Research covers are rendered from the `cover:` block. The five existing scenes
(`workflow`, `grounding`, `parsing`, `regression`, `grading`) are each a curated
composition with its own captions and evidence provenance, and
`docs/AI_RESEARCH_COVERS.md` says plainly: **do not reuse a scene for unrelated
content.** Scry is verification and gating. None of those five is that.

`research-covers.mjs` explicitly allows scenes with **no source artwork**:
`researchArtworkFile()` returns `null` for a scene not listed in `RESEARCH_ART`,
and the renderer only demands a photo when one is declared. `regression` and
`grading` are the proof: both are pure vector, no photograph. Follow them.

**What to build.** A triage card. The cover's one job is to state, in under a
second and at thumbnail size, the exact failure the post is about: the citation
resolves and supports nothing.

Suggested design, matching the visual language of `regression`:

- Light ground (`LIGHT`), footer via `footer(false)`, kicker at `y=91` reading
  `AI Research / Claim verification`.
- Left side: `heading(c, 245, 72)` with the two `hookLines`.
- Left, lower (`y≈430-470`, fill `#5e506f`, 22px, same rhythm as `workflow`):
  `'The source opens.'` / `'The passage says something else.'`
- Right side, a card in the `regression` idiom (drop-shadow path, white `rect`,
  `#d5d4e1` stroke, `rule()` separators), roughly `x=662..1117`, `y=121..492:
  - Title: `Claim`
  - Row 1: `Notion Labs is a private company` — a `passMark(x, y, true)` and the
    label `source resolves` on the right column
  - Row 2: `quoted span supports it` — a `passMark(x, y, false)` and the label
    `passage does not`
  - A rule, then a status chip: `not verified`
- Wrap the card in `<g data-evidence="…">` with a **true** provenance string, the
  way `regression` uses `data-evidence="offline-fictional-fixture"`.

**The evidence rule is absolute: everything on the cover must be true and must
appear in the post.** If a row cannot be justified by a real example in the post,
change the row, not the rule. Do not put a benchmark number, a pass rate, or
anything implying a quality result on this cover. `90/90 calls` is true but it
reads as a score, and **there is no score** (§6).

**Mechanics.** Add `'verification'` to `RESEARCH_SCENES`, add the
`verification(c, image)` function to `SCENES`, and keep the existing signature and
early-return style. `blog.mjs` imports `RESEARCH_SCENES` from this file, so no
second list needs editing. Then:

```bash
npm run covers        # renders public/covers/<slug>.webp, -640.webp, manifest.json
npm run test:covers   # artwork, dimensions, evidence, social rendering
```

**Look at the rendered cover at full size before you commit it**, and look at it at
350px wide, because that is the size people decide at. Commit
`public/covers/*` and `manifest.json`. `_sheet.webp` is git-ignored.

If `test:covers` rejects the new scene and you cannot fix it, **stop and tell me**.
Do not silently fall back to reusing `regression`.

#### 4b. Images inside the post

Use `<Figure>` with absolute URLs from the public Scry repo:

```
https://raw.githubusercontent.com/imgul/scry/main/assets/<file>
```

| File | What it shows | Where |
|---|---|---|
| `terminal-problem.png` | a claim with a citation that does not support it | open with the failure |
| `terminal-solved.png` | the same claim, statused, with the quoted span | the worked example |
| `demo-sorting.gif` | output sorted by evidence strength | after the terminal pair |
| `two-registers.png` | sorted spine vs unsorted map | the output contract |

All exist on `main`. **Still check each returns `200` before you ship it.** Real
alt text on every one, plus a caption saying where it came from.

Code: real, copy-pasteable commands only, `title=` where the block has a file name,
lines under ~80 characters, real text never a screenshot.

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
file states that **most of the rules are CRAFT**. Do not present craft as science.

Use these anchors. **Do not upgrade any of them**, and use no number that is not in
the files listed in §2.

**The problem is real, and measured in the published record:**

- *The Lancet*, 9 May 2026 (Topaz, Roguin, Gupta, Zhang & Peltonen), auditing
  ~2.5 million biomedical papers: **4,046 confirmed fabricated citations**, rising
  from one paper in 2,828 (2023) to one in 458 (2025) to one in 277 in early 2026.
- The part that matters: **the audit counted only references to non-existent
  works.** It explicitly did not capture real citations supporting claims they do
  not make. **The measured rate is a floor**, and the failure Scry targets is the
  part the audit could not see.
- *Mata v. Avianca*, 678 F. Supp. 3d 443 (S.D.N.Y. 2023): six non-existent judicial
  opinions, $5,000 Rule 11 sanction.
- A cross-model audit of 10 deployed LLMs, **69,557 citation instances** checked
  against CrossRef, OpenAlex and Semantic Scholar: fabrication spans
  **11.4%–56.8%**. The finding worth quoting is not the range — it is that *"no
  model spontaneously generates citations when unprompted."* Fabrication is
  prompt-induced. Call the range a dated snapshot.

**The measurements that shaped the design:**

- **FActScore** (Min et al., EMNLP 2023): one binary judgement per atomic claim
  beats a graded verdict, because a partial label hides which part was supported.
  Limit: Wikipedia biographies, an unusually clean domain; the authors say so.
- **ALCE**: citation recall **collapsed from 73.6% to 26.7%** when retrieval was
  added. The passages were real documents. Automatic precision agreement with
  humans was only **κ = 0.525**, against κ = 0.698 for recall — **the weaker
  measurement is the one everyone reports.**
- **AbstentionBench** (Kirichenko, Ibrahim, Chaudhuri & Bell, 2025): reasoning
  fine-tuning **degrades abstention by 24% on average** across models and domains.
  The same paper finds a well-crafted system prompt *can* boost abstention in
  practice, which is why an eval needs a **prompt-only control arm** and not just a
  bare baseline. (The Scry eval has one.) **Do not attach 24% to a single model.**
- **DeepResearch Bench**: a FACT framework pairing statements with URLs and judging
  whether the cited page supports the statement, reporting citation accuracy
  (precision) beside average effective citations (volume), because accuracy and
  volume move in opposite directions. **Its percentages move between leaderboard
  versions — quote the shape of the trade-off, never a number.**
- **GRADE**, the clinical framework: certainty is assessed **per outcome**, four
  levels, **no half steps**. That is the reason for seven statuses and no eighth.
  A scale you can slide along is a scale you can fudge.

**What the project has not read. Its own short section, in the post:**

| Not verified | Why it matters |
|---|---|
| Wineburg & McGrew's lateral-reading work | Closest literature to the method. **No finding is claimed.** "This is what fact-checkers do" is currently unsourced. |
| Heuer's ACH, and Dhami et al.'s critique of its experimental support | Plausible ancestor of the `conflicted` status. Neither read. The critique matters as much as the technique. |
| Calibration and the Good Judgment Project | Bears on whether statuses should carry probabilities. Scry uses statuses instead, **and that choice is not yet justified by evidence.** |
| Independence research in bibliometrics and systematic review | The independence test in `source-hierarchy.md` is a practitioner heuristic. |
| RAG faithfulness beyond those three benchmarks | Three benchmarks is not a literature review. |
| **Whether statuses improve reader decisions at all** | **The most important open task.** It is the skill's central claim and it is untested. |

Worth a paragraph, because it is unusual: `evidence-base.md` records the
**verification depth** of each entry — **Abstract** (read the abstract), **Section**
(read the results), **Replicated** (two independent renderings agree). A rule
resting on an abstract is weaker than one that has been replicated, and the file
says which is which.

---

### 6. What I measured, and what I refuse to claim

From `eval/README.md`, the run of 2026-12-12. **Tokens approximated at 3.5
chars/token — say so.**

| arm | total chars | mean/item | max |
|---|---:|---:|---:|
| baseline | 52,163 | 1,739 | 4,627 |
| prompt-only | 54,883 | 1,829 | 5,551 |
| **scry** | **140,088** | **4,670** | 10,840 |

- Output is **2.69×** baseline, **2.55×** prompt-only.
- Total is far worse: `SKILL.md` (~11k chars) is re-sent on every scry call —
  30 × ~11k ≈ **95k tokens of input** before a word is generated. Total ≈ **8.9×**
  (~135,300 vs ~15,200 tokens).
- By category, scry/baseline: answerable **3.7×**, adversarial 2.7×, unanswerable
  **2.2×**. The lowest multiplier is on the set where the right answer is to
  refuse. **That is an observation, not a result.** Say it that way.
- The README says verification "roughly doubles the work". Measured, it is **~8.9×
  total tokens.** **Do not pick the flattering one.** State the measured number,
  then explain that "doubles" refers to effort per output, not to billed tokens
  including the skill text. The repo already says *"anyone quoting 2.7× is quoting
  the flattering half"* — use that sentence.

**A timezone trap.** The run's manifest is `20261212T194226Z`: 19:42 UTC on 12
December, which is **00:42 on 13 December in Islamabad**. So the run happened
"last night", and the post is dated 13 December. **Do not write "yesterday" and do
not write "on 12 December" without saying UTC.** Give the exact UTC timestamp once
and let it stand.

**The story worth a section.** In the partial annotation, a scry run produced a
`confirmed` row citing *"SEC EDGAR search: Notion Labs, Inc.", retrieved March
2025* — from an arm with **no tools, no browser and no clock.** The quote column
was a description of an absence. The run found a defect in the skill, and the skill
changed the same day: Stage 5 now carries a no-tools gate.

Tell that story. It is the most credible thing in the post, because the tool's own
eval caught the tool. Then say the rest: the notes author also got a claim wrong —
said three outputs were truncated when the cause was a `head -400` pipe — and
**retracted it in the file rather than editing it away.** A project that retracts
its own claims in public is the argument for the project.

---

### 7. Structure

`docs/BLOG_GUIDELINES.md`: 800-2,000 words, answer first, `##` then `###`, 2-4
sentences per paragraph, `<Takeaways>` at the end. A long post needs more sections,
not longer ones.

Suggested spine, change it if the material says otherwise:

1. `<TLDR>` — 2-3 sentences, the answer, quotable on its own.
2. **Open with the failure**, not the tool. One real, checkable example.
3. **Why "add a citation" does not fix it.** Retrieval returns a document; it does
   not return a supporting span.
4. **The invariant**: no claim reaches the user without a status. Then the seven
   statuses as a table. Give this room.
5. **The nine stages and the two gates** (`Flow`), and why gates beat guidelines.
6. **The worked example** — terminal pair, the GIF, the output contract.
7. **The research** — §5, including the not-verified table.
8. **What I measured and refuse to claim** — §6.
9. **Honest limits** — §8.
10. **Where to get it** — install, both links, what a contribution looks like.
11. `<Takeaways>` (3-5, actionable today). `faq` and `<References />` render
    themselves from frontmatter. **Do not hand-write those two.**

Components available: `TLDR`, `Abstract`, `Takeaways`, `Figure`, `Callout`,
`PullQuote`, `Stats`/`Stat`, `Timeline`/`Event`, `Decision`, `ProsCons`,
`Steps`/`Step`, `Tabs`/`Tab`, `FileTree`, `Kbd`, `Cite`, `References`, `BarChart`,
`Flow`, `Sidenote`, `Term`, `Details`, `LinkCard`, `PostLink`, `Faq`, `YouTube`,
`Update`. Check `mdx.tsx` for props. **Never invent a component or a prop.**

---

### 8. Hard constraints — violating any of these makes the post unpublishable

1. **Never claim Scry eliminates hallucination.** It makes unsupported claims
   *visible*. Not "removes", "prevents", "solves", "stops".
2. **The eval is run but NOT scored.** 90 calls, `gemini-3.8-flash`, 2026-12-12,
   zero failures. But six of thirty items were read by **one** annotator, and
   **that annotator wrote the skill.** No score exists. Do not present any number
   as a result, benchmark, or evidence that Scry beats anything. Cost is
   **measured**; quality is **unmeasured**.
3. **No comparison to any other tool.** Do not name scite.ai, Perplexity, Elicit,
   Consensus or anything else and rank Scry against it. An earlier draft of the
   annotation did exactly this and it was an error.
4. **Do not present the open research tasks as done.** They belong in the
   not-verified table, not the foundation section.
5. **No API key, token or credential anywhere.**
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
LINK_PREVIEWS=off npm run build                    # must end "seo: … 0 errors"
npm run lint:blog                                  # no new warnings
npm run lint:slop -- src/blog/posts/<slug>.mdx     # must be >= 95
npm run covers && npm run test:covers              # then LOOK at the cover
```

Then check by hand:

- [ ] `dist/og/<slug>.png` exists and looks right; `dist/blog/<slug>.pdf` exists.
- [ ] The cover reads at 350px wide and every word on it appears in the post.
- [ ] Every external link resolves; the four `raw.githubusercontent.com` URLs
      return `200`.
- [ ] Every number appears in `eval/README.md` or `references/evidence-base.md`
      **and carries its limit.** If a number is in neither file, **do not use it**,
      even if it is correct.
- [ ] Grep the draft for banned framings: `eliminat`, `prevent`, `solves`,
      `validated`, `benchmark`, `proven`, `production-ready`, `seamless`,
      `leverage`, `landscape`, `delve`, `game-changer`. Every hit is gone or is
      inside a sentence that explicitly denies it.
- [ ] No em dashes in prose. Typographic quotes throughout.
- [ ] Read it aloud once. If a sentence sounds like a press release, it is mine to
      cut, not yours to rewrite.

**Do not publish and do not push to `main`.** Leave the file and the cover in your
branch, and show me the draft.

### 10. What to hand back

1. The `.mdx` path, the slug, and the rendered cover (`public/covers/<slug>.webp`).
2. `lint:blog`, `lint:slop`, `test:covers` and build output.
3. A list of **everything you could not verify**, and anything you left out because
   the evidence was not there.
4. A list of **every sentence you wrote** that is not a heading, caption, label or
   link text, so I can check you stayed inside the one-in-eight budget.
5. The diff to `scripts/research-covers.mjs`, described in two lines.

If the honest version of a section is less impressive than the exciting one,
**write the honest version.** That is the entire point of the tool.

END OF PROMPT

---

## Notes for me (Gul) — not part of the prompt

### Both decisions are locked in

- **`date: 2026-12-13`.** It is already 03:43 on 13 December in Islamabad (22:43
  UTC on the 12th). Merging today publishes it; the file is not scheduled.
- **A new `verification` scene**, specified in §4a rather than left as a choice.

### Why a new scene is safe to ask for

I read `scripts/research-covers.mjs`. A scene needs source artwork **only if** it
is listed in `RESEARCH_ART`. `researchArtworkFile()` returns `null` otherwise, and
the renderer checks `if (researchArtworkFile(c) && !image)`. `regression` and
`grading` are both pure-vector with no photograph, so a `verification` card scene
follows an established pattern rather than inventing one.

`blog.mjs` imports `RESEARCH_SCENES` from `research-covers.mjs`, so the scene list
is defined once. Adding it in one file is enough.

### The timezone trap I put in the brief

The eval manifest is `20261212T194226Z`. That is **00:42 on 13 December** in
Islamabad. A post dated 13 December describing "yesterday's run" would be wrong by
a day, and a post saying "on 12 December" without the timezone is ambiguous. The
brief makes the agent state the UTC timestamp once and stop there.

### What I could not decide for you

- **The title.** I put `"Scry: every claim gets a status before it reaches you"`
  (55 chars) in the frontmatter as a starting point. If your voice note suggests
  better, take it. Do not let it drift past 65.
- **The `hookLines`.** I drafted `"Resolves. Supports nothing."` /
  `"So it is not verified."` Those are cover copy, not body prose, so they are
  allowed to be that compressed. Change them if they read wrong at thumbnail size.

### Verified before writing this

- `scripts/research-covers.mjs` read in full: `RESEARCH_SCENES`,
  `RESEARCH_ART`, `researchArtworkFile`, all five `SCENES`, and the validation in
  `researchSvg` (1-3 `hookLines`, artwork required only when declared).
- `scripts/blog.mjs` imports the scene list; `COVER_STYLES` includes `research`.
- `research-covers.mjs` header comment says scenes are deterministic typography and
  evidence, "never product screenshots", which is why the cover specifies a
  triage card rather than a mock of Scry's output.
- All 30 component names checked against `src/blog/components/mdx.tsx`.
- 29 figures traced to `eval/README.md`, `eval/FIRST-RUN.md`,
  `references/evidence-base.md` or `references/verification-protocol.md`.

### Still not verified

- I have not run `npm run build`, `npm run covers` or `npm run test:covers` against
  the portfolio, only read their contracts. The brief tells the agent to run them,
  and to **stop and tell you** if `test:covers` rejects the new scene rather than
  silently reusing `regression`.
- Whether the `verification` scene's composition actually looks good is a visual
  judgement I cannot make from here.
