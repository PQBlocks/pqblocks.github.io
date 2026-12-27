---
title: "Post-quantum libraries and optimization tools"
description: "Compare PQBlocks packages for cryptography, migration, interoperability, conformance testing and quantum-inspired optimization. Find install commands."
schema: {"@context": "https://schema.org", "@type": "ItemList", "name": "PQBlocks package catalog", "numberOfItems": 44, "itemListElement": [{"@type": "ListItem", "position": 1, "url": "https://docs.pqblocks.org/packages/core/", "name": "pqblocks-core"}, {"@type": "ListItem", "position": 2, "url": "https://docs.pqblocks.org/packages/ct-verify/", "name": "pqblocks-ct-verify"}, {"@type": "ListItem", "position": 3, "url": "https://docs.pqblocks.org/packages/files/", "name": "pqblocks-files"}, {"@type": "ListItem", "position": 4, "url": "https://docs.pqblocks.org/packages/fips-dualmode/", "name": "pqblocks-fips-dualmode"}, {"@type": "ListItem", "position": 5, "url": "https://docs.pqblocks.org/packages/hybrid-cert-validator/", "name": "pqblocks-hybrid-cert-validator"}, {"@type": "ListItem", "position": 6, "url": "https://docs.pqblocks.org/packages/jose/", "name": "pqblocks-jose"}, {"@type": "ListItem", "position": 7, "url": "https://docs.pqblocks.org/packages/post-quantum-verify/", "name": "pqblocks-post-quantum-verify"}, {"@type": "ListItem", "position": 8, "url": "https://docs.pqblocks.org/packages/primitives/", "name": "pqblocks-primitives"}, {"@type": "ListItem", "position": 9, "url": "https://docs.pqblocks.org/packages/qse-sdk/", "name": "pqblocks-qse-sdk"}, {"@type": "ListItem", "position": 10, "url": "https://docs.pqblocks.org/packages/sigstore-ml-dsa/", "name": "pqblocks-sigstore-ml-dsa"}, {"@type": "ListItem", "position": 11, "url": "https://docs.pqblocks.org/packages/agility/", "name": "pqblocks-agility"}, {"@type": "ListItem", "position": 12, "url": "https://docs.pqblocks.org/packages/binary-cbom/", "name": "pqblocks-binary-cbom"}, {"@type": "ListItem", "position": 13, "url": "https://docs.pqblocks.org/packages/cbom/", "name": "pqblocks-cbom"}, {"@type": "ListItem", "position": 14, "url": "https://docs.pqblocks.org/packages/cnsa-evidence/", "name": "pqblocks-cnsa-evidence"}, {"@type": "ListItem", "position": 15, "url": "https://docs.pqblocks.org/packages/cnsa2-cbom-auditor/", "name": "pqblocks-cnsa2-cbom-auditor"}, {"@type": "ListItem", "position": 16, "url": "https://docs.pqblocks.org/packages/cnsa2-pki-auditor/", "name": "pqblocks-cnsa2-pki-auditor"}, {"@type": "ListItem", "position": 17, "url": "https://docs.pqblocks.org/packages/crypto-deprecation/", "name": "pqblocks-crypto-deprecation"}, {"@type": "ListItem", "position": 18, "url": "https://docs.pqblocks.org/packages/jwe-audit/", "name": "pqblocks-jwe-audit"}, {"@type": "ListItem", "position": 19, "url": "https://docs.pqblocks.org/packages/lint/", "name": "pqblocks-lint"}, {"@type": "ListItem", "position": 20, "url": "https://docs.pqblocks.org/packages/policy/", "name": "pqblocks-policy"}, {"@type": "ListItem", "position": 21, "url": "https://docs.pqblocks.org/packages/pqc-compat-registry/", "name": "pqblocks-pqc-compat-registry"}, {"@type": "ListItem", "position": 22, "url": "https://docs.pqblocks.org/packages/scan/", "name": "pqblocks-scan"}, {"@type": "ListItem", "position": 23, "url": "https://docs.pqblocks.org/packages/csr-pop/", "name": "pqblocks-csr-pop"}, {"@type": "ListItem", "position": 24, "url": "https://docs.pqblocks.org/packages/jwe/", "name": "pqblocks-jwe"}, {"@type": "ListItem", "position": 25, "url": "https://docs.pqblocks.org/packages/openpgp/", "name": "pqblocks-openpgp"}, {"@type": "ListItem", "position": 26, "url": "https://docs.pqblocks.org/packages/tls/", "name": "pqblocks-tls"}, {"@type": "ListItem", "position": 27, "url": "https://docs.pqblocks.org/packages/tls-interop/", "name": "pqblocks-tls-interop"}, {"@type": "ListItem", "position": 28, "url": "https://docs.pqblocks.org/packages/wire/", "name": "pqblocks-wire"}, {"@type": "ListItem", "position": 29, "url": "https://docs.pqblocks.org/packages/acvp/", "name": "pqblocks-acvp"}, {"@type": "ListItem", "position": 30, "url": "https://docs.pqblocks.org/packages/aq-cbom-ccf/", "name": "pqblocks-aq-cbom-ccf"}, {"@type": "ListItem", "position": 31, "url": "https://docs.pqblocks.org/packages/browser-pqc-verifier/", "name": "pqblocks-browser-pqc-verifier"}, {"@type": "ListItem", "position": 32, "url": "https://docs.pqblocks.org/packages/cbom-ccf/", "name": "pqblocks-cbom-ccf"}, {"@type": "ListItem", "position": 33, "url": "https://docs.pqblocks.org/packages/fips-check/", "name": "pqblocks-fips-check"}, {"@type": "ListItem", "position": 34, "url": "https://docs.pqblocks.org/packages/pqc-acvp-runner/", "name": "pqblocks-pqc-acvp-runner"}, {"@type": "ListItem", "position": 35, "url": "https://docs.pqblocks.org/packages/anneal-sa/", "name": "pqblocks-anneal-sa"}, {"@type": "ListItem", "position": 36, "url": "https://docs.pqblocks.org/packages/anneal-schedule/", "name": "pqblocks-anneal-schedule"}, {"@type": "ListItem", "position": 37, "url": "https://docs.pqblocks.org/packages/anneal-sqa/", "name": "pqblocks-anneal-sqa"}, {"@type": "ListItem", "position": 38, "url": "https://docs.pqblocks.org/packages/bifurcation/", "name": "pqblocks-bifurcation"}, {"@type": "ListItem", "position": 39, "url": "https://docs.pqblocks.org/packages/digital-anneal/", "name": "pqblocks-digital-anneal"}, {"@type": "ListItem", "position": 40, "url": "https://docs.pqblocks.org/packages/population-anneal/", "name": "pqblocks-population-anneal"}, {"@type": "ListItem", "position": 41, "url": "https://docs.pqblocks.org/packages/qiea/", "name": "pqblocks-qiea"}, {"@type": "ListItem", "position": 42, "url": "https://docs.pqblocks.org/packages/qubo/", "name": "pqblocks-qubo"}, {"@type": "ListItem", "position": 43, "url": "https://docs.pqblocks.org/packages/qubo-bench/", "name": "pqblocks-qubo-bench"}, {"@type": "ListItem", "position": 44, "url": "https://docs.pqblocks.org/packages/sparse-bifurcation/", "name": "pqblocks-sparse-bifurcation"}]}
---
<!-- GENERATED by scripts/gen_docs.py from data/catalog.json - do not edit by hand -->


