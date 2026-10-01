# kstack

Kstack is a portable Agent Plugins package of practical engineering skills for
coding agents. The repository has one plugin manifest and independently
loadable skills under `skills/`.

## Skills

- [`abstraction-design`](skills/abstraction-design/SKILL.md): decide when to
  keep repeated code, share a rule, create an abstraction, or split one.
- [`answer-first`](skills/answer-first/SKILL.md): answer questions and
  opinions before editing. Wait for a go signal.
- [`anti-ai-slop`](skills/anti-ai-slop/SKILL.md): cut named AI-design
  anti-patterns against named references.
- [`checkpoint-recap`](skills/checkpoint-recap/SKILL.md): fixed four-block
  status recap at decision checkpoints.
- [`concise-prose`](skills/concise-prose/SKILL.md): technical prose without
  emojis, fluff, or cheerful filler in replies and repo text.
- [`context-hygiene`](skills/context-hygiene/SKILL.md): keep permanent
  prompts and preloaded context minimal. Load on demand.
- [`cyclomatic-complexity`](skills/cyclomatic-complexity/SKILL.md): measure and
  refactor branching hotspots while preserving behavior.
- [`eu-ai-act`](skills/eu-ai-act/SKILL.md): classify AI features under the
  EU AI Act as amended in 2026 and build the required controls into code.
- [`explicit-git`](skills/explicit-git/SKILL.md): stage explicit paths, gate
  the commit on approval, and clean up merged branches.
- [`batch-ceremony`](skills/batch-ceremony/SKILL.md): keep cheap per-commit
  gates and batch heavy evidence onto one frozen candidate.
- [`fix-small-yes`](skills/fix-small-yes/SKILL.md): fast lane for small
  low-risk hygiene fixes without per-fix approval.
- [`generated-code`](skills/generated-code/SKILL.md): change the generator or
  its input, never hand-edit the output.
- [`harness-sweep`](skills/harness-sweep/SKILL.md): survey installed harness
  skill roots and instruction files before inventing a workflow.
- [`honest-scope`](skills/honest-scope/SKILL.md): estimate cost, time sinks,
  and the bought alternative before designing a large build.
- [`human-attribution`](skills/human-attribution/SKILL.md): keep commits and
  posts attributed to the human owner without agent trailers.
- [`kiss`](skills/kiss/SKILL.md): remove design complexity that current
  requirements do not need.
- [`lean-mvp`](skills/lean-mvp/SKILL.md): ship the smallest proving version
  with deferred work on record and compliance designed in.
- [`living-docs`](skills/living-docs/SKILL.md): update durable records with
  the code and keep task state out of them.
- [`merit-decisions`](skills/merit-decisions/SKILL.md): decide on technical
  fit from primary sources, not habit or familiarity.
- [`no-unasked-daemons`](skills/no-unasked-daemons/SKILL.md): start
  background processes only with approval and stop them on exit.
- [`observe-to-skill`](skills/observe-to-skill/SKILL.md): turn a liked
  chat interaction into a kstack skill and sync installs.
- [`option-freeze`](skills/option-freeze/SKILL.md): freeze an enumerated
  option set so later rounds only cut, rank, or merge.
- [`options-menu`](skills/options-menu/SKILL.md): enumerate build options
  with pros and cons before picking one.
- [`prose-questions`](skills/prose-questions/SKILL.md): ask open design
  questions in chat prose with the whole set up front.
- [`reference-first`](skills/reference-first/SKILL.md): check rival
  implementations before designing a solved problem.
- [`reference-synthesis`](skills/reference-synthesis/SKILL.md): fan out
  reads across rival repos and merge the winners.
- [`rust-performance`](skills/rust-performance/SKILL.md): run measurement-first
  Rust performance investigations using The Rust Performance Book.
- [`scope-gate`](skills/scope-gate/SKILL.md): block unasked adjacent edits
  during an in-flight task. Park extras for a separate go.
- [`scratch-discipline`](skills/scratch-discipline/SKILL.md): place
  throwaway, task, sandbox, and durable files in their assigned roots.
- [`secret-hygiene`](skills/secret-hygiene/SKILL.md): keep credentials and
  customer data out of logs, commits, and shared text.
- [`show-shape`](skills/show-shape/SKILL.md): router that draws a design
  already under discussion. Loads only the views that apply.
- [`stance-first`](skills/stance-first/SKILL.md): state agree or disagree
  before describing edits made in response to feedback.
- [`strict-types`](skills/strict-types/SKILL.md): type trust boundaries with
  validation and remove untyped escape hatches.
- [`sync-skill`](skills/sync-skill/SKILL.md): copy a kstack skill directory
  into harness skill roots (grok, claude, codex, and others).
- [`ticket-loop`](skills/ticket-loop/SKILL.md): claim one markdown ticket,
  complete a slice, append `## Result`, then pick the next.
- [`ui-references-first`](skills/ui-references-first/SKILL.md): ask for
  visual references before designing any surface.
- [`verify-before-done`](skills/verify-before-done/SKILL.md): prove changed
  behavior on the running system before claiming it works.
- [`yagni`](skills/yagni/SKILL.md): remove or defer work for unconfirmed future
  requirements.

The Rust Performance Book references are vendored under
`skills/rust-performance/references/`. Their revision and hashes are recorded
in [`SOURCE.json`](skills/rust-performance/SOURCE.json), and their original MIT
or Apache-2.0 licensing is included with that skill.

The EU AI Act text is bundled under `skills/eu-ai-act/references/` from the
Official Journal (Regulation (EU) 2024/1689 and amending Regulation (EU)
2026/1744). Sources and hashes are recorded in
[`SOURCE.json`](skills/eu-ai-act/SOURCE.json). See its
[`NOTICE.md`](skills/eu-ai-act/NOTICE.md) for reuse terms.

## Install

Install this repository with an Agent Plugins-compatible client. Clients that
support Agent Skills directly can copy one skill:

```sh
mkdir -p ~/.agents/skills
cp -R skills/<skill-name> ~/.agents/skills/
```

## Verify

```sh
python3 -m unittest discover -s tests -v
```
