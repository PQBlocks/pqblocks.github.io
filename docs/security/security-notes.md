---
title: Security posture and limits
description: PQBlocks cryptography rules, audit and validation status, constant-time and randomness posture, supported versions and private vulnerability reporting.
---

# Security posture and limits

Before you deploy a PQBlocks package, identify the exact release, the operation you rely on and the evidence for that operation. A passing test for one step rarely covers the whole application.

## What does a passing result establish?

| If your application uses… | What you can check | What you still need to establish |
|---|---|---|
| [Hybrid key exchange](../packages/core.md) | Both peers derived the same shared secret in the example. | How your protocol authenticates the peer and binds the exchange to the session. |
| [Certificate timestamp verification](../packages/ct-verify.md) | The timestamp signature verifies under the supplied log key. | Why you trust that key and whether the certificate appears in the log. |
| [TLS handshake evidence](../packages/rust/tls-evidence.md) | Which group a particular connection reports. | Whether other clients, endpoints or resumed connections behave the same way. |
| [Policy checks](../packages/policy.md) | Which inventory entries matched a rule. | Whether the inventory covers every deployment and which entries are active. |

## Review a release

1. Start from the [package catalog](../packages/index.md). Match the installed version to its source tag and read the release’s `SECURITY_NOTES.md` and `SECURITY.md` where available.
2. Check the provider, platform and build features used by the [verification report](verification-reports.md). Reproduce the relevant test in your deployment environment and record any differences.
3. Check failure handling. For example, the [file encryption recipe](../recipes/encrypt-files.md) shows how to check recovery. Verify that an unsuccessful operation cannot overwrite the only usable copy of a file.

## Audit and validation limits

The [cryptography policy](https://github.com/PQBlocks/.github/blob/main/CRYPTO-POLICY.md) describes the engineering rules. The [security policy](https://github.com/PQBlocks/.github/blob/main/SECURITY.md) makes no external audit or FIPS validation claim unless the specific package documents one. A test vector checks an expected result. It does not establish constant-time execution, key erasure or resistance to physical side channels.

Review those properties for the actual provider and calling code. For example, a library may erase a native buffer while a copy remains in a managed runtime. Keep secret material out of application logs and error reports.

Quantum-inspired optimization packages solve mathematical problems and provide no cryptographic protection.

## Supported versions

During the 0.x series, only the latest minor release of each package receives security fixes. Check the affected repository for release-specific guidance.

## Reporting a vulnerability

Report suspected vulnerabilities **privately** with GitHub private vulnerability reporting on the affected repository:

```text
https://github.com/PQBlocks/<repository>/security/advisories/new
```

Do not open a public issue, discussion or pull request. Include the package and version, a description and impact, a minimal reproduction and any suggested fix.

| Step | Target |
|---|---|
| Acknowledgement | within 3 working days |
| Initial assessment and severity | within 10 working days |
| Fix and coordinated disclosure | normally within 90 days, agreed with the reporter |

Reporters are credited in the advisory and release notes unless they ask to stay anonymous. Vulnerabilities in upstream libraries such as liboqs or pyca/cryptography should be reported upstream. The full policy is in [SECURITY.md](https://github.com/PQBlocks/.github/blob/main/SECURITY.md).
