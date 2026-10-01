# kstack

Kstack is a portable Agent Plugins package of practical engineering skills for
coding agents. The repository has one plugin manifest and independently
loadable skills under `skills/`.

## Skills

- [`abstraction-design`](skills/abstraction-design/SKILL.md): decide when to
  keep repeated code, share a rule, create an abstraction, or split one.
- [`cyclomatic-complexity`](skills/cyclomatic-complexity/SKILL.md): measure and
  refactor branching hotspots while preserving behavior.
- [`kiss`](skills/kiss/SKILL.md): remove design complexity that current
  requirements do not need.
- [`rust-performance`](skills/rust-performance/SKILL.md): run measurement-first
  Rust performance investigations using The Rust Performance Book.
- [`yagni`](skills/yagni/SKILL.md): remove or defer work for unconfirmed future
  requirements.

The Rust Performance Book references are vendored under
`skills/rust-performance/references/`. Their revision and hashes are recorded
in [`SOURCE.json`](skills/rust-performance/SOURCE.json), and their original MIT
or Apache-2.0 licensing is included with that skill.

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
