# Publishing Scry

How to get Scry in front of people, for free, as OSS. **Every command here was
either run against this repo or read from the platform's own documentation on
2026-12-12.** Anything not run is labelled.

---

## The short version

**You do not submit to skills.sh. It has no submission form.** Distribution for
Agent Skills works like this:

1. A public GitHub repo with a valid `SKILL.md` is **immediately installable** —
   `npx skills add imgul/scry`. No registry, no review, no account.
2. `skills.sh` is a **directory and leaderboard**, not a gate. Entries appear
   **automatically from install telemetry** when people run the CLI with telemetry
   on. There is no publish command.
3. npm is for a **CLI or package**, not for shipping the skill. The skill itself
   needs no npm presence.
4. The other registries (ClawHub, SkillMD, skillx, SkillsMD) are **opt-in**, and
   each has its own gate.

**So the launch is: push a good repo, put the install command where people look,
and let installs index you.** Everything else is a marginal channel.

---

## Verified: install works today

Run against the real repo on 2026-12-12, from a scratch directory:

```
$ npx skills add imgul/scry --list
◇  Source: https://github.com/imgul/scry.git
◇  Repository cloned
◇  Found 1 skill
│    scry
│      Claim-level source verification and open-ended deep research. Use when…
└  Use --skill <name> to install specific skills
```

```
$ npx skills add imgul/scry -a claude-code -y
◇  Installed 1 skill
│  ✓ scry (copied)
│    → ~/…/.claude/skills/scry
```

Then, on the installed copy:

| Check | Result |
|---|---|
| Frontmatter `name` | `scry` |
| Parent folder | `scry` |
| Do they match | **yes** |
| `references/` copied | all six files |
| `skills-lock.json` written | yes, v2 format, pinned to commit `4ca5258` |

**This closes the open defect in `docs/repo-setup.md` §5.** A root `SKILL.md` resolves
correctly — the CLI derives the folder name from the frontmatter `name`, not from
the repo. No `skills/scry/` restructure is needed. The concern was reasonable and
the test settled it.

> **Node version:** the CLI needs **Node 22.20 or newer**. On older versions it
> fails inside the CLI, not in your skill. This is the most likely support question
> you will get.

---

## 1. skills.sh — do nothing

**What it is:** Vercel's Agent Skills directory and leaderboard. Its CLI, indexing
pipeline and site are open source. It serves ~20 agent clients, including Claude
Code, Cursor, Codex, Gemini, Copilot, Windsurf, Cline, AMP, OpenCode, Goose and Zed.

**How to get listed:** you can't, directly. From Vercel's own documentation and the
maintainers on `vercel-labs/skills` issue #880: entries are added when someone
installs your skill with telemetry enabled. There is no submission form, no review,
no `publish` subcommand.

**What you *can* do:**

- Push the repo. It is installable the moment it is public. **Done.**
- Put `npx skills add imgul/scry` in the README above the fold. **Done.**
- Take the telemetry default — it is **opt-out** (`DISABLE_TELEMETRY=1` disables
  it). CI installs are excluded. Counts are cache-noisy and lag.
- Claim your vendor org page when one is offered.
- Check indexing later:

```bash
npx skills find scry
```

**Honest expectation:** the directory is a scoreboard, not a channel. People arrive
from your README, your launch post, and search — not from browsing skills.sh. The
top of that leaderboard has millions of installs because the skills are bundled into
tooling people already run. A research-verification skill will not get there, and
optimising for it would be a mistake for this project.

> **Not verified:** whether `imgul/scry` is indexed on skills.sh *right now*. The
> sandbox can only reach GitHub, npm and PyPI, so skills.sh could not be queried
> directly. The install above ran with telemetry on, which is what triggers
> indexing — but propagation lag is undocumented and unmeasured here.

---

## 2. npm — only if you ship a CLI

**The skill does not need npm.** `npx skills add` fetches from GitHub. Publishing a
package that contains nothing but a `SKILL.md` adds a maintenance burden and a
supply-chain surface for no install benefit.

**Publish to npm only if** you later ship a command-line tool — for example
something that validates registers in CI, or a local verification runner. That is
the only justification.

**Name rule, verified 2026-12-12:**

| Name | npm |
|---|---|
| `scry` | **TAKEN** (HTTP 200) |
| `scry-skill` | free (404) |
| `scry-cli` | free (404) |

