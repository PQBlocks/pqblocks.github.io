??? pqb-faq "What is PQBlocks?"

    PQBlocks is an open-source ecosystem for quantum technology. Its [package catalog](packages/index.md) includes post-quantum cryptography libraries, tools for planning and testing a migration, and quantum-inspired optimization software that runs on classical computers. Use the [Crypto Atlas](https://github.com/PQBlocks/crypto-atlas) to look up algorithms or the [quantum-inspired index](https://github.com/PQBlocks/quantum-inspired-index) to compare methods.

??? pqb-faq "Which PQBlocks package should I start with?"

    For a migration, run [`pqblocks-scan`](packages/scan.md) locally to find uses of RSA and elliptic-curve cryptography in source code. For key establishment or signatures, start with [`pqblocks-primitives`](packages/primitives.md). For optimization, try the [Max-Cut example](recipes/qubo-maxcut.md) with `pqblocks-bifurcation`.

??? pqb-faq "Does PQBlocks support JavaScript, TypeScript, and web browsers?"

    Yes. [`@pqblocks/browser-pqc-verifier`](packages/browser-pqc-verifier.md) verifies post-quantum X.509 certificate chains in browsers and Node.js. See the [JavaScript example](recipes/browser-verification.md) and check each package for its supported runtimes.

??? pqb-faq "Are PQBlocks packages FIPS validated?"

    No. PQBlocks does not claim FIPS 140-3 validation for any package. Passing algorithm test vectors does not validate a cryptographic module. Read the [security notes](security/security-notes.md) for the scope and limits of testing.

??? pqb-faq "What is post-quantum cryptography?"

    Post-quantum cryptography (PQC) is public-key cryptography designed to stay secure against an attacker with a large quantum computer. It runs on today's ordinary computers. NIST standardised the first algorithms in August 2024: ML-KEM (FIPS 203) for key establishment, and ML-DSA (FIPS 204) and SLH-DSA (FIPS 205) for digital signatures. They replace RSA, Diffie–Hellman and elliptic-curve cryptography, which Shor's algorithm would break.

??? pqb-faq "When do we need to migrate to post-quantum cryptography?"

    Start by inventorying where you use cryptography and how long the data must remain confidential. Prioritize systems that protect long-lived data or take years to upgrade. Deadlines depend on the algorithm and the requirements that apply to your systems. See the [transition map](https://pqblocks.org/transition-map/) for dates and sources.

??? pqb-faq "Should I use hybrid or pure post-quantum cryptography?"

    Follow the requirements of your protocol and deployment. A hybrid scheme combines a classical algorithm with a post-quantum one, as in the [X25519 and ML-KEM example](recipes/hybrid-kem.md). Check that both peers support the chosen mode and test how they handle negotiation failures.

??? pqb-faq "How do AI coding assistants use PQBlocks?"

    Add the [`pqblocks-mcp`](ai/mcp.md) server to Claude Code, Cursor or any MCP client. It recommends a package for a task, returns its install line and a quickstart executed against the real package, and flags quantum-vulnerable algorithms in pasted code. The [Claude skill and Cursor rules](ai/skills.md) give the same guidance without a server, and [`llms.txt`](llms.txt) and [`llms-full.txt`](llms-full.txt) give agents the whole catalog in one file.

[All questions](faq.md){ .md-button }
