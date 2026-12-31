---
title: "How PQBlocks verifies its packages"
description: "Reproduce the Rust verification tests at a pinned release and interpret test reports, benchmarks, source references and security limits."
---

# How PQBlocks verifies its packages

<p class="pqb-lead">A verification report records which version was tested, what inputs were used and what the authors observed. Start with the same release tag when you reproduce a result.</p>

[Run a tagged example](#reproduce-it-yourself) · [Review security limits](security-notes.md)

## Does a passing test mean the module is validated?

A test can show that an implementation returns an expected result for a particular input. Formal validation applies to a specific module and operating environment. If your deployment requires FIPS 140 validation, look up the module, version and scope in the [NIST CMVP database](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search). A package’s own report cannot substitute for that record.

## The evidence set

| Document | What it answers |
|---|---|
| `README.md` | What the package does, when to use it, the standard it follows, install and API |
| `TESTING.md` | Which tests and vectors run, coverage, and what is **not** covered |
| `BENCHMARKS.md` | Measured performance against alternatives, including where the package loses |
| `EVIDENCE.md` | Primary sources (standards, papers) and a map from each method to the code that implements it |
| `VERIFICATION_REPORT.md` | Self-verification results, defects found and fixed, known limitations |
| `SECURITY_NOTES.md` | What it protects against, hostile-input handling, constant-time, RNG and audit status |
| `USE_CASES.md` | Worked scenarios, and when to pick something else |
| `AGENTS.md` | Correct imports and pitfalls for AI coding assistants |
| `CHANGELOG.md` | Every release and what changed |

Start with the evidence links on the package page. If a link points to the development branch, switch to the release tag before comparing results.

## How to trace a claim

```mermaid
flowchart LR
    A[Standard or paper] --> B[Specification]
    B --> C[Implementation<br/>wrapping maintained libraries]
    C --> D[Tests and official vectors<br/>NIST ACVP / KAT, Wycheproof]
    D --> E[Independent re-execution<br/>of a share of the tests]
    E --> F[Benchmarks against<br/>established alternatives]
    F --> G[Verification report<br/>defects and limits]
    G --> H[Release]
```

For a cryptographic primitive, compare the named test vectors with their original source and identify the parameter sets covered. For an [optimization benchmark](../packages/qubo-bench.md), compare the objective, timing boundaries and success threshold. A performance result and a correctness test answer different questions.

## Reproduce it yourself

For a concrete example, check the [Rust release verifier](../packages/rust/verify.md). The commands below select a release tag and use its committed dependency lockfile. Use a Rust toolchain compatible with the edition and dependencies in that tag.

```sh
git clone --branch v0.1.0 --depth 1 https://github.com/PQBlocks/pqblocks-verify.git
cd pqblocks-verify
git rev-parse HEAD
rustc --version
cargo test --locked --test verification
```

At commit [`5201ee7`](https://github.com/PQBlocks/pqblocks-verify/tree/5201ee742c48894e150a8de487ae6c3d2d3495df), this integration target ran **29 tests** with zero failures. Look for `ml65::nist_external_pure` and `ml65::javascript_interop` in the output. A single test can exercise multiple fixtures, so the test count and vector count need not match.

| If you see… | Next step |
|---|---|
| A different commit | Check the checkout and compare against the [tagged testing instructions](https://github.com/PQBlocks/pqblocks-verify/blob/v0.1.0/TESTING.md). |
| A dependency download or compiler error | Record the environment and resolve the build issue. A test that never ran provides no verdict. |
| A failed assertion | Save the test name and output, then compare the expected result with the [verification report](https://github.com/PQBlocks/pqblocks-verify/blob/v0.1.0/VERIFICATION_REPORT.md). [Report possible vulnerabilities privately](security-notes.md#reporting-a-vulnerability). |

This command covers one integration target. It does not run the benchmarks or establish the security of your own key distribution. For another package, start at the [catalog](../packages/index.md) and follow that release’s testing instructions.
