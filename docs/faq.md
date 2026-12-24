---
title: "Post-quantum cryptography FAQ"
description: "Find answers about PQBlocks packages, post-quantum migration, hybrid cryptography, validation and quantum-inspired optimization."
schema: {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": "What is PQBlocks?", "acceptedAnswer": {"@type": "Answer", "text": "PQBlocks is an open-source ecosystem for quantum technology. Its package catalog includes post-quantum cryptography libraries, tools for planning and testing a migration, and quantum-inspired optimization software that runs on classical computers. Use the Crypto Atlas to look up algorithms or the quantum-inspired index to compare methods."}}, {"@type": "Question", "name": "Which PQBlocks package should I start with?", "acceptedAnswer": {"@type": "Answer", "text": "For a migration, run pqblocks-scan locally to find uses of RSA and elliptic-curve cryptography in source code. For key establishment or signatures, start with pqblocks-primitives. For optimization, try the Max-Cut example with pqblocks-bifurcation."}}, {"@type": "Question", "name": "How do I install PQBlocks packages?", "acceptedAnswer": {"@type": "Answer", "text": "Choose a package in the catalog and follow its installation instructions. Python packages use pip or uv, and JavaScript and TypeScript packages use npm or another compatible package manager. Check the package page for native dependencies such as liboqs."}}, {"@type": "Question", "name": "Does PQBlocks support JavaScript, TypeScript, and web browsers?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. @pqblocks/browser-pqc-verifier verifies post-quantum X.509 certificate chains in browsers and Node.js. See the JavaScript example and check each package for its supported runtimes."}}, {"@type": "Question", "name": "Are PQBlocks packages stable and ready to use?", "acceptedAnswer": {"@type": "Answer", "text": "Assess the specific package and version for your application. Check the release history, review the verification report and test the package in your environment. A passing test suite covers the cases it exercises. It cannot establish security for every deployment."}}, {"@type": "Question", "name": "Are PQBlocks packages FIPS validated?", "acceptedAnswer": {"@type": "Answer", "text": "No. PQBlocks does not claim FIPS 140-3 validation for any package. Passing algorithm test vectors does not validate a cryptographic module. Read the security notes for the scope and limits of testing."}}, {"@type": "Question", "name": "What licence are PQBlocks packages under?", "acceptedAnswer": {"@type": "Answer", "text": "Apache License 2.0, for every package, the MCP server, the agent skills and this site. You can use, modify and redistribute them commercially. Each algorithm cites its standard or paper in the package's EVIDENCE.md."}}, {"@type": "Question", "name": "What is post-quantum cryptography?", "acceptedAnswer": {"@type": "Answer", "text": "Post-quantum cryptography (PQC) is public-key cryptography designed to stay secure against an attacker with a large quantum computer. It runs on today's ordinary computers. NIST standardised the first algorithms in August 2024: ML-KEM (FIPS 203) for key establishment, and ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) for digital signatures. They replace RSA, Diffie–Hellman and elliptic-curve cryptography, which Shor's algorithm would break."}}, {"@type": "Question", "name": "What does \"harvest now, decrypt later\" mean?", "acceptedAnswer": {"@type": "Answer", "text": "It is the attack in which encrypted traffic or files are recorded today and decrypted years later, once a cryptographically relevant quantum computer exists. It is why key establishment (TLS sessions, VPNs, encrypted archives) has to move to post-quantum algorithms before such a machine is built: data with a long confidentiality life is already exposed. Signatures are not harvested this way, but long-lived keys and trust anchors take years to replace."}}, {"@type": "Question", "name": "When do we need to migrate to post-quantum cryptography?", "acceptedAnswer": {"@type": "Answer", "text": "Start by inventorying where you use cryptography and how long the data must remain confidential. Prioritize systems that protect long-lived data or take years to upgrade. Deadlines depend on the algorithm and the requirements that apply to your systems. See the transition map for dates and sources."}}, {"@type": "Question", "name": "What are ML-KEM, ML-DSA and SLH-DSA?", "acceptedAnswer": {"@type": "Answer", "text": "They are the three NIST post-quantum standards published in August 2024. ML-KEM (FIPS 203, formerly Kyber) is a lattice-based key-encapsulation mechanism for agreeing on shared secrets. ML-DSA (FIPS 204, formerly Dilithium) is a lattice-based signature scheme. SLH-DSA (FIPS 205, formerly SPHINCS+) is a hash-based signature scheme with larger signatures and very conservative security assumptions. See the glossary for sizes and related terms."}}, {"@type": "Question", "name": "Should I use hybrid or pure post-quantum cryptography?", "acceptedAnswer": {"@type": "Answer", "text": "Follow the requirements of your protocol and deployment. A hybrid scheme combines a classical algorithm with a post-quantum one, as in the X25519 and ML-KEM example. Check that both peers support the chosen mode and test how they handle negotiation failures."}}, {"@type": "Question", "name": "Does TLS already support post-quantum key exchange?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. TLS 1.3 peers that support X25519MLKEM768 can combine X25519 with ML-KEM-768 for key exchange. The group negotiated for a connection depends on both peers and their settings. See pqblocks-tls-interop for endpoint checks and limitations."}}, {"@type": "Question", "name": "What is a CBOM?", "acceptedAnswer": {"@type": "Answer", "text": "A Cryptography Bill of Materials lists the cryptographic algorithms, keys, protocols and certificates a system uses, in a machine-readable format such as CycloneDX. It is to cryptography what an SBOM is to dependencies, and it is the starting point for planning a post-quantum migration and proving progress. pqblocks-scan produces one from source code, and pqblocks-cbom enriches it with quantum-safety and CNSA 2.0 classifications."}}, {"@type": "Question", "name": "How do I sign JWTs with a post-quantum algorithm in Python?", "acceptedAnswer": {"@type": "Answer", "text": "Use pqblocks-jose: generate a composite ML-DSA-65 + Ed25519 key pair, define a policy that pins the algorithms, sign with encode_jws and verify with decode_jws. Both signatures must verify for the token to be accepted. Expect tokens of about 4.6 KB, since an ML-DSA-65 signature alone is 3,309 bytes. The complete recipe runs as written."}}, {"@type": "Question", "name": "How do I find RSA and elliptic-curve cryptography in my code?", "acceptedAnswer": {"@type": "Answer", "text": "Run pqblocks-scan locally and review the file and line for each match. Comments can trigger a match, and code that selects an algorithm at runtime can escape detection. Resolve scan errors before interpreting the readiness grade. The audit recipe shows how to generate a CycloneDX 1.6 CBOM."}}, {"@type": "Question", "name": "Is the quantum-inspired work cryptography?", "acceptedAnswer": {"@type": "Answer", "text": "No. Quantum-inspired optimization uses classical algorithms to search for solutions to problems expressed as QUBO or Ising models. The Max-Cut recipe shows how to partition a graph on a CPU and check the result against an exhaustive search."}}, {"@type": "Question", "name": "How do AI coding assistants use PQBlocks?", "acceptedAnswer": {"@type": "Answer", "text": "Add the pqblocks-mcp server to Claude Code, Cursor or any MCP client. It recommends a package for a task, returns its install line and a quickstart executed against the real package, and flags quantum-vulnerable algorithms in pasted code. The Claude skill and Cursor rules give the same guidance without a server, and llms.txt and llms-full.txt give agents the whole catalog in one file."}}, {"@type": "Question", "name": "How do I report a security vulnerability?", "acceptedAnswer": {"@type": "Answer", "text": "Privately, through GitHub private vulnerability reporting on the affected repository (https://github.com/PQBlocks/<repository>/security/advisories/new). Do not open a public issue. Reports are acknowledged within 3 working days, assessed within 10, and normally fixed and disclosed within 90 days in agreement with the reporter. See security posture."}}, {"@type": "Question", "name": "How is PQBlocks different from liboqs?", "acceptedAnswer": {"@type": "Answer", "text": "liboqs, from the Open Quantum Safe project, is a C library of post-quantum algorithms. PQBlocks builds on top of maintained implementations like it rather than replacing them. It adds what a migration needs around the primitives: hybrid modes and safe defaults, JOSE tokens and file encryption, crypto inventory and CBOMs, policy gates, TLS checks, NIST ACVP conformance runs and compliance evidence, each as an installable Python package with tests and documentation."}}, {"@type": "Question", "name": "Is PQBlocks free to use commercially?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. Every package is released under the Apache License 2.0, which allows commercial use, modification and redistribution, with no usage limits or registration. Keep the licence and notice files when you redistribute the code."}}, {"@type": "Question", "name": "Which languages and platforms does PQBlocks support?", "acceptedAnswer": {"@type": "Answer", "text": "The catalog includes Python and JavaScript or TypeScript packages. pqblocks-core also provides native C libraries. Supported runtimes, versions and build requirements vary by package."}}, {"@type": "Question", "name": "How long does a post-quantum migration take?", "acceptedAnswer": {"@type": "Answer", "text": "For a large organisation, years. Inventory alone can take months, because cryptography hides in libraries, protocols, devices and vendor products. That is why the guidance starts now while deadlines run to 2030 and 2035: find what you have, protect long-lived data first with hybrid key establishment, make systems crypto-agile so later changes are configuration, and verify each step."}}, {"@type": "Question", "name": "How do I contribute to PQBlocks?", "acceptedAnswer": {"@type": "Answer", "text": "Open an issue or pull request on the relevant repository under github.com/PQBlocks, following the contributing guide. Every change to cryptographic code must follow the cryptography policy: no novel cryptography, official vectors as the reference, and no overclaiming."}}]}
---
<!-- GENERATED by scripts/gen_docs.py from data/catalog.json - do not edit by hand -->