# Package catalog

<div class="pqb-figure pqb-figure--large" data-figure="assemble" data-label="A core block and one loose block per package: as the pointer nears they slide into one branch per area."></div>

<p class="pqb-lead">Browse 44 packages for post-quantum cryptography and quantum-inspired optimization. Choose a package to see installation steps, examples and limitations.</p>

<div class="grid cards" markdown>

-   :material-cube-scan:{ .lg .middle } __[Software Development Kits](sdks.md)__ · 4 SDKs

    ---

    Compare SDKs for hybrid cryptography, certificate verification and conformance checks.

-   :material-shield-key-outline:{ .lg .middle } __[PQ cryptography](crypto.md)__ · 10 packages

    ---

    Use ML-KEM for key establishment and ML-DSA or SLH-DSA for signatures. Explore hybrid schemes, file encryption and signed tokens.

-   :material-radar:{ .lg .middle } __[Migration & readiness](migration.md)__ · 12 packages

    ---

    Scan source code for cryptography, generate a cryptographic bill of materials (CBOM) and check migration policies in continuous integration.

-   :material-transit-connection-variant:{ .lg .middle } __[Interoperability](interop.md)__ · 6 packages

    ---

    Explore hybrid TLS key exchange, build certificate requests and work with post-quantum keys and signatures in wire formats.

