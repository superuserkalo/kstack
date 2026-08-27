---
name: kiss
description: KISS design simplification for code that uses more concepts, layers, indirection, configuration, states, or dependencies than its current behavior needs. Use for explicit KISS reviews and broad simplification work. Use cyclomatic complexity analysis when branching is the measured problem.
---

# KISS

KISS means Keep It Simple. Select the design with the fewest concepts and
interactions that meets all current requirements.

## Define the required behavior

Read the request, tests, public API, configuration, and current call sites. List
the behavior and constraints that the implementation must preserve.

Include security, compatibility, data, migration, and operations requirements.
Do not remove a constraint only because it makes the design more complex.

This step is complete when each required behavior has a source and a check.

## Map the design

List the concepts that a maintainer must understand. Include:

- modules, classes, and important types.
- interfaces and their implementations.
- wrappers, adapters, factories, and registries.
- configuration options and feature flags.
- states and transitions.
- external dependencies and generated code.

For each concept, name the required behavior that it supports. Mark a concept as
unexplained when it has no direct link to a requirement.

This step is complete when each concept is linked to a requirement or marked as
unexplained.

## Find unnecessary complexity

Look for:

- a wrapper that only forwards calls.
- an interface with one implementation and no current replacement need.
- several layers that split one operation without isolating a clear rule.
- configuration for behavior that never varies.
- a factory or registry with one fixed choice.
- state that can be calculated from existing data.
- a dependency used for a small local operation.
- a short but obscure expression that hides the operation.

Count the work needed to understand and change the design. Line count alone is
not a measure of simplicity.

This step is complete when each candidate has a named cost and no required
behavior depends on its current form.

## Select the simpler design

Compare the current design with the proposed design. Use these questions:

1. Does the proposal preserve every required behavior?
2. Does it reduce the number of concepts or interactions?
3. Can a maintainer trace control and data flow more directly?
4. Does it keep important domain rules visible?
5. Does it avoid a new special case or hidden side effect?

Prefer familiar project patterns when they are already simple. A novel pattern
adds learning cost even when it uses fewer lines.

This step is complete when the proposal removes a named cost and preserves all
required behavior.

## Change and verify

Run the relevant tests before the change. Make the smallest useful change. Keep
public APIs, stored data, and visible behavior unchanged unless the user
approves a break.

Run the tests, linter, type checks, and build after the change. Search for callers
and configuration that refer to removed concepts. State any check that is not
available.

Report:

```text
Required behavior: <behavior and constraints>
Removed complexity: <concepts or interactions>
Retained complexity: <necessary concepts and reasons>
Behavior verified: <commands and results>
```

Stop when each remaining concept supports a current requirement and the checks
pass.
