# GitHub setup

Repo metadata, launch checklist and an availability audit recorded at the time of
each check. **Nothing in this file is a claim about the present** — availability
changes, so every entry carries its check date.

---

## 1. Repo

| Field | Value | Status |
|---|---|---|
| Name | `imgul/scry` | CONFIRMED — live |
| Default branch | `main` | CONFIRMED — live |
| Licence | MIT | CONFIRMED — `LICENSE` added 2026-12-12; GitHub detected `null` before that |
| Homepage | *(empty)* | CONFIRMED — empty; `scry.md` free as of 2026-12-12 |
| Description | §2 below | CONFIRMED — live |

### Topics (not yet set — all currently `null`)

```
agent-skills  source-verification  deep-research  citation-verification
fact-checking  research-agent  claude-code  codex  cursor  gemini-cli
llm  rag  faithfulness  evidence
```

Ten to twenty is the useful range. The first three do the ranking work.

---

## 2. Description

**Field limit: 350 characters. GitHub truncates in search results at roughly 120.**

### Current live description — verified 2026-12-12

> Claim-level source verification and deep research for AI agents. A gated research
> pipeline — scope, source plan, claim-level evidence register, synthesis with
> explicit confidence — so every claim is traced to a source, quoted, dated and
> audited. Refuses to present unverified claims as fact. Claude Code, Codex, Cursor,
> Gemini CLI.

**335 / 350 characters.** Verified by API read, 2026-12-12.

| Check | Result |
|---|---|
| Length within field limit | CONFIRMED — 335 of 350 |
| `source verification` position | char **13** |
| `deep research` position | char **37** |
| Both inside the ~120-char truncation window | CONFIRMED |

The first 120 characters read:

```
Claim-level source verification and deep research for AI agents. A gated
research pipeline — scope, source plan, claim
```

The two keyword terms sit at characters 13 and 37. Both survive truncation in
search results. **Do not reorder the opening.** Any edit that moves a keyword past
character 120 trades discoverability for prose.

### v0.2.0 description — applied 2026-12-12

The open-ended register is now a real capability, and it was not in the description.
The change is one phrase: `synthesis with explicit confidence` →
`output sorted by evidence strength`. Everything else is preserved.

> Claim-level source verification and open-ended deep research for AI agents. A
> gated research pipeline — scope, source plan, claim-level evidence register,
> output sorted by evidence strength — so every claim is traced to a source,
> quoted, dated and audited. Refuses to present unverified claims as fact. Claude
> Code, Codex, Cursor, Gemini CLI.

**342 / 350 characters** — measured, not estimated.

| Check | Result |
|---|---|
| Length within field limit | CONFIRMED — 342 of 350 |
| `source verification` position | char **13**, ends 31 — survives truncation |
| `open-ended` position | char **37**, ends 46 — survives truncation |
| `deep research` position | char **48**, ends 60 — survives truncation |
| First 120 characters unchanged in substance from v0.1.0 | CONFIRMED |

**Correction to the record.** An earlier draft of this section proposed a
description containing `output sorted by evidence strength against a pre-registered
key` and stated it was "~345 characters". It was **371 characters — 21 over the
field limit**, and the length had been estimated rather than counted. The phrase
`against a pre-registered key` was dropped to fit. This is exactly the failure
`references/verification-protocol.md` describes: a number that looked right and was
never measured. The count above was computed before publication, not after.

**Revert string** (the v0.1.0 description, 335 chars, if the 342 needs to be undone):

> Claim-level source verification and deep research for AI agents. A gated research
> pipeline — scope, source plan, claim-level evidence register, synthesis with
> explicit confidence — so every claim is traced to a source, quoted, dated and
> audited. Refuses to present unverified claims as fact. Claude Code, Codex, Cursor,
> Gemini CLI.

---

## 3. Availability audit — checked 2026-12-12

Referenced by the naming decision. **Recorded, not asserted as current.** Re-check
before relying on any line.

| Name | Channel | Result | Checked |
|---|---|---|---|
| `scry` | npm | **TAKEN** (HTTP 200) | 2026-12-12 |
| `scry-skill` | npm | free (HTTP 404) | 2026-12-12 |
| `scry-cli` | npm | free (HTTP 404) | 2026-12-12 |
| `scry.md` | domain | free | 2026-12-12 |
| `getscry.com` | domain | free | 2026-12-12 |
| `whetstone` | npm | **TAKEN** — existing agent skill | 2026-12-12 |

**Consequence, locked:** the npm package, if published at all, is `scry-skill`.
Never `scry`. The obvious name is the taken one.

`grit`, `strop`, `burr`, `bevel`, `hone` and `temper` were also taken on npm when
the name was chosen, which is why the sharpening family is closed.

---

## 4. Launch checklist

- [x] `SKILL.md` at repo root
- [x] MIT `LICENSE`
- [x] `README.md` with limitations section
- [x] `CHANGELOG.md`
- [x] Social preview asset — `assets/banner.svg`, 1280×640
- [ ] Upload `assets/banner.svg` to Settings → Social preview
- [ ] Set topics (§1)
- [ ] Set homepage
- [ ] **Test `npx skills add imgul/scry` against the real repo** — see §5
- [ ] Publish the eval score in the README (§6)
- [ ] Tag `v0.1.0`

---

## 5. Open defect: the root `SKILL.md` and the folder-name rule

**Status: NOT VERIFIED. This is a real risk, not a style question.**

The Agent Skills specification requires frontmatter `name` to match the **parent
directory name** — 1 to 64 characters, lowercase letters, digits and hyphens, no
leading, trailing or doubled hyphens. `npx skills add` writes one canonical copy to
`.agents/skills/<name>/` and symlinks it into agent folders.

A `SKILL.md` at a repository root therefore has no directory whose name matches
`scry`. Two possibilities:

1. The CLI derives the folder from the frontmatter `name` and the mismatch does not
   arise. **Install works, no change needed.**
2. The CLI derives the folder from the repo, or validates folder-against-name, and
   fails or produces an invalid skill. **Install breaks.**

**Which one it is has not been tested.** The decision on record is to keep the root
layout (it is what `npx skills add owner/repo` expects and what the project shape
requires), run the install against the real repo, and fix only what is observed.

**Test to run:**

```bash
# in a scratch directory, not the repo
mkdir -p /tmp/skilltest && cd /tmp/skilltest
npx skills add imgul/scry -y
ls -la .agents/skills/        # what folder name did it create?
cat .agents/skills/*/SKILL.md | head -5   # does name: match the folder?
npx skills-ref validate .agents/skills/scry 2>/dev/null || true
```

Record the result here with a date. If it fails, the fix is a `skills/scry/`
directory — which is a shape change and needs approval, not a unilateral fix.

---

## 6. What must not go in the README until it is true

The README currently says there is no published score, and says why. When the eval
exists, replace that bullet with the real numbers — **all of them**, including the
ones that are unflattering:

- faithfulness per claim
- citation precision and recall — **reported separately, never averaged**
- abstention quality on the should-abstain subset
- **and a coverage or response-rate figure**, because a precision-only score rewards
  a system that abstains on everything

A single composite number is not acceptable. A precision figure without its paired
volume figure is not acceptable. If Scry doubles cost, that number goes in too.

---

## 7. Notes on the record

- The v0.1.0 scaffold described in the project brief was **never pushed**. `main`
  held a 7-byte README until 2026-12-12. Everything in the repo now was written
  after that.
- Anything marked CONFIRMED in this file was checked against the live system on the
  date given. Anything marked NOT VERIFIED has not been run, and should not be
  cited as if it had.