-   :material-check-decagram-outline:{ .lg .middle } __[Conformance](conformance.md)__ · 6 packages

    ---

    Check ML-KEM and ML-DSA implementations against NIST ACVP test vectors, verify certificate chains and compare CBOMs with published profiles.

-   :material-chart-bell-curve-cumulative:{ .lg .middle } __[Quantum-inspired](optimization.md)__ · 10 packages

    ---

    Model QUBO and Ising problems, run solvers such as simulated bifurcation on a CPU and compare results with classical baselines.

</div>

## :material-cube-scan: Software Development Kits (SDKs)

Choose an SDK by task and runtime.

| SDK | What it provides | Language & Runtime | Install |
|---|---|---|---|
| [`pqblocks-core`](core.md) | Post-quantum hybrid cryptography core SDK with C shared libraries and policy enforcement. | Python + Native C (`libpqblocks`) | `pip install pqblocks-core` |
| [`pqblocks-qse-sdk`](qse-sdk.md) | Post-quantum cryptography SDK for ML-KEM, ML-DSA, and SLH-DSA (FIPS 203/204/205) | Python (CLI & Library) | `pip install pqblocks-qse-sdk` |
| [`pqblocks-browser-pqc-verifier`](browser-pqc-verifier.md) | Post-quantum certificate and chain verifier for browsers and Node.js using ML-DSA/SLH-DSA from @noble/post-quantum. | JavaScript (Node.js) | `npm install @pqblocks/browser-pqc-verifier` |
| [`pqblocks-fips-check`](fips-check.md) | FIPS 203/204 boundary validator and hybrid key exchange (X25519 + ML-KEM-768) with ML-DSA-65 signatures and CBOM… | Python (CLI & Library) | `pip install pqblocks-fips-check` |

### Upcoming SDK Roadmap

These proposed SDKs are outside the published package count.

| Upcoming SDK | Target Runtime | Primary Role | Status |
|---|---|---|:---:|
| `pqc-cbom-cyclonedx-cli-sdk` | TypeScript & Python | Programmatic SDK for CycloneDX 1.6 CBOM generation and CNSA 2.0 readiness scoring. | In development |
| `pqc-attestation-sdk` | Python & Rust | Hardware enclave attestation quote verification and post-quantum token derivation. | Planned |

[Explore the complete SDK portfolio, architecture, and guides →](sdks.md){ .md-button }

## :material-view-grid-outline: Modular Building Blocks by Area

### :material-shield-key-outline: PQ cryptography

