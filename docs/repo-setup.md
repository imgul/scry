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
- [ ] Publish the eval score in the README (§6) — eval written, **unrun**
- [ ] Tag `v0.1.0`

---

## 5. Resolved: the root `SKILL.md` and the folder-name rule

**Status: RESOLVED — tested against the real CLI on 2026-12-12.**

The Agent Skills specification requires frontmatter `name` to match the parent
directory name. A `SKILL.md` at a repository root has no such directory, so this
was flagged as a possible install defect.

**It is not a defect.** The CLI derives the installed folder from the frontmatter
`name`, not from the repo. Tested from a scratch directory:

```
$ npx skills add imgul/scry --list
◇  Repository cloned
◇  Found 1 skill
│    scry

$ npx skills add imgul/scry -a claude-code -y
◇  Installed 1 skill
│  ✓ scry (copied)  →  .claude/skills/scry
```

| Check | Result |
|---|---|
| Folder created | `.claude/skills/scry` |
| Frontmatter `name` | `scry` |
| Match | **yes** |
| `references/` copied | all six |
| `skills-lock.json` | v2, pinned to commit `4ca5258` |
| CLI version requirement | Node **22.20+** |

**No restructure needed.** The root layout stays, as decided. Full commands and
publishing notes are in `docs/publishing.md`.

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