# Frequently asked questions

<p class="pqb-lead">24 questions about PQBlocks, post-quantum cryptography and quantum-inspired optimization.</p>

<div class="grid cards pqb-faq-index" markdown>

-   __[PQBlocks](#pqblocks)__

    ---

    What is PQBlocks · Which PQBlocks package should I start with · How do I install PQBlocks packages …

-   __[The post-quantum transition](#the-post-quantum-transition)__

    ---

    What is post-quantum cryptography · What does "harvest now, decrypt later" mean · When do we need to migrate to post-quantum cryptography …

-   __[Using the packages](#using-the-packages)__

    ---

    How do I sign JWTs with a post-quantum algorithm in Python · How do I find RSA and elliptic-curve cryptography in my code · Is the quantum-inspired work cryptography …

-   __[Comparisons and scope](#comparisons-and-scope)__

    ---

    How is PQBlocks different from liboqs · Is PQBlocks free to use commercially · Which languages and platforms does PQBlocks support …

</div>

## PQBlocks

### What is PQBlocks?

<div class="pqb-answer" markdown>

PQBlocks is an open-source ecosystem for quantum technology. Its [package catalog](packages/index.md) includes post-quantum cryptography libraries, tools for planning and testing a migration, and quantum-inspired optimization software that runs on classical computers. Use the [Crypto Atlas](https://github.com/PQBlocks/crypto-atlas) to look up algorithms or the [quantum-inspired index](https://github.com/PQBlocks/quantum-inspired-index) to compare methods.

</div>

### Which PQBlocks package should I start with?

<div class="pqb-answer" markdown>

For a migration, run [`pqblocks-scan`](packages/scan.md) locally to find uses of RSA and elliptic-curve cryptography in source code. For key establishment or signatures, start with [`pqblocks-primitives`](packages/primitives.md). For optimization, try the [Max-Cut example](recipes/qubo-maxcut.md) with `pqblocks-bifurcation`.

</div>

### How do I install PQBlocks packages?

<div class="pqb-answer" markdown>

Choose a package in the [catalog](packages/index.md) and follow its installation instructions. Python packages use pip or uv, and JavaScript and TypeScript packages use npm or another compatible package manager. Check the package page for native dependencies such as [liboqs](https://openquantumsafe.org/liboqs/).

</div>

### Does PQBlocks support JavaScript, TypeScript, and web browsers?

<div class="pqb-answer" markdown>

Yes. [`@pqblocks/browser-pqc-verifier`](packages/browser-pqc-verifier.md) verifies post-quantum X.509 certificate chains in browsers and Node.js. See the [JavaScript example](recipes/browser-verification.md) and check each package for its supported runtimes.

</div>

### Are PQBlocks packages stable and ready to use?

<div class="pqb-answer" markdown>

Assess the specific package and version for your application. Check the [release history](releases.md), review the [verification report](security/verification-reports.md) and test the package in your environment. A passing test suite covers the cases it exercises. It cannot establish security for every deployment.

</div>

### Are PQBlocks packages FIPS validated?

<div class="pqb-answer" markdown>

No. PQBlocks does not claim FIPS 140-3 validation for any package. Passing algorithm test vectors does not validate a cryptographic module. Read the [security notes](security/security-notes.md) for the scope and limits of testing.

</div>

### What licence are PQBlocks packages under?

<div class="pqb-answer" markdown>

Apache License 2.0, for every package, the MCP server, the agent skills and this site. You can use, modify and redistribute them commercially. Each algorithm cites its standard or paper in the package's `EVIDENCE.md`.

</div>

## The post-quantum transition

### What is post-quantum cryptography?

<div class="pqb-answer" markdown>

Post-quantum cryptography (PQC) is public-key cryptography designed to stay secure against an attacker with a large quantum computer. It runs on today's ordinary computers. NIST standardised the first algorithms in August 2024: ML-KEM (FIPS 203) for key establishment, and ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) for digital signatures. They replace RSA, Diffie–Hellman and elliptic-curve cryptography, which Shor's algorithm would break.

</div>

### What does "harvest now, decrypt later" mean?

<div class="pqb-answer" markdown>

It is the attack in which encrypted traffic or files are recorded today and decrypted years later, once a cryptographically relevant quantum computer exists. It is why key establishment (TLS sessions, VPNs, encrypted archives) has to move to post-quantum algorithms before such a machine is built: data with a long confidentiality life is already exposed. Signatures are not harvested this way, but long-lived keys and trust anchors take years to replace.

</div>

### When do we need to migrate to post-quantum cryptography?

<div class="pqb-answer" markdown>

Start by inventorying where you use cryptography and how long the data must remain confidential. Prioritize systems that protect long-lived data or take years to upgrade. Deadlines depend on the algorithm and the requirements that apply to your systems. See the [transition map](https://pqblocks.org/transition-map/) for dates and sources.

</div>

### What are ML-KEM, ML-DSA and SLH-DSA?

<div class="pqb-answer" markdown>

They are the three NIST post-quantum standards published in August 2024. ML-KEM (FIPS 203, formerly Kyber) is a lattice-based key-encapsulation mechanism for agreeing on shared secrets. ML-DSA (FIPS 204, formerly Dilithium) is a lattice-based signature scheme. SLH-DSA (FIPS 205, formerly SPHINCS+) is a hash-based signature scheme with larger signatures and very conservative security assumptions. See the [glossary](glossary.md) for sizes and related terms.

</div>

### Should I use hybrid or pure post-quantum cryptography?

<div class="pqb-answer" markdown>

Follow the requirements of your protocol and deployment. A hybrid scheme combines a classical algorithm with a post-quantum one, as in the [X25519 and ML-KEM example](recipes/hybrid-kem.md). Check that both peers support the chosen mode and test how they handle negotiation failures.

</div>

### Does TLS already support post-quantum key exchange?

<div class="pqb-answer" markdown>

Yes. TLS 1.3 peers that support X25519MLKEM768 can combine X25519 with ML-KEM-768 for key exchange. The group negotiated for a connection depends on both peers and their settings. See [`pqblocks-tls-interop`](packages/tls-interop.md) for endpoint checks and limitations.

</div>

### What is a CBOM?

<div class="pqb-answer" markdown>

A Cryptography Bill of Materials lists the cryptographic algorithms, keys, protocols and certificates a system uses, in a machine-readable format such as CycloneDX. It is to cryptography what an SBOM is to dependencies, and it is the starting point for planning a post-quantum migration and proving progress. [`pqblocks-scan`](packages/scan.md) produces one from source code, and [`pqblocks-cbom`](packages/cbom.md) enriches it with quantum-safety and CNSA 2.0 classifications.

</div>

## Using the packages

### How do I sign JWTs with a post-quantum algorithm in Python?

<div class="pqb-answer" markdown>

Use [`pqblocks-jose`](packages/jose.md): generate a composite ML-DSA-65 + Ed25519 key pair, define a policy that pins the algorithms, sign with `encode_jws` and verify with `decode_jws`. Both signatures must verify for the token to be accepted. Expect tokens of about 4.6 KB, since an ML-DSA-65 signature alone is 3,309 bytes. The [complete recipe](recipes/jwt-ml-dsa.md) runs as written.

</div>

### How do I find RSA and elliptic-curve cryptography in my code?

<div class="pqb-answer" markdown>

Run [`pqblocks-scan`](packages/scan.md) locally and review the file and line for each match. Comments can trigger a match, and code that selects an algorithm at runtime can escape detection. Resolve scan errors before interpreting the readiness grade. The [audit recipe](recipes/crypto-audit.md) shows how to generate a CycloneDX 1.6 CBOM.

</div>

### Is the quantum-inspired work cryptography?

<div class="pqb-answer" markdown>

No. [Quantum-inspired optimization](packages/optimization.md) uses classical algorithms to search for solutions to problems expressed as QUBO or Ising models. The [Max-Cut recipe](recipes/qubo-maxcut.md) shows how to partition a graph on a CPU and check the result against an exhaustive search.

</div>

### How do AI coding assistants use PQBlocks?

<div class="pqb-answer" markdown>

Add the [`pqblocks-mcp`](ai/mcp.md) server to Claude Code, Cursor or any MCP client. It recommends a package for a task, returns its install line and a quickstart executed against the real package, and flags quantum-vulnerable algorithms in pasted code. The [Claude skill and Cursor rules](ai/skills.md) give the same guidance without a server, and [`llms.txt`](llms.txt) and [`llms-full.txt`](llms-full.txt) give agents the whole catalog in one file.

</div>

### How do I report a security vulnerability?

<div class="pqb-answer" markdown>

Privately, through GitHub private vulnerability reporting on the affected repository (`https://github.com/PQBlocks/<repository>/security/advisories/new`). Do not open a public issue. Reports are acknowledged within 3 working days, assessed within 10, and normally fixed and disclosed within 90 days in agreement with the reporter. See [security posture](security/security-notes.md).

</div>

## Comparisons and scope

### How is PQBlocks different from liboqs?

<div class="pqb-answer" markdown>

liboqs, from the Open Quantum Safe project, is a C library of post-quantum algorithms. PQBlocks builds on top of maintained implementations like it rather than replacing them. It adds what a migration needs around the primitives: hybrid modes and safe defaults, JOSE tokens and file encryption, crypto inventory and CBOMs, policy gates, TLS checks, NIST ACVP conformance runs and compliance evidence, each as an installable Python package with tests and documentation.

</div>

### Is PQBlocks free to use commercially?

<div class="pqb-answer" markdown>

Yes. Every package is released under the Apache License 2.0, which allows commercial use, modification and redistribution, with no usage limits or registration. Keep the licence and notice files when you redistribute the code.

</div>

### Which languages and platforms does PQBlocks support?

<div class="pqb-answer" markdown>

The [catalog](packages/index.md) includes Python and JavaScript or TypeScript packages. [`pqblocks-core`](packages/core.md) also provides native C libraries. Supported runtimes, versions and build requirements vary by package.

</div>

### How long does a post-quantum migration take?

<div class="pqb-answer" markdown>

For a large organisation, years. Inventory alone can take months, because cryptography hides in libraries, protocols, devices and vendor products. That is why the guidance starts now while deadlines run to 2030 and 2035: find what you have, protect long-lived data first with hybrid key establishment, make systems crypto-agile so later changes are configuration, and verify each step.

</div>

### How do I contribute to PQBlocks?

<div class="pqb-answer" markdown>

Open an issue or pull request on the relevant repository under [github.com/PQBlocks](https://github.com/PQBlocks), following the [contributing guide](https://github.com/PQBlocks/.github/blob/main/CONTRIBUTING.md). Every change to cryptographic code must follow the [cryptography policy](https://github.com/PQBlocks/.github/blob/main/CRYPTO-POLICY.md): no novel cryptography, official vectors as the reference, and no overclaiming.

</div>