| Package | What it does | Install |
|---|---|---|
| [`pqblocks-core`](core.md) | Post-quantum hybrid cryptography core SDK with C shared libraries and policy enforcement. | `pip install pqblocks-core` |
| [`pqblocks-ct-verify`](ct-verify.md) | Post-quantum Certificate Transparency SCT verification SDK supporting ML-DSA-65 (FIPS 204) and SLH-DSA-SHA2-128s (FIPS… | `pip install pqblocks-ct-verify` |
| [`pqblocks-files`](files.md) | Hybrid post-quantum file encryption: ML-KEM-768 plus X25519 key encapsulation with chunked ChaCha20-Poly1305 in the… | `pip install pqblocks-files` |
| [`pqblocks-fips-dualmode`](fips-dualmode.md) | Dual-mode cryptographic abstraction switching between FIPS 140-3 classical crypto (ECDH/AES-GCM) and post-quantum… | `pip install pqblocks-fips-dualmode` |
| [`pqblocks-hybrid-cert-validator`](hybrid-cert-validator.md) | Composite X.509 hybrid certificate validator enforcing NSA CNSA 2.0 policy (RSA-3072 + ML-DSA-65) per… | `pip install pqblocks-hybrid-cert-validator` |
| [`pqblocks-jose`](jose.md) | Post-quantum hybrid JOSE library supporting ML-KEM and ML-DSA JWE and JWS tokens. | `pip install pqblocks-jose` |
| [`pqblocks-post-quantum-verify`](post-quantum-verify.md) | Verify ML-DSA signatures and dual-signed DSSE artifacts with pinned public keys. | `npm install @pqblocks/post-quantum-verify` |
| [`pqblocks-primitives`](primitives.md) | Integrated post-quantum cryptographic primitives (ML-KEM, ML-DSA, SLH-DSA, and hybrid schemes). | `pip install pqblocks-primitives` |
| [`pqblocks-qse-sdk`](qse-sdk.md) | Post-quantum cryptography SDK for ML-KEM, ML-DSA, and SLH-DSA (FIPS 203/204/205) | `pip install pqblocks-qse-sdk` |
| [`pqblocks-sigstore-ml-dsa`](sigstore-ml-dsa.md) | FIPS 204 ML-DSA verification and DSSE/Rekor protocol glue for Sigstore | `pip install pqblocks-sigstore-ml-dsa` |

### :material-radar: Migration & readiness

| Package | What it does | Install |
|---|---|---|
| [`pqblocks-agility`](agility.md) | Cryptographic Agility Readiness Scoring (CARS) and CI/CD regression firewall for CycloneDX 1.6 CBOM inventories. | `pip install pqblocks-agility` |
| [`pqblocks-binary-cbom`](binary-cbom.md) | Binary Deadline Cryptographic Bill of Materials (CBOM) SDK | `pip install pqblocks-binary-cbom` |
| [`pqblocks-cbom`](cbom.md) | CycloneDX 1.5 CBOM metadata enrichment engine injecting quantum-safe classifications and CNSA 2.0 compliance properties. | `pip install pqblocks-cbom` |
| [`pqblocks-cnsa-evidence`](cnsa-evidence.md) | CNSA 2.0 evidence pack generator for quantum-safe compliance, CBOM generation, and migration scheduling. | `pip install pqblocks-cnsa-evidence` |
| [`pqblocks-cnsa2-cbom-auditor`](cnsa2-cbom-auditor.md) | CycloneDX 1.6 Cryptographic Bill of Materials (CBOM) generator, validator, and comparator for NSA CNSA 2.0 and NIST… | `npm install @pqblocks/cnsa2-cbom-auditor` |
| [`pqblocks-cnsa2-pki-auditor`](cnsa2-pki-auditor.md) | X.509 certificate estate compliance auditor enforcing NSA CNSA 2.0 and NIST FIPS 203/204/205 post-quantum standards… | `npm install @pqblocks/cnsa2-pki-auditor` |
| [`pqblocks-crypto-deprecation`](crypto-deprecation.md) | Queryable cryptographic algorithm deprecation calendar for NIST SP 800-131A, NIST IR 8547, FIPS 203, and BSI TR-02102-1. | `pip install pqblocks-crypto-deprecation` |
| [`pqblocks-jwe-audit`](jwe-audit.md) | High-throughput JSON Web Encryption (JWE) cryptographic policy auditor enforcing CNSA 2.0 and NIST FIPS 203 PQC… | `pip install pqblocks-jwe-audit` |
| [`pqblocks-lint`](lint.md) | Static analysis for Python source that finds classical and post-quantum cryptographic primitives with a source-to-sink… | `pip install pqblocks-lint` |
| [`pqblocks-policy`](policy.md) | Policy-as-code engine for post-quantum cryptography compliance and CBOM verification. | `pip install pqblocks-policy` |
| [`pqblocks-pqc-compat-registry`](pqc-compat-registry.md) | A machine-readable registry of NIST post-quantum algorithm identifiers (FIPS 203/204/205 OIDs) for compliance tooling. | `npm install @pqblocks/pqc-compat-registry` |
| [`pqblocks-scan`](scan.md) | Cryptography inventory scanner: finds classical and post-quantum algorithms in source code or a TLS endpoint and… | `pip install pqblocks-scan` |

### :material-transit-connection-variant: Interoperability

| Package | What it does | Install |
|---|---|---|
| [`pqblocks-csr-pop`](csr-pop.md) | ML-KEM (FIPS 203) PKCS#10 Certificate Signing Request (CSR) generator with RFC 9883 Proof of Possession (PoP). | `pip install pqblocks-csr-pop` |
| [`pqblocks-jwe`](jwe.md) | Compact five-part wire format, with a serializer and structural parser, for hybrid ML-KEM-768 + X25519 JWE-style… | `pip install pqblocks-jwe` |
| [`pqblocks-openpgp`](openpgp.md) | Post-Quantum OpenPGP SDK per RFC 9980 and NIST FIPS 203/204/205 | `pip install pqblocks-openpgp` |
| [`pqblocks-tls`](tls.md) | Post-quantum hybrid TLS 1.3 handshake fuzzer and verification harness (X25519 + ML-KEM-768). | `pip install pqblocks-tls` |
| [`pqblocks-tls-interop`](tls-interop.md) | TLS 1.3 hybrid key exchange (X25519MLKEM768 / RFC 10024) endpoint probe, downgrade detector, and key material validator. | `pip install pqblocks-tls-interop` |
| [`pqblocks-wire`](wire.md) | Length-prefixed container format (PQCWF1) for ML-KEM ciphertexts and ML-DSA / SLH-DSA signatures, with thin wrappers… | `pip install pqblocks-wire` |

### :material-check-decagram-outline: Conformance

| Package | What it does | Install |
|---|---|---|
| [`pqblocks-acvp`](acvp.md) | Cross-implementation NIST ACVP conformance harness for FIPS 203 (ML-KEM) and FIPS 204 (ML-DSA). | `pip install pqblocks-acvp` |
| [`pqblocks-aq-cbom-ccf`](aq-cbom-ccf.md) | Validates Cryptographic Bills of Materials (CBOMs) against the Applied Quantum CBOM Profile and CCF Conformance… | `npm install @pqblocks/aq-cbom-ccf` |
| [`pqblocks-browser-pqc-verifier`](browser-pqc-verifier.md) | Post-quantum certificate and chain verifier for browsers and Node.js using ML-DSA/SLH-DSA from @noble/post-quantum. | `npm install @pqblocks/browser-pqc-verifier` |
| [`pqblocks-cbom-ccf`](cbom-ccf.md) | CycloneDX CBOM CCF conformance validator | `pip install pqblocks-cbom-ccf` |
| [`pqblocks-fips-check`](fips-check.md) | FIPS 203/204 boundary validator and hybrid key exchange (X25519 + ML-KEM-768) with ML-DSA-65 signatures and CBOM… | `pip install pqblocks-fips-check` |
| [`pqblocks-pqc-acvp-runner`](pqc-acvp-runner.md) | NIST FIPS 203 and 204 ACVP Known Answer Test runner and Wycheproof harness in Node.js. | `npm install @pqblocks/pqc-acvp-runner` |

### :material-chart-bell-curve-cumulative: Quantum-inspired

| Package | What it does | Install |
|---|---|---|
| [`pqblocks-anneal-sa`](anneal-sa.md) | Simulated Annealing heuristic solver for Ising and QUBO optimization problems. Quantum-inspired classical… | `pip install pqblocks-anneal-sa` |
| [`pqblocks-anneal-schedule`](anneal-schedule.md) | Quantum-inspired instance-adaptive simulated annealing with statistics-driven schedule generation for Ising and QUBO… | `pip install pqblocks-anneal-schedule` |
| [`pqblocks-anneal-sqa`](anneal-sqa.md) | Simulated Quantum Annealing (Path-Integral Monte Carlo via Suzuki-Trotter decomposition) heuristic solver for Ising… | `pip install pqblocks-anneal-sqa` |
| [`pqblocks-bifurcation`](bifurcation.md) | Simulated Bifurcation (ballistic and discrete) heuristic solver for Ising and QUBO problems. Quantum-inspired… | `pip install pqblocks-bifurcation` |
| [`pqblocks-digital-anneal`](digital-anneal.md) | Digital Annealer-style parallel-trial heuristic solver for Ising and QUBO optimization problems. Quantum-inspired… | `pip install pqblocks-digital-anneal` |
| [`pqblocks-population-anneal`](population-anneal.md) | Population Annealing Monte Carlo heuristic solver for Ising models and QUBO combinatorial optimization.… | `pip install pqblocks-population-anneal` |
| [`pqblocks-qiea`](qiea.md) | Quantum-Inspired Evolutionary Algorithm (QIEA) with Q-bit representations and quantum rotation gates for Ising and… | `pip install pqblocks-qiea` |
| [`pqblocks-qubo`](qubo.md) | Unified mathematical representation and converter library for Quadratic Unconstrained Binary Optimization (QUBO) and… | `pip install pqblocks-qubo` |
| [`pqblocks-qubo-bench`](qubo-bench.md) | Benchmarking harness and standard instance loaders for quantum-inspired optimization algorithms against classical… | `pip install pqblocks-qubo-bench` |
| [`pqblocks-sparse-bifurcation`](sparse-bifurcation.md) | Sparse Discrete Simulated Bifurcation (dSB) heuristic solver for large-scale Ising and QUBO combinatorial optimization. | `pip install pqblocks-sparse-bifurcation` |
