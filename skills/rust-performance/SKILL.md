---
name: rust-performance
description: Use when diagnosing Rust runtime performance, memory or allocation costs, binary size, build configuration, benchmarking, profiling, or compile time. Routes measured evidence to the relevant chapters of The Rust Performance Book. General Rust correctness work falls outside this skill.
license: MIT OR Apache-2.0
metadata:
  source: The Rust Performance Book
  version: "0.1.0"
---

# Rust performance

Build a measurement loop, then use the bundled book chapters to explain the result and choose the next experiment.

## Build the measurement loop

Start by recording:

- the metric, such as latency, throughput, peak memory, allocation count, binary size, or build time.
- a representative workload and the command that runs it.
- the build profile, feature set, target platform, and toolchain.
- the baseline value and observed variance, when available.

Runtime and compile-time work use separate loops. For an unknown runtime bottleneck, begin with [benchmarking](references/benchmarking.md) and [profiling](references/profiling.md) before changing code.

This step is complete when the metric, workload, command, and configuration are explicit. If access or evidence is missing, name the gap. For an advisory task, provide a concrete measurement plan and treat every expected result as a hypothesis.

## Choose references

Read at most two chapters first. Pick them from the task or measured evidence.

| Task or evidence | Initial reference |
|---|---|
| Benchmark design, variance, comparing changes | [Benchmarking](references/benchmarking.md). Add the [Measurement Playbook](references/measurement-playbook.md) when writing or auditing the harness. |
| Unknown bottleneck, hot functions, profiler selection | [Profiling](references/profiling.md) |
| Release profiles, LTO, codegen units, target CPU, PGO, allocator, binary size | [Build Configuration](references/build-configuration.md) |
| Slow compilation, monomorphization, macros, linker time | [Compile Times](references/compile-times.md). Add the [Measurement Playbook](references/measurement-playbook.md) when comparing builds. |
| Allocation traffic, cloning, collection growth or reuse | [Heap Allocations](references/heap-allocations.md) |
| Struct or enum layout, integer widths, padding, boxed slices | [Type Sizes](references/type-sizes.md) |
| `Vec`, `Option`, `Result`, `Rc`, `Arc`, mutexes, atomics | [Standard Library Types](references/standard-library-types.md) |
| Hasher choice or hashing byte by byte | [Hashing](references/hashing.md) |
| Missed, forced, or excessive inlining | [Inlining](references/inlining.md) |
| Iterator-chain behavior or iterator allocation | [Iterators](references/iterators.md) |
| Bounds checks in a hot loop | [Bounds Checks](references/bounds-checks.md) |
| Buffering, locks, line reads, raw bytes | [I/O](references/io.md) |
| Wrapper-induced cloning or sharing | [Wrapper Types](references/wrapper-types.md) |
| Logging or debug work visible in a profile | [Logging and Debugging](references/logging-and-debugging.md) |
| Inspecting emitted instructions | [Machine Code](references/machine-code.md) |
| Parallel execution and its overheads | [Parallelism](references/parallelism.md) |
| Compiler lints that support performance work | [Linting](references/linting.md) |
| Broad measured review or miscellaneous techniques | [General Tips](references/general-tips.md) |
| Book philosophy and scope | [Introduction](references/introduction.md) |

For a compound request with no clear route, read [the reference catalog](references/catalog.md), then choose up to two chapters. Add another chapter only when new evidence points to it.

This step is complete when each loaded chapter has a stated reason tied to the task or evidence.

## Inspect the evidence

Read the relevant Rust source and `Cargo.toml`. Check the lockfile, enabled features, build commands, benchmark setup, existing profiles, and generated code when they affect the metric. Confirm that benchmark and production configurations match closely enough for the comparison.

Use the selected chapters to interpret what you find. Keep their platform, workload, historical, and memory-versus-speed qualifications attached to the recommendation.

This step is complete when you can name the observed cost and where it occurs. If the available profile does not localize the cost, improve the measurement loop instead of selecting a micro-optimization.

## Run one experiment

State one falsifiable hypothesis that connects the evidence, the proposed mechanism, and the expected metric change. Make the smallest change that tests it. Run the same workload under the same configuration, then run the relevant correctness checks.

Keep the change when the measured improvement exceeds noise and its regressions are acceptable. Otherwise revert it or report it as an unsuccessful experiment. For advisory work, supply the exact command and comparison that would test the hypothesis.

This step is complete when the before and after results are comparable, correctness has been checked, and the result supports or rejects the hypothesis.

## Cite the book precisely

For each book-backed claim, cite the chapter and section heading, for example, `Heap Allocations, "Vec Growth"`. Label conclusions that go beyond the chapter as agent inference. Preserve caveats rather than turning conditional advice into a general rule.

Read [source provenance](references/source-map.md) only when the user asks for the exact revision, source path, hash, or upstream URL.

## Report the result

Report:

- the target metric, workload, configuration, and baseline.
- the evidence that localized the cost.
- the hypothesis and change, or the proposed experiment.
- before and after values with variance when measured.
- correctness checks, trade-offs, and remaining uncertainty.
- chapter and section citations for book-backed guidance.

Finish when the measurements answer the hypothesis. Stop the optimization loop when results are within noise, the target is met, evidence cannot localize the cost, or the next trade-off lacks a clear benefit.
