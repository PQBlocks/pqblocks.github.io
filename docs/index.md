---
title: "Post-quantum cryptography and QUBO examples"
description: "Run ML-KEM in Python, scan code for cryptography or model Max-Cut as a QUBO. Find PQBlocks packages, integration recipes and reproducible verification reports."
hide:
  - navigation
  - toc
---

<div class="pqb-home" markdown>

<div class="pqb-hero" markdown>
<div class="pqb-hero__text" markdown>

# PQBlocks documentation

Use post-quantum cryptography in an application, inventory the algorithms in your code or try quantum-inspired optimization on a CPU.

[Choose a package :material-arrow-right:](choose.md){ .md-button .md-button--primary }
[Browse recipes](recipes/index.md)

</div>
<div class="pqb-example" markdown>

## Try it in Python 3.11+ { #python-examples }

=== "ML-KEM"

    Establish a shared secret with ML-KEM-768. This example requires [liboqs](packages/primitives.md#install).

    ```bash
    pip install pqblocks-primitives
    ```

    ```python
    import pqblocks_primitives as pq

    pk, sk = pq.kem_keygen("768")
    ct, sent = pq.kem_encaps(pk, "768")
    received = pq.kem_decaps(sk, ct, "768")
    print(sent == received, len(received))
    ```

    Expect `True 32`. Both sides derived the same 32-byte secret. [Add X25519](recipes/hybrid-kem.md)

=== "Source scan"

    Look for an algorithm in a Python snippet without executing the snippet.

    ```bash
    pip install pqblocks-scan
    ```

    ```python
    from pqblocks_scan.discovery import Discovery

    src = "from pqcrypto.kem import ml_kem_768"
    scan = Discovery().discover_source(src, "demo.py")
    for asset in scan.assets:
        print(asset.algorithm, asset.line_number)
    ```

    Expect `ML-KEM-768 1`. Try prefixing the import with `#`. Even comments can match. [Review scan limits](packages/scan.md)

=== "Max-Cut"

    Score an alternating partition of a four-node cycle using a QUBO model.

    ```bash
    pip install pqblocks-qubo
    ```

    ```python
    import networkx as nx
    from pqblocks_qubo import load_maxcut, to_qubo

    graph = nx.cycle_graph(4)
    model = to_qubo(load_maxcut(graph))
    print(model.energy({0: 0, 1: 1, 2: 0, 3: 1}))
    ```

    Expect `-2.0` for the model energy. All four edges cross the cut. [Compare a solver with brute force](recipes/qubo-maxcut.md)

</div>
</div>

<div class="pqb-paths" markdown>
<div markdown>

## :material-key-outline: Integrate cryptography

[Encrypt a file](recipes/encrypt-files.md), [sign a token in Python](recipes/jwt-ml-dsa.md) or [verify a certificate chain in JavaScript](recipes/browser-verification.md). Compare [SDKs](packages/sdks.md) by runtime and native dependencies.

</div>
<div markdown>

## :material-radar: Plan a migration

[Find RSA and ECC in source](recipes/crypto-audit.md) and build a cryptographic bill of materials. Review matches and resolve scan errors before [applying a policy in CI](packages/policy.md). A scan can miss algorithms chosen at runtime.

</div>
<div markdown>

## :material-flask-outline: Reproduce a result

Pick a [release](releases.md), follow the [verification procedure](security/verification-reports.md#reproduce-it-yourself) and compare your output with the package report. Project tests do not establish certification. Check [security limits](security/security-notes.md) before deployment.

</div>
</div>

## Packages by area

--8<-- "includes/areas-table.md"

[Full catalog](packages/index.md) · [Download JSON](catalog.json) · [Text index](llms.txt) · [Quickstarts for AI assistants](llms-full.txt) · [MCP server](ai/mcp.md)

## Explore PQBlocks

- **Algorithm guides.** Use the [algorithm reference](https://pqblocks.org/algorithms/) to look up [ML-KEM](https://pqblocks.org/algorithms/ml-kem/) for key establishment or compare [ML-DSA](https://pqblocks.org/algorithms/ml-dsa/) and [SLH-DSA](https://pqblocks.org/algorithms/slh-dsa/) for signatures.
- **Migration timelines.** Follow the [transition map](https://pqblocks.org/transition-map/) and check [deadlines and primary sources](answers/index.md) for the policy that applies to your system.
- **Optimization research.** Explore [quantum software](https://pqblocks.org/quantum-software/) and [benchmark QUBO and Ising solvers](packages/qubo-bench.md) against classical baselines.

[Glossary](glossary.md) · [FAQ](faq.md) · [Security and verification](security/index.md) · [AI assistant setup](ai/index.md)

</div>