Use **`scry-skill`**. Never `scry` — the obvious name is the taken one, and the
failure mode is a typosquat sitting where your users expect you.

**If and when you do have a CLI:**

```bash
npm login                      # requires 2FA per npm policy
npm pkg set name=scry-skill version=0.1.0 license=MIT
npm pkg set bin.scry-skill=./bin/cli.js
npm pkg set repository.url=git+https://github.com/imgul/scry.git
npm pkg set files[0]=bin files[1]=scripts
npm publish --dry-run          # ALWAYS first — shows exactly what ships
npm publish --access public
```

Publish from a clean checkout, not from a working tree with untracked files.
`npm publish --dry-run` lists every file that would be uploaded; read it. The
common accident is shipping a `.env`, a test fixture, or the whole repo.

**Do not** add a `postinstall` script. Scry's posture is no install-time execution
and no network calls, and a postinstall would break exactly the trust claim the
README makes.

---

## 3. ClawHub — the one real opt-in registry

**What it is:** the public skill registry for OpenClaw. Unlike skills.sh it does
**not** crawl GitHub — every listing is published by its author. Entries are
identified by `ownerHandle/slug`. It runs automated security checks on upload.

**Gate:** anyone can upload, but publishing requires a GitHub account old enough to
pass the upload gate.

```bash
npm i -g clawhub
clawhub login                        # GitHub flow; headless: clawhub login --token clh_…
clawhub whoami

# always dry-run first
clawhub skill publish ./pub/scry --slug scry --name "scry" --dry-run

clawhub skill publish ./pub/scry \
  --slug scry \
  --name "scry" \
  --changelog "0.1.0 — nine stages, seven statuses, open-ended register"

clawhub inspect @imgul/scry
```

ClawHub expects **`SKILL.md` at the root of the folder you publish**, plus optional
`scripts/`, `references/`, `templates/`, `examples/`. Scry matches. New skills start
at `1.0.0`; later publishes bump the patch automatically.

**ClawHub honesty rules.** Declare what the skill needs in frontmatter metadata
(`metadata.openclaw.requires`) so the scanner can check your claims against actual
behaviour. Scry requires **no env vars, no binaries, no network** — declare that,
because an empty requirement list is a verifiable claim and a good one.

**Do not** run `clawhub skill publish .` from the repo root. `@`-scoped names must
match the publishing owner. **`@imgul` is a placeholder in this document — use your
actual handle.**

> **Not verified:** that `./pub/scry` (see §7) passes ClawHub's security scan. The
> scan itself cannot be run from here.

---

## 4. SkillMD (skillmd.com) — lints, then publishes

The only registry that **lints before publishing**, which suits this project: it
rejects on lint errors rather than accepting anything.

```bash
npm i -g get-skill          # binary is also installed as `skillmd`
skillmd lint .              # 0–100 score, diagnostics, --fix for mechanical ones
skillmd scan .              # what would this skill do? scripts, network, secrets
skillmd login               # or set SKILLMD_TOKEN in CI
skillmd publish . --dry-run
skillmd publish .
```

Listing pages show capability flags — `docs-only`, `executes scripts`, `makes
network calls`, `reads secrets`. **Scry should come out as "executes scripts"
(one optional Python file) and nothing else.** That is a good flag to have, and it is
accurate: `scripts/new_evidence_register.py` is stdlib-only and makes no calls.

---

## 5. skillx.md — signed skills, transparency log

Different trust model: **the registry never hosts your skill.** You host a signed
`SKILL.md` on a domain you control; the registry records what was verified, when,
and under which key, in an append-only log.

Flow: host a signed `SKILL.md` on your domain → open a "Submit a skill" issue with
the URL → automation re-verifies the signature against your live URL, runs a content
scan, and opens a registry PR → merge = published.

**Requires a domain you own**, which is why `scry.md` and `getscry.com` matter. If
you register one, this is the channel that makes it pay off — a signed skill at a
domain you control is a stronger trust story than a listing anywhere else. It is
also the most work, and should wait until the eval exists.

---

## 6. Auto-crawled directories — free, no action

SkillsMP and similar pull `SKILL.md` files straight from public GitHub repos, one
record per file. Skills published to skills.sh or ClawHub commonly appear there via
their source repositories. **No submission, no action.** Some directories index
repos carrying an `agent-skills` topic — that is a reason to set topics
(`docs/repo-setup.md` §1).

