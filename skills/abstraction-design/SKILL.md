---
name: abstraction-design
description: Abstraction timing for repeated code and shared interfaces. Use when deciding whether to remove duplication, create or change an abstraction, or separate callers that no longer share one concept. Also use for DRY, AHA, Rule of Three, and wrong-abstraction reviews.
---

# Abstraction design

An abstraction is shared code or an interface that represents one concept. Use
an abstraction when current examples show a stable reason to share code.

## Inspect the examples

Read each current caller and its tests. For each caller, record:

- the business rule that it implements.
- the input and output that it uses.
- the reason that it changes.
- the differences from the other callers.

Do not decide from similar text alone. Similar code can implement different
rules. Different code can implement the same rule.

This step is complete when every caller has a named rule and reason to change.

## Identify what is repeated

Classify the repetition:

| Type | Meaning | Usual action |
|---|---|---|
| Knowledge | Several places define the same rule. | Create one authoritative definition. |
| Structure | Code has a similar shape but implements different rules. | Keep it separate. |
| Stable concept | Current callers share a name, rule, and reason to change. | Consider an abstraction. |
| Forced concept | Options and conditions hold unrelated callers together. | Split the abstraction. |

DRY means Don't Repeat Yourself. It applies to repeated knowledge, not repeated
text.

This step is complete when the repeated item has one classification. Name the
evidence for that classification.

## Check the timing

Use AHA and Rule of Three to test the decision.

AHA means Avoid Hasty Abstractions. Keep code separate while the shared concept
is unclear. A wrong abstraction links unrelated changes and gains conditions as
its callers become different.

Rule of Three uses current examples as evidence. One example gives little
information. Two examples show differences. Three examples can show a stable
pattern. Three is a guide, not a fixed minimum.

Create an abstraction sooner when several callers must follow one business
rule. Wait when the callers change for different reasons.

This step is complete when the decision uses current callers and rules. A count
without this evidence is not sufficient.

## Select one action

Choose one action:

- Keep the code separate because only its structure is similar.
- Share one rule because several places repeat the same knowledge.
- Create an abstraction because current callers share a stable concept.
- Split an abstraction because it combines different concepts.

Give the abstraction a domain name. Keep caller-specific conditions outside it.
Prefer a direct function or type over a framework with unused options.

This step is complete when the action matches the classification and each
remaining option has a current caller.

## Change and verify

Run the relevant tests before the change. Make one small change at a time. Keep
public APIs and visible behavior unchanged unless the user approves a break.

Run the tests, linter, type checks, and build after the change. Add a test for
each shared rule or separated behavior. If a check is unavailable, state which
check is missing.

Report:

```text
Repeated item: <knowledge, structure, stable concept, or forced concept>
Current examples: <callers and reasons to change>
Decision: <keep, share, create, or split>
Reason: <DRY, AHA, and Rule of Three evidence>
Verification: <commands and results>
```

Stop when each abstraction represents one current concept and the checks pass.
