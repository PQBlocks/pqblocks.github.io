---
title: "About PQBlocks: an open post-quantum engineering organisation"
description: "PQBlocks is an open-source engineering organisation for the post-quantum era. Scope, principles, roadmap and how to contribute."
---

# About PQBlocks

<div class="pqb-figure" data-figure="mark" data-label="The PQBlocks mark built as four blocks. Point at a block and it rises while the others settle."></div>

<p class="pqb-lead">PQBlocks is an open-source engineering organisation for the post-quantum (PQ) era.</p>

## What we build

The post-quantum transition touches every system that uses public-key cryptography, and it needs more than new algorithms. PQBlocks builds the full set of engineering components for it, across five areas:

| Area | Scope |
|---|---|
| **PQ cryptography** | NIST-standard primitives (ML-KEM, ML-DSA, SLH-DSA) through maintained implementations, hybrid modes, tokens, files |
| **Migration & readiness** | Crypto inventory, CBOMs, readiness scoring, policy-as-code, compliance evidence |
| **Interoperability** | TLS, JOSE, X.509 / CSR, wire formats for larger keys, ciphertexts and signatures |
| **Conformance** | Official NIST vectors, cross-implementation checks, strict input validation |
| **Quantum-inspired computing** | Classical optimisation algorithms modelled on quantum dynamics, kept apart from security |

## Principles

- **Standards first.** No novel cryptography; only standardised or peer-reviewed algorithms.
- **Evidence over assertion.** Tests, vectors, benchmarks, sources and a verification report in every repository.
- **Honest limits.** We say "verified", never "certified", and we write down what a package does not do.
- **Independent blocks.** Each package installs and versions on its own, so you adopt only what you need.
- **Built for people and agents.** Documentation that humans can read and coding assistants can use without guessing.

## Roadmap

| Now | Next |
|---|---|
| 29 Python packages published on PyPI across five areas | Native SDKs and framework adapters (FastAPI, Django, Express) |
| 3 npm packages published on npm for JavaScript and TypeScript | Hosted readiness services built on the open packages |
| MCP server, Claude skill, Cursor rule, `llms.txt` | Extended platform SDKs (Go, Rust, Java) |
| Executed documentation and recipes | Verification testbeds and hardware integration |

## Contribute

- Browse the organisation on [GitHub](https://github.com/PQBlocks) and read the [contributing guide](https://github.com/PQBlocks/.github/blob/main/CONTRIBUTING.md).
- Every contribution follows the [cryptography policy](https://github.com/PQBlocks/.github/blob/main/CRYPTO-POLICY.md).
- Report vulnerabilities privately, as described in [security](security/security-notes.md#reporting-a-vulnerability).

## Where to find PQBlocks

Registries and directories where we publish or are listed:

- [PyPI](https://pypi.org/user/pqblocks/) and [npm](https://www.npmjs.com/~pqblocks): the packages.
- [Glama](https://glama.ai/mcp/servers/PQBlocks/pqblocks-mcp) and [M8ven](https://m8ven.ai/mcp/pqblocks/pqblocks-mcp): the MCP server.

Independent pages that index our packages automatically. We do not control them (shown for `pqblocks-core` on PyPI and `@pqblocks/pqc-acvp-runner` on npm):

- Package analysis: [Socket for pqblocks-core](https://socket.dev/pypi/package/pqblocks-core)
- Dependency data: [deps.dev for pqblocks-core](https://deps.dev/pypi/pqblocks-core), [deps.dev for @pqblocks/pqc-acvp-runner](https://deps.dev/npm/%40pqblocks%2Fpqc-acvp-runner)
- Vulnerability records: [Snyk for pqblocks-core](https://security.snyk.io/package/pip/pqblocks-core), [Snyk for @pqblocks/pqc-acvp-runner](https://security.snyk.io/package/npm/%40pqblocks%2Fpqc-acvp-runner)
- Download statistics: [pepy.tech](https://pepy.tech/projects/pqblocks-core), [pypistats](https://pypistats.org/packages/pqblocks-core)

## Licence

All PQBlocks code is released under the Apache License 2.0. Algorithms are implemented from public standards and cite their sources in each package's `EVIDENCE.md`.
