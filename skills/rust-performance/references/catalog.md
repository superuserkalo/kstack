# Rust Performance Reference Catalog

This catalog is plugin-authored routing metadata. The linked chapters are unmodified upstream prose.

## Introduction

- Read: [introduction.md](introduction.md)
- Use for: Book scope, measurement-first principles, and optimization boundaries.
- Sections: `Introduction`

## Benchmarking

- Read: [benchmarking.md](benchmarking.md)
- Use for: Benchmark design, variance, reliable comparisons, and interpretation.
- Sections: `Benchmarking`

## Build Configuration

- Read: [build-configuration.md](build-configuration.md)
- Use for: Release profiles, LTO, codegen, CPU features, PGO, allocators, and binary size.
- Sections: `Build Configuration`; `Release Builds`; `Maximizing Runtime Speed`; `Codegen Units`; `Link-time Optimization`; `Alternative Allocators`; `jemalloc`; `mimalloc`; `CPU Specific Instructions`; `Profile-guided Optimization`; `Minimizing Binary Size`; `Optimization Level`; `Abort on `panic!``; `Strip Symbols`; `Other Ideas`; `Minimizing Compile Times`; `Linking`; `Disable Debug Info Generation`; `Experimental Parallel Front-end`; `Cranelift Codegen Back-end`; `Custom profiles`; `Summary`

## Linting

- Read: [linting.md](linting.md)
- Use for: Compiler and Clippy lints useful during performance work.
- Sections: `Linting`; `Basics`; `Disallowing Types`

## Profiling

- Read: [profiling.md](profiling.md)
- Use for: Runtime and memory profiling tools and workflows.
- Sections: `Profiling`; `Profilers`; `Debug Info`; `Frame pointers`; `Symbol Demangling`

## Inlining

- Read: [inlining.md](inlining.md)
- Use for: Inlining attributes, missed inlining, and outlining.
- Sections: `Inlining`; `Simple Cases`; `Harder Cases`; `Outlining`

## Hashing

- Read: [hashing.md](hashing.md)
- Use for: Hasher choice and efficient hashing patterns.
- Sections: `Hashing`; `Alternative Hashers`; `Byte-wise Hashing`

## Heap Allocations

- Read: [heap-allocations.md](heap-allocations.md)
- Use for: Allocation detection, cloning, collection growth, and reuse.
- Sections: `Heap Allocations`; `Profiling`; ``Box``; ``Rc`/`Arc``; ``Vec``; ``Vec` Growth`; `Short `Vec`s`; `Longer `Vec`s`; ``String``; `Hash Tables`; ``clone``; ``to_owned``; ``Cow``; `Reusing Collections`; `Reading Lines from a File`; `Using an Alternative Allocator`; `Avoiding Regressions`

## Type Sizes

- Read: [type-sizes.md](type-sizes.md)
- Use for: Layout, padding, enum representation, integer widths, and boxed slices.
- Sections: `Type Sizes`; `Measuring Type Sizes`; `Field Ordering`; `Smaller Enums`; `Smaller Integers`; `Boxed Slices`; ``ThinVec``; `Avoiding Regressions`

## Standard Library Types

- Read: [standard-library-types.md](standard-library-types.md)
- Use for: Performance properties of common collections, smart pointers, and synchronization types.
- Sections: `Standard Library Types`; ``Vec``; ``Option` and `Result``; ``Rc`/`Arc``; ``Mutex`, `RwLock`, `Condvar`, and `Once``

## Iterators

- Read: [iterators.md](iterators.md)
- Use for: Iterator execution, allocation, and bounds-check behavior.
- Sections: `Iterators`; ``collect` and `extend``; `Chaining`; `Chunks`; ``copied``

## Bounds Checks

- Read: [bounds-checks.md](bounds-checks.md)
- Use for: Eliminating bounds checks in measured hot loops.
- Sections: `Bounds Checks`

## I/O

- Read: [io.md](io.md)
- Use for: Buffering, locking, line handling, and byte-oriented input.
- Sections: `I/O`; `Locking`; `Buffering`; `Reading Lines from a File`; `Reading Input as Raw Bytes`

## Logging and Debugging

- Read: [logging-and-debugging.md](logging-and-debugging.md)
- Use for: Avoiding logging and debug overhead in production paths.
- Sections: `Logging and Debugging`

## Wrapper Types

- Read: [wrapper-types.md](wrapper-types.md)
- Use for: Wrapper abstractions that can cause cloning or inhibit sharing.
- Sections: `Wrapper Types`

## Machine Code

- Read: [machine-code.md](machine-code.md)
- Use for: Inspecting generated machine code.
- Sections: `Machine Code`

## Parallelism

- Read: [parallelism.md](parallelism.md)
- Use for: Parallel execution benefits, overheads, and alternatives.
- Sections: `Parallelism`

## General Tips

- Read: [general-tips.md](general-tips.md)
- Use for: Cross-cutting techniques for measured final review.
- Sections: `General Tips`

## Compile Times

- Read: [compile-times.md](compile-times.md)
- Use for: Diagnosing and reducing Rust compilation time.
- Sections: `Compile Times`; `Visualization`; `Macros`; `LLVM IR`
