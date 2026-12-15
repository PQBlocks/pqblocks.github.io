---
title: "About PQBlocks: post-quantum packages and how to check them"
description: "What PQBlocks publishes, its status, how to check it and how it is governed: Apache-2.0 post-quantum packages for Python and JavaScript on PyPI and npm."
schema:
  "@context": "https://schema.org"
  "@type": "AboutPage"
  name: "About PQBlocks"
  url: "https://pqblocks.github.io/about/"
  inLanguage: "en"
  mainEntity:
    "@type": "Organization"
    "@id": "https://pqblocks.github.io/#org"
    name: "PQBlocks"
    url: "https://pqblocks.github.io/"
    logo: "https://pqblocks.github.io/assets/logo.svg"
    sameAs:
      - "https://github.com/PQBlocks"
      - "https://pypi.org/user/pqblocks/"
      - "https://www.npmjs.com/~pqblocks"
---

# About PQBlocks

<div class="pqb-about" markdown>

<div class="pqb-about__intro" markdown>

<p class="pqb-lead">PQBlocks publishes open-source packages for moving software to post-quantum cryptography, on PyPI and npm, under the Apache License 2.0. The packages are stable and ready to use.</p>

<div class="pqb-figure" data-figure="mark" data-label="The PQBlocks mark built as four blocks. Point at a block and it rises while the others settle."></div>

</div>

## Why you can check this

Each package page links to files in the package repository. Package repositories carry `EVIDENCE.md`, `SECURITY_NOTES.md`, `VERIFICATION_REPORT.md` and a `LICENSE` file. The [verification page](security/verification-reports.md) lists the full evidence set and what each file answers.

The [cryptography policy](https://github.com/PQBlocks/.github/blob/main/CRYPTO-POLICY.md) sets the rules for every package. It allows only standardised or peer-reviewed algorithms, binds to maintained libraries such as liboqs where possible, and uses official test vectors (NIST ACVP and KAT, Wycheproof) as the reference. The [security posture page](security/security-notes.md) states each rule.

Download totals come from PyPI and npm statistics. The [daily figures](assets/downloads.json) are published as raw JSON.

--8<-- "includes/downloads.md"

## Status

The [release history](releases.md) lists every version. Each package documents its scope and threat model in its `SECURITY_NOTES.md`.

## How to check a package

1. Open the [package catalogue](packages/index.md) and choose a package.
2. Read its `SECURITY_NOTES.md` for the threat model and the randomness source.
3. Read its `VERIFICATION_REPORT.md` for the verification results.
4. Run the code samples in the [recipes](recipes/index.md). Each recipe page shows the output it printed.
5. Check the [frequently asked questions](faq.md) for adoption and migration questions.

## Areas

Packages are grouped in five areas. Each area page lists its packages.

--8<-- "includes/areas-table.md"

## Principles

- **Standards first.** Packages implement standardised or peer-reviewed algorithms.
- **Hybrid where the protocol allows.** The policy requires that a downgrade to classical-only is explicit, never silent.
- **Separate packages.** Each package installs and versions on its own.
- **Readable by tools.** The site publishes [llms.txt](https://pqblocks.github.io/llms.txt). The [AI assistants page](ai/index.md) describes the MCP server and skills.

## Planned work

Next on the roadmap:

- Native SDKs and framework adapters
- Hosted readiness services
- Extended SDKs for further languages
- Verification testbeds and hardware integration

## Maintainers and governance

PQBlocks is maintained in the open in the [PQBlocks GitHub organisation](https://github.com/PQBlocks). The organisation's shared policies are public.

- [Contributing guide](https://github.com/PQBlocks/.github/blob/main/CONTRIBUTING.md)
- [Cryptography policy](https://github.com/PQBlocks/.github/blob/main/CRYPTO-POLICY.md)
- [Code of conduct](https://github.com/PQBlocks/.github/blob/main/CODE_OF_CONDUCT.md)
- [Support](https://github.com/PQBlocks/.github/blob/main/SUPPORT.md)
- [Security policy](https://github.com/PQBlocks/.github/blob/main/SECURITY.md)

To report a vulnerability, use private vulnerability reporting on the affected repository. Do not open a public issue. The targets are an acknowledgement within 3 working days, an initial assessment within 10 working days, and a fix with coordinated disclosure normally within 90 days, agreed with the reporter. See [how to report a vulnerability](security/security-notes.md#reporting-a-vulnerability).

## Where to find us

PQBlocks is published in the open and indexed by independent registries and directories. Each link below goes to a page you can check yourself.

<div class="pqb-find" markdown>

<div markdown>

### Source and packages

- [GitHub organisation](https://github.com/PQBlocks): source code, issues and releases.
- [PyPI](https://pypi.org/user/pqblocks/): the Python packages.
- [npm](https://www.npmjs.com/~pqblocks): the JavaScript packages.

</div>

<div markdown>

### MCP server directories

- [Glama](https://glama.ai/mcp/servers/PQBlocks/pqblocks-mcp): tools, quality score and a live inspector.
- [M8ven](https://m8ven.ai/mcp/pqblocks/pqblocks-mcp): listing and score.
- [mcpservers.org](https://mcpservers.org/servers/pqblocks/pqblocks-mcp): the Awesome MCP Servers directory.
- [TensorBlock MCP index](https://www.tensorblock.co/mcp/servers/github-pqblocks-pqblocks-mcp-359610b6): server profile on the TensorBlock site, also in [their GitHub list](https://github.com/TensorBlock/awesome-mcp-servers/blob/main/docs/developer-productivity--utilities.md).

</div>

<div markdown>

### Package checks by others

- [Socket](https://socket.dev/search?q=pqblocks&e=pypi): supply-chain analysis.
- [deps.dev](https://deps.dev/search?q=pqblocks): dependency and advisory data.
- [Snyk](https://security.snyk.io/vuln/pip?search=pqblocks&tab=packages): vulnerability database.
- [pepy.tech](https://pepy.tech/search?q=pqblocks): download statistics.

</div>

</div>

## Licence

PQBlocks code is released under the Apache License 2.0.

</div>
