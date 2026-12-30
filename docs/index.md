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

Use PQBlocks libraries to exchange keys, find cryptography in your code or solve an optimization problem on a CPU. These guides show what to install, what to expect and how to check the result.

[Find a package :material-arrow-down:](#packages-by-area){ .md-button .md-button--primary }
[Python examples](#python-examples)

</div>

<div class="pqb-exchange">
<div class="exchange-title">
<strong>How ML-KEM shares a secret</strong>
<select aria-label="ML-KEM parameter set" disabled>
<option data-key="800" data-ct="768">ML-KEM-512</option>
<option data-key="1184" data-ct="1088" selected>ML-KEM-768</option>
<option data-key="1568" data-ct="1568">ML-KEM-1024</option>
</select>
</div>
<div class="exchange-plot" aria-live="polite">
<div class="exchange-peers"><b>Recipient</b><b>Sender</b></div>
<div class="exchange-leg">Public key <b>1,184 bytes</b><i aria-hidden="true"></i></div>
<div class="exchange-leg exchange-return">Ciphertext <b>1,088 bytes</b><i aria-hidden="true"></i></div>
<div class="exchange-peers"><span>Derives 32 bytes</span><span>Derives 32 bytes</span></div>
<div class="exchange-sum"><strong>2,272 bytes</strong> exchanged before framing</div>
</div>
<p>The secret stays local. The recipient uses a private key to recover the same 32 bytes that the sender derived.</p>
<a href="https://pqblocks.org/algorithms/ml-kem/">See the FIPS 203 sizes and TLS example</a>
</div>
</div>

## Find a package by task { #packages-by-area }

--8<-- "includes/home-finder.md"

[Choose by use case](choose.md) · [Full catalog](packages/index.md) · [Compare SDKs](packages/sdks.md) · [Download JSON](catalog.json)

## Run an example in Python { #python-examples }

<div class="pqb-workbench" markdown>
<div markdown>

### What should I see?

Use Python 3.11 or newer in a virtual environment. Run the install command in a terminal, then run the Python block locally.

- **ML-KEM** checks that two parties derived identical secrets. Install [liboqs](packages/primitives.md#install) first.
- **Source scan** identifies a cryptographic import and reports its line number. Review each match in context.
- **Max-Cut** splits four nodes into two groups. The goal is to put as many connected pairs as possible in different groups.

[See all Python and JavaScript recipes](recipes/index.md)

</div>
<div class="pqb-example" markdown>

### Install and run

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
    from pqblocks_qubo import load_maxcut, to_qubo

    edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    model = to_qubo(load_maxcut(edges))
    print(model.energy({0: 0, 1: 1, 2: 0, 3: 1}))
    ```

    Expect `-4.0`. Each edge that crosses the cut contributes −1 to this model’s energy. [Compare a solver with brute force](recipes/qubo-maxcut.md)

</div>
</div>

<div class="pqb-cut" markdown>
<div markdown>

## Can you cut all four edges?

Select a node to switch it between group A and group B. An edge counts when its endpoints belong to different groups. The solid lines show which edges count.

For this four-edge cycle, energy equals the negative of the cut size. The browser calculates the score directly. You can check it with [pqblocks-qubo](packages/qubo.md) on a CPU.

[Try the six-node solver recipe](recipes/qubo-maxcut.md)

</div>
<div class="cut-demo">
<div class="cut-stage" role="group" aria-label="Four-node cycle. Select a node to switch groups.">
<svg viewBox="0 0 240 120" aria-hidden="true">
<path d="M0 0H240"/><path class="crosses" d="M240 0V120"/><path d="M240 120H0"/><path class="crosses" d="M0 120V0"/>
</svg>
<button type="button" disabled data-side="A" aria-label="0 · A, node 0 in group A">0 · A</button>
<button type="button" disabled data-side="A" aria-label="1 · A, node 1 in group A">1 · A</button>
<button type="button" disabled data-side="B" aria-label="2 · B, node 2 in group B">2 · B</button>
<button type="button" disabled data-side="B" aria-label="3 · B, node 3 in group B">3 · B</button>
</div>
<div class="cut-readout"><output>2 of 4 edges · Energy −2</output><button type="button" hidden>Reset</button></div>
</div>
</div>

<div class="pqb-paths" markdown>
<div markdown>

## Integrate cryptography { #integrate-cryptography }

[Encrypt a file](recipes/encrypt-files.md), [sign a token in Python](recipes/jwt-ml-dsa.md) or [verify a certificate chain in JavaScript](recipes/browser-verification.md). Compare [SDKs](packages/sdks.md) by runtime and native dependencies.

</div>
<div markdown>

## Plan a migration { #plan-a-migration }

[Find RSA and ECC in source](recipes/crypto-audit.md) and build a cryptographic bill of materials. Review matches and resolve scan errors before [applying a policy in CI](packages/policy.md). A scan can miss algorithms chosen at runtime.

Found a reference to P-256? Identify whether the system uses it for [signatures](answers/ecdsa-p256.md) or [key agreement](answers/diffie-hellman.md) before choosing a replacement. The [migration answers](answers/index.md) explain how to record that distinction.

</div>
<div markdown>

## Reproduce a result { #reproduce-a-result }

Pick a [release](releases.md), follow the [verification procedure](security/verification-reports.md#reproduce-it-yourself) and compare your output with the package report. Project tests do not establish certification. Check [security limits](security/security-notes.md) before deployment.

</div>
</div>

## Reuse the data

Use the [package catalog](catalog.json) to inspect names, versions, example code and source links. For an assistant, start with the [text index](llms.txt), [quickstart collection](llms-full.txt) or [MCP server](ai/mcp.md).

## Explore PQBlocks

- **Algorithm guides.** Use the [algorithm reference](https://pqblocks.org/algorithms/) to look up [ML-KEM](https://pqblocks.org/algorithms/ml-kem/) for key establishment or compare [ML-DSA](https://pqblocks.org/algorithms/ml-dsa/) and [SLH-DSA](https://pqblocks.org/algorithms/slh-dsa/) for signatures.
- **Migration timelines.** Follow the [transition map](https://pqblocks.org/transition-map/) and check [deadlines and primary sources](answers/index.md) for the policy that applies to your system.
- **Optimization research.** Explore [quantum software](https://pqblocks.org/quantum-software/) and [benchmark QUBO and Ising solvers](packages/qubo-bench.md) against classical baselines.

[Glossary](glossary.md) · [FAQ](faq.md) · [Security and verification](security/index.md) · [AI assistant setup](ai/index.md)

</div>
