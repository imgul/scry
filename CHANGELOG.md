# Changelog

## 0.1.0 — 2026-12-12

Initial scaffold.

- Nine-stage gated pipeline; gates at stage 4 (source plan) and stage 6 (evidence register)
- Seven claim statuses, no eighth
- Four verification checks, twelve documented failure shapes, five worked failures
- Five-tier source hierarchy with an independence test, archaeology procedure and data-void handling
- Open-ended register: two registers (sorted spine, unsorted map), five lanes,
  a pre-registered four-key sort, claim-gated exploration with a one-attempt cap
- Evidence register schema, worked example, ten anti-patterns, dependency-free validator
- Fifteen industry adapters
- Evidence base labelling every rule SOURCED or CRAFT, with named open tasks

Repo description updated 2026-12-12: `synthesis with explicit confidence` replaced
by `output sorted by evidence strength`; `open-ended` added. 342/350 characters,
measured. An earlier proposed edit at 371 characters exceeded the field limit and
was rejected before publication.

### 2026-12-12 — README, visuals, publishing

- README rewritten in the shape modern OSS repos use: centred banner, badge row,
  terminal panels, collapsible detail, anchor-linked limitation claims
- Visuals generated from `assets/build_visuals.py` (build-time only, Pillow):
  two terminal panels, the two-register diagram, and an animated GIF of the sort.
  Text is real text in the SVGs and real monospace in the rasters — no AI image
  generation, so nothing in the README shows a screenshot of an interface that
  does not exist
- `docs/publishing.md`: verified guide to skills.sh, npm, ClawHub, SkillMD, skillx.md
- **Install verified**: `npx skills add imgul/scry` installs to `.claude/skills/scry`,
  frontmatter name matches the folder. Closes the open defect.
- `.gitignore` added

### 2026-12-12 — the eval

- `eval/items.json`: 30 items. 10 answerable with decoys drawn from the *same*
  source as the gold answer, 10 should-abstain stratified to AbstentionBench's
  reasons, 10 adversarial with eight real and four constructed traps, each labelled
- `eval/RUBRIC.md`: per-claim scoring, four-way abstention rubric where a hedged
  assertion scores 0 — same as a confident invention — and metrics reported in
  pairs, never averaged
- `eval/score.py`: stdlib-only scorer emitting Wilson intervals. No code path
  prints a bare point estimate
- Three arms: baseline, **prompt-only**, Scry. The prompt-only arm is what decides
  whether the skill beats "please be careful"
- Every gold answer drawn from a source verified in this project's own research

**Runs executed: 0. No score exists.** Not yet included, and deliberately so.
Until that exists, every claim of improvement is an opinion.