Treat these as passive. Never pay to be listed in one.

---

## 7. Publishing a clean folder rather than the whole repo

The repo root is the right shape for `npx skills add` — verified above. But other
registries accept a folder, and **the repo root contains things the skill does not
need**: `README.md`, `PUBLISHING.md`, `GITHUB-SETUP.md`, `CHANGELOG.md`,
`LICENSE`, `.github/`, `assets/`.

You can publish the full root, or stage a lean copy. If you stage a copy, do it with
a script, not by hand, so it cannot drift:

```bash
mkdir -p pub/scry
cp -r SKILL.md references scripts LICENSE pub/scry/
# assets/ and the repo docs stay behind — they are for humans reading GitHub,
# not for the agent loading the skill
```

Add `pub/` to `.gitignore` if you do not want it tracked.

**Trade-off, stated honestly:** lean is faster to load and easier to review; the
full repo is what you already verified with `--list`, and re-verifying a staged copy
is one more step that can be forgotten. **If you stage a copy, run
`npx skills add ./pub/scry --list` before publishing it anywhere.** A staged copy
that was never tested is exactly the kind of unverified artefact this repo exists to
avoid.

---

## 8. Launch order

| # | Step | Cost | Blocked on |
|---|---|---|---|
| 1 | Public repo, install command in README | done | — |
| 2 | Set repositority topics | free | — |
| 3 | `npx skills add imgul/scry --list` from a clean machine | 1 min | — |
| 4 | Upload `assets/banner.svg` to Settings → Social preview | 1 min | — |
| 5 | Publish the eval score, update README | days | **the eval** |
| 6 | Tag `v0.1.0` and write release notes | 10 min | — |
| 7 | ClawHub publish | 10 min | GitHub account age |
| 8 | SkillMD lint + publish | 10 min | — |
| 9 | Announce with the score, not before | 1 hour | step 5 |
| 10 | skillx.md signed listing | hours | a domain you own |

**Step 5 gates step 9, and that is the important line in this table.** Announcing a
verification tool before it has a published verification score invites exactly the
scrutiny it would fail. The README currently says there is no score, which is
honest. Launching now means launching with that sentence in the product.

Publishing mechanics are cheap. The eval is what makes the announcement survivable.

---

## 9. What not to do

- **Do not submit to skills.sh.** There is no form. Anyone asking for a submission
  fee or a "listing review" is not skills.sh.
- **Do not publish to npm as `scry`.** Taken. `scry-skill`.
- **Do not claim a benchmark without publishing the method.** The benchmark
  literature this project relies on is explicit that accuracy and volume trade off;
  a headline number without its pair is the failure being sold as the fix.
- **Do not add install scripts.** No `postinstall`, no `prepare`, nothing that runs
  on `npm i`.
- **Do not buy installs, stars, or reviews.** Same reason.
- **Do not announce before the eval.** See §8.

---

## Status of every claim in this file

| Claim | Status |
|---|---|
| `npx skills add imgul/scry` discovers and installs the root `SKILL.md` | **CONFIRMED — run 2026-12-12** |
| Installed folder `scry` matches frontmatter `name: scry` | **CONFIRMED — inspected** |
| All six `references/` files copy across | **CONFIRMED — listed** |
| `skills-lock.json` v2 written, pinned to a commit | **CONFIRMED — read** |
| Node 22.20+ required by the CLI | **CONFIRMED — documented by Vercel; not run on an older Node here** |
| skills.sh has no submission flow; indexing is telemetry-driven | **CONFIRMED — Vercel KB, maintainer comment on `vercel-labs/skills#880`, independent write-ups agree** |
| Whether `imgul/scry` is indexed on skills.sh now | **NOT VERIFIED — sandbox cannot reach skills.sh** |
| npm: `scry` taken, `scry-skill`/`scry-cli` free | **CONFIRMED — registry queried 2026-12-12** |
| ClawHub is publish-only, not crawled; `SKILL.md` at folder root | **CONFIRMED — `openclaw/clawhub` docs** |
| SkillMD lints on publish and shows capability flags | **CONFIRMED — docs read** |
| skillx.md signs and does not host | **CONFIRMED — registry README** |
| Scry passes ClawHub's security scan | **NOT VERIFIED** |
| Lean staged folder matches what `--list` verified | **NOT VERIFIED — would need its own `--list` run** |
