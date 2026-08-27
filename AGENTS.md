# Kstack agent guide

Kstack is a portable Agent Plugins package of focused engineering skills. Treat
skills as executable engineering policy, not as general-purpose essays.

## Repository layout

- `plugin.json` defines the single Kstack plugin package.
- `skills/<skill-name>/SKILL.md` defines an independently loadable skill.
- `skills/<skill-name>/references/` contains progressively loaded material.
- `skills/<skill-name>/SOURCE.json` records provenance when content is vendored.
- `tests/` contains package and skill contract tests.

Do not add a nested plugin manifest or nested Git repository. New engineering
capabilities belong under the root `skills/` directory.

## Working rules

1. Inspect the repository and relevant tool configuration before making claims.
2. Preserve public APIs and behavior unless the user approves a change.
3. Run the narrowest relevant checks before and after implementation.
4. Prefer measurable workflows with explicit stopping conditions.
5. Keep a skill focused. Move extensive material into `references/` and link to
   it progressively.
6. Preserve licenses, attribution, source revisions, and hashes for vendored
   material.
7. Do not add hooks, MCP servers, commands, or runtime dependencies when a
   static skill is sufficient.

## Adding or changing a skill

- Use lowercase kebab-case for the directory and frontmatter `name`.
- Start `SKILL.md` with YAML frontmatter containing `name` and `description`.
- Make the description state concrete trigger conditions and exclusions.
- Define prerequisites, workflow, verification, stopping conditions, and a
  compact output contract.
- Prefer project configuration over hard-coded universal thresholds.
- Name tools as preferred options and provide a fallback when they are absent.
- Add or update contract tests for every new skill.
- Run `python3 -m unittest discover -s tests -v` from the repository root.

## Quality bar

A skill should change agent behavior in a testable way. It should tell an agent
when to activate, what evidence to collect, what action to take, how to verify
it, and when to stop. Avoid encoding taste as fact, duplicating formatter or
linter documentation, or optimizing only for shorter model context.
