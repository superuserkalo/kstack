# Measurement playbook

This is plugin-authored guidance for running the experiment loop. It fills practical setup gaps without replacing the book's [Benchmarking](benchmarking.md) or [Compile Times](compile-times.md) chapters.

## Runtime measurements

1. Test correctness outside the timed region. Keep fixture construction, file generation, and validation out of the measurement unless they are part of the workload.
2. Match the production profile, features, target, and environment. A debug build answers a different question from a release build.
3. Keep inputs and outputs observable. `std::hint::black_box` can block some compiler assumptions in a microbenchmark, but it cannot make an unrealistic workload representative.
4. Warm up before sampling when startup is not the metric.
5. Emit individual samples. State the sample count, summary statistic, spread, and range rather than reporting one run.
6. Run intrusive instrumentation separately. Allocation counters, tracing, and profilers can localize cost, but their timings are not the benchmark result.
7. Alternate baseline and candidate runs when machine drift could favor whichever version runs second.

A runtime comparison is ready when both versions use the same command and configuration, the output is unchanged, and the measured difference is larger than observed noise.

## Compile-time measurements

Choose the question before measuring:

- A clean build measures work with no reusable build artifacts.
- An incremental build measures a stated edit followed by a rebuild.
- A check build and a code-generating build exercise different compiler work.

Record the Rust toolchain, lockfile, features, target, profile, environment, and cache-reset rule. Repeat the exact operation enough times to show its variance. For a clean-build comparison, remove the same target directory before every sample. For an incremental comparison, restore the same source and artifact state before applying the same edit.

Use `cargo build --timings` for crate-level timing. When generic code generation is suspect, `cargo llvm-lines` can attribute LLVM IR if it is installed. A dependency-free fallback is:

```sh
cargo rustc --release -- --emit=llvm-ir
find target/release/deps -name '*.ll'
```

Inspect the emitted definitions to test a specific monomorphization hypothesis. Raw definition counts are coarse evidence, not a compile-time measurement.

A compile-time comparison is ready when the reset policy is reproducible, both versions start from equivalent state, tests pass, and repeated measurements have non-overlapping or otherwise convincing distributions.

## Sources

- [`std::hint::black_box`](https://doc.rust-lang.org/std/hint/fn.black_box.html)
- [Cargo profiles](https://doc.rust-lang.org/cargo/reference/profiles.html)
- [Cargo build timings](https://doc.rust-lang.org/cargo/reference/timings.html)
- [rustc code generation options](https://doc.rust-lang.org/rustc/codegen-options/index.html)
