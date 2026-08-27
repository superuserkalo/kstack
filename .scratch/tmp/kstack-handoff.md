# Kstack handoff

## Goal

Continue work on `/Users/kalo/kstack`, an Agent Plugins 1.0 repository for engineering skills. Keep the current skill set. Do not add the proposed component catalog, context adapters, router, or more engineering principles unless the user asks again.

## Current state

The root repository is one static plugin. See:

- `/Users/kalo/kstack/plugin.json`
- `/Users/kalo/kstack/AGENTS.md`
- `/Users/kalo/kstack/README.md`
- `/Users/kalo/kstack/tests/test_plugin.py`

Current skills:

- `/Users/kalo/kstack/skills/abstraction-design/SKILL.md`
- `/Users/kalo/kstack/skills/cyclomatic-complexity/SKILL.md`
- `/Users/kalo/kstack/skills/kiss/SKILL.md`
- `/Users/kalo/kstack/skills/rust-performance/SKILL.md`
- `/Users/kalo/kstack/skills/yagni/SKILL.md`

`rust-performance` includes its references, licenses, notice, and source provenance inside its skill directory. The former nested `rust-engineering-skills` plugin repository was removed after its packaged skill and legal files were migrated.

All repository files are currently untracked because this Git repository has no commits yet. Review `git status --short` before further work.

## Decisions

- Skill descriptions should state invocation conditions. The skill body should explain the workflow.
- Use distinct skills only for distinct invocation branches.
- YAGNI covers unconfirmed future requirements.
- KISS covers unnecessary design complexity in current work.
- Abstraction Design combines DRY, AHA, and Rule of Three because they share one abstraction-timing decision.
- Apply principles only when repository evidence supports them. Do not force object-oriented practices onto Go, Rust, functional code, or projects that use another programming model.
- Use plain, controlled English. The user requested ASD-STE100 style and removal of AI writing patterns.
- Kstack has no `CONTEXT.md`, so no project-specific glossary is available.
- The user found the proposed component-catalog architecture too complex for now. Preserve the current simple layout.

## Verification

The last verification passed:

```sh
python3 -m unittest discover -s tests -v
```

The suite currently has three contract tests. It validates the manifest, skill frontmatter and local links, and Rust reference provenance.

## Possible future work

Only raise these when the user asks:

- Narrow the broad `cyclomatic-complexity` invocation description so it does not overlap with KISS.
- Add invocation and outcome evaluations.
- Add more principles or engineering workflows.
- Revisit a component catalog after repeated content creates a real maintenance problem.

## Suggested skills

Call these skills for the next session when applicable:

- `writing-for-agents` when editing `AGENTS.md` or agent-facing documentation.
- `writing-great-skills` when creating or changing a skill.
- `unslop` for all prose edits.
- `wait-what` when the user asks for more context or simpler language.
- `cyclomatic-complexity` when refactoring code with branching.
