### PQ cryptography

- [hybrid-sdk](https://github.com/PQBlocks/hybrid-sdk): Post-quantum hybrid cryptography core SDK with C shared libraries and policy enforcement.
- [hybrid-file-encryption](https://github.com/PQBlocks/hybrid-file-encryption): Hybrid post-quantum file encryption: ML-KEM-768 plus X25519 key encapsulation with chunked ChaCha20-Poly1305 in the pfsh v1 format.
- [fips-dualmode](https://github.com/PQBlocks/fips-dualmode): Dual-mode cryptographic abstraction switching between FIPS 140-3 classical crypto (ECDH/AES-GCM) and post-quantum crypto (ML-KEM/ML-DSA).
- [hybrid-cert-validator](https://github.com/PQBlocks/hybrid-cert-validator): Composite X.509 hybrid certificate validator enforcing NSA CNSA 2.0 policy (RSA-3072 + ML-DSA-65) per draft-ietf-lamps-pq-composite-keys.
- [hybrid-jose](https://github.com/PQBlocks/hybrid-jose): Post-quantum hybrid JOSE library supporting ML-KEM and ML-DSA JWE and JWS tokens.
- [fips-pqc-primitives](https://github.com/PQBlocks/fips-pqc-primitives): Integrated post-quantum cryptographic primitives (ML-KEM, ML-DSA, SLH-DSA, and hybrid schemes).
- [pqblock-qse-sdk](https://github.com/PQBlocks/pqblock-qse-sdk): Post-quantum cryptography SDK for ML-KEM, ML-DSA, and SLH-DSA (FIPS 203/204/205)
- [sigstore-ml-dsa](https://github.com/PQBlocks/sigstore-ml-dsa): FIPS 204 ML-DSA verification and DSSE/Rekor protocol glue for Sigstore

### Migration & readiness

- [crypto-agility](https://github.com/PQBlocks/crypto-agility): Cryptographic Agility Readiness Scoring (CARS) and CI/CD regression firewall for CycloneDX 1.6 CBOM inventories.
- [binary-deadline-cbom](https://github.com/PQBlocks/binary-deadline-cbom): Binary Deadline Cryptographic Bill of Materials (CBOM) SDK
- [cbom-enricher](https://github.com/PQBlocks/cbom-enricher): CycloneDX 1.5 CBOM metadata enrichment engine injecting quantum-safe classifications and CNSA 2.0 compliance properties.
- [cnsa-evidence-pack](https://github.com/PQBlocks/cnsa-evidence-pack): CNSA 2.0 evidence pack generator for quantum-safe compliance, CBOM generation, and migration scheduling.
- [cnsa2-cbom-auditor](https://github.com/PQBlocks/cnsa2-cbom-auditor): CycloneDX 1.6 Cryptographic Bill of Materials (CBOM) generator, validator, and comparator for NSA CNSA 2.0 and NIST PQC migration standards.
- [cnsa2-pki-auditor](https://github.com/PQBlocks/cnsa2-pki-auditor): X.509 certificate estate compliance auditor enforcing NSA CNSA 2.0 and NIST FIPS 203/204/205 post-quantum standards with SARIF and CycloneDX 1.6 CBOM output.
- [crypto-deprecation](https://github.com/PQBlocks/crypto-deprecation): Queryable cryptographic algorithm deprecation calendar for NIST SP 800-131A, NIST IR 8547, FIPS 203, and BSI TR-02102-1.
- [jwe-policy-auditor](https://github.com/PQBlocks/jwe-policy-auditor): High-throughput JSON Web Encryption (JWE) cryptographic policy auditor enforcing CNSA 2.0 and NIST FIPS 203 PQC standards.
- [pqc-lint](https://github.com/PQBlocks/pqc-lint): Static analysis for Python source that finds classical and post-quantum cryptographic primitives with a source-to-sink taint pass and reports them as a CycloneDX 1.6 CBOM or a SARIF 2.1.0 log.
- [crypto-policy-engine](https://github.com/PQBlocks/crypto-policy-engine): Policy-as-code engine for post-quantum cryptography compliance and CBOM verification.
- [pqc-compat-registry](https://github.com/PQBlocks/pqc-compat-registry): A machine-readable registry of NIST post-quantum algorithm identifiers (FIPS 203/204/205 OIDs) for compliance tooling.
- [cbom-scanner](https://github.com/PQBlocks/cbom-scanner): Cryptography inventory scanner: finds classical and post-quantum algorithms in source code or a TLS endpoint and writes a CycloneDX 1.6 CBOM, a SARIF 2.1.0 report and a readiness grade.

### Interoperability

- [mlkem-csr-pop](https://github.com/PQBlocks/mlkem-csr-pop): ML-KEM (FIPS 203) PKCS#10 Certificate Signing Request (CSR) generator with RFC 9883 Proof of Possession (PoP).
- [hybrid-jwe](https://github.com/PQBlocks/hybrid-jwe): Compact five-part wire format, with a serializer and structural parser, for hybrid ML-KEM-768 + X25519 JWE-style tokens; it performs no encryption itself.
- [tls-hybrid-fuzzer](https://github.com/PQBlocks/tls-hybrid-fuzzer): Post-quantum hybrid TLS 1.3 handshake fuzzer and verification harness (X25519 + ML-KEM-768).
- [tls-hybrid-interop](https://github.com/PQBlocks/tls-hybrid-interop): TLS 1.3 hybrid key exchange (X25519MLKEM768 / RFC 10024) endpoint probe, downgrade detector, and key material validator.
- [pqc-wireformat](https://github.com/PQBlocks/pqc-wireformat): Length-prefixed container format (PQCWF1) for ML-KEM ciphertexts and ML-DSA / SLH-DSA signatures, with thin wrappers over liboqs-python and pyca/cryptography; it implements no primitive itself.

### Conformance

- [acvp-conformance](https://github.com/PQBlocks/acvp-conformance): Cross-implementation NIST ACVP conformance harness for FIPS 203 (ML-KEM) and FIPS 204 (ML-DSA).
- [aq-cbom-ccf](https://github.com/PQBlocks/aq-cbom-ccf): Validates Cryptographic Bills of Materials (CBOMs) against the Applied Quantum CBOM Profile and CCF Conformance Statement
- [browser-pqc-verifier](https://github.com/PQBlocks/browser-pqc-verifier): Post-quantum certificate and chain verifier for browsers and Node.js using ML-DSA/SLH-DSA from @noble/post-quantum.
- [cbom-ccf](https://github.com/PQBlocks/cbom-ccf): CycloneDX CBOM CCF conformance validator
- [fips-boundary-validator](https://github.com/PQBlocks/fips-boundary-validator): FIPS 203/204 boundary validator and hybrid key exchange (X25519 + ML-KEM-768) with ML-DSA-65 signatures and CBOM reporting.
- [pqc-acvp-runner](https://github.com/PQBlocks/pqc-acvp-runner): NIST FIPS 203 and 204 ACVP Known Answer Test runner and Wycheproof harness in Node.js.

### Quantum-inspired

- [simulated-annealing](https://github.com/PQBlocks/simulated-annealing): Simulated Annealing heuristic solver for Ising and QUBO optimization problems. Quantum-inspired classical optimization, not cryptography.
- [annealing-schedule](https://github.com/PQBlocks/annealing-schedule): Quantum-inspired instance-adaptive simulated annealing with statistics-driven schedule generation for Ising and QUBO optimization problems. Quantum-inspired classical optimization, not cryptography.
- [simulated-quantum-annealing](https://github.com/PQBlocks/simulated-quantum-annealing): Simulated Quantum Annealing (Path-Integral Monte Carlo via Suzuki-Trotter decomposition) heuristic solver for Ising and QUBO optimization. Quantum-inspired classical optimization, not cryptography.
- [simulated-bifurcation](https://github.com/PQBlocks/simulated-bifurcation): Simulated Bifurcation (ballistic and discrete) heuristic solver for Ising and QUBO problems. Quantum-inspired classical optimization, not cryptography.
- [digital-annealing](https://github.com/PQBlocks/digital-annealing): Digital Annealer-style parallel-trial heuristic solver for Ising and QUBO optimization problems. Quantum-inspired classical optimization, not cryptography.
- [population-annealing](https://github.com/PQBlocks/population-annealing): Population Annealing Monte Carlo heuristic solver for Ising models and QUBO combinatorial optimization. Quantum-inspired classical optimization, not cryptography.
- [quantum-inspired-evolutionary](https://github.com/PQBlocks/quantum-inspired-evolutionary): Quantum-Inspired Evolutionary Algorithm (QIEA) with Q-bit representations and quantum rotation gates for Ising and QUBO optimization problems. Quantum-inspired classical optimization, not cryptography.
- [qubo-core](https://github.com/PQBlocks/qubo-core): Unified mathematical representation and converter library for Quadratic Unconstrained Binary Optimization (QUBO) and Ising formulations.
- [qubo-benchmark-harness](https://github.com/PQBlocks/qubo-benchmark-harness): Benchmarking harness and standard instance loaders for quantum-inspired optimization algorithms against classical baselines.
- [sparse-bifurcation](https://github.com/PQBlocks/sparse-bifurcation): Sparse Discrete Simulated Bifurcation (dSB) heuristic solver for large-scale Ising and QUBO combinatorial optimization.
