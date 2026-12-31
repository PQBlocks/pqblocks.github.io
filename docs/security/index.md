---
title: Security and verification
description: Review a PQBlocks release, reproduce a package test, distinguish test evidence from validation and report a suspected vulnerability privately.
---

# Security and verification

<p class="pqb-lead">Start with the package and version in your application. The evidence you need depends on the decision you are making.</p>

<div class="grid cards" markdown>

-   :material-clipboard-check-outline:{ .lg .middle } __[Reproduce a test](verification-reports.md#reproduce-it-yourself)__

    ---

    Run the Rust verification suite at a specific release tag. Compare the test count and fixture names with the published report.

-   :material-shield-alert-outline:{ .lg .middle } __[Review a deployment](security-notes.md)__

    ---

    Check the provider, runtime and trust boundary behind a result. Find the security maintenance policy for your version.

-   :material-bug-outline:{ .lg .middle } __[Report a vulnerability privately](security-notes.md#reporting-a-vulnerability)__

    ---

    Use the affected repository’s private reporting channel. Include the version, impact and a minimal reproduction without production secrets.

</div>

## What does a successful check mean?

A release signature can verify correctly even when the verification key came from the wrong publisher. The signature check and the decision to trust a key answer different questions.

| Review question | Evidence to keep |
|---|---|
| Did the exact artifact pass verification? | Its digest, the [verifier version](../packages/post-quantum-verify.md), the signed payload and the verification result. |
| Who authorized this key? | The trusted key identifier and how it was obtained independently of the download. |
| Which signatures were required? | The [verification policy](../packages/rust/verify.md) in effect for that release, including whether both classical and post-quantum signatures were required. |

<div class="pqb-figure pqb-figure--large" data-figure="merkle" data-label="A Merkle hash tree on stepped tiers. Point at a leaf: its path to the root rises level by level, and the sibling hashes that form its proof rise halfway."></div>

A Merkle inclusion proof has a similar boundary. It connects a leaf to a particular root. You still need a trusted root. In a transparency log, [checking a signed timestamp](../packages/ct-verify.md) and proving that an entry was included in the tree are separate operations.
