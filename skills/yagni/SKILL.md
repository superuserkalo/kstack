---
name: yagni
description: YAGNI scope control. Use when a design or refactor adds code, options, interfaces, dependencies, or extension points for a future need that is not confirmed. Also use for a requested YAGNI review. Treat confirmed security, compatibility, data, and operations needs as current requirements.
---

# YAGNI

YAGNI means that you implement current requirements. You add support for a
future requirement only when you have evidence for it.

## Identify the current requirements

Read the request, tests, issue, public API, configuration, and current call
sites. Classify each disputed item with one of these terms:

| Term | Meaning |
|---|---|
| `required` | A current requirement, contract, or caller needs the item. |
| `justified` | Measured risk or an approved near-term use needs the item. |
| `future` | Only a possible future requirement needs the item. |
| `unknown` | The available information does not support a decision. |

Treat security, data integrity, compatibility, migration, and operations as
current requirements when the project needs them.

This step is complete when each disputed item has a classification and a source
for its evidence.

## Calculate the current cost

Look for these signs of future work:

- An interface has one implementation, and no current test or caller replaces it.
- A generic framework supports one concrete operation.
- A flag, option, hook, or plugin point has no current user.
- A parameter or state has no current caller.
- A new dependency provides a small function that local code already provides.
- A stored field or API field is reserved for future use.
- A compatibility layer has no current client.
- A shared component has a technical name but no domain meaning.

For each item, record its current cost. Include its code, tests, documentation,
invalid states, migration work, dependency risk, and compatibility duties.

Use the `abstraction-design` skill when repeated code is the main issue.

This step is complete when each `future` item has a specific current cost.

## Select the design

For each `future` item, answer these questions:

1. Which current requirement needs this item?
2. What evidence shows that the future variation will occur?
3. What work does this item cause now?
4. What work will be necessary if the team adds it later?
5. Can the team add it later without breaking an API or stored data?

Keep the item when current evidence justifies its cost. Otherwise, remove an
existing item or defer a proposed item. A cheap and reversible future change is
not a reason to add code now.

Some delayed changes can break stored data or a public API. Account for that
cost in the decision. If you defer an item, define an observable condition to
revisit it. Examples are a second implementation, an approved requirement, or
a measured performance problem.

This step is complete when all `required` and `justified` needs are met. Each
remaining item must have named evidence.

## Make the change

Run the relevant tests before you change code. Make the smallest change that
removes or avoids the future work. Keep public APIs, stored data, and visible
behavior unchanged unless the user approves a breaking change.

Write direct and readable code. A short but obscure replacement does not reduce
maintenance work.

This step is complete when each changed item maps to a current requirement and
tests cover each removed behavior.

## Verify the result

Run the relevant tests, linter, type checks, and build. Search for callers,
configuration, documentation, and generated files that refer to removed code.
If a check is not available, state which check is missing.

Report the result in this form:

```text
Current requirements: <required and justified behavior>
Removed or deferred: <future work and its current cost>
Retained: <optional design and its evidence>
Revisit condition: <observable condition>
Verification: <commands and results>
```

Stop when the current requirements are met, the checks pass, and each optional
item has named evidence.
