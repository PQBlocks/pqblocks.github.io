---
title: "About PQBlocks: post-quantum packages, status and limits"
description: "What PQBlocks publishes, how to check it and what it does not claim: Apache-2.0 post-quantum packages for Python and JavaScript on PyPI and npm."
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

<p class="pqb-lead">PQBlocks publishes open-source packages for moving software to post-quantum cryptography, on PyPI and npm, under the Apache License 2.0. The packages are stable and ready to use. Their versions are early and none is FIPS 140-3 validated.</p>

## Why you can check this

Each package page links to files in the package repository. Package repositories carry `EVIDENCE.md`, `SECURITY_NOTES.md`, `VERIFICATION_REPORT.md` and a `LICENSE` file. The [verification page](security/verification-reports.md) lists the full evidence set and what each file answers.

The [cryptography policy](https://github.com/PQBlocks/.github/blob/main/CRYPTO-POLICY.md) sets the rules for every package. It allows only standardised or peer-reviewed algorithms, binds to maintained libraries such as liboqs where possible, and uses official test vectors (NIST ACVP and KAT, Wycheproof) as the reference. The [security posture page](security/security-notes.md) states each rule.

Download totals come from PyPI and npm statistics. They count downloads, not users. The [daily figures](assets/downloads.json) are published as raw JSON.

--8<-- "includes/downloads.md"

## Status and limits

Most packages are at version 0.1.x. A few are newer. The [release history](releases.md) lists every version.

!!! warning "What PQBlocks does not claim"

    - No package is FIPS 140-3 or CMVP validated.
    - The PQBlocks security policy states that packages are self-verified and have not been externally audited.
    - Constant-time behaviour of primitives comes from the underlying library. Python glue code is not constant-time.
    - Power and electromagnetic side channels are out of scope.
    - The quantum-inspired packages are classical optimisation algorithms, not cryptography. They make no security claims.

## How to check a package

1. Open the [package catalogue](packages/index.md) and choose a package.
2. Read its `SECURITY_NOTES.md` for the threat model, randomness source and known limits.
3. Read its `VERIFICATION_REPORT.md` for the results, the defects found and the known limits.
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

These items are plans, not releases. None has a date.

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

To report a vulnerability, use private vulnerability reporting on the affected repository. Do not open a public issue. The targets are an acknowledgement within 3 working days, an initial assessment within 10 working days, and a fix with coordinated disclosure normally within 90 days, agreed with the reporter. During the 0.x series only the latest minor release of each package receives security fixes. See [how to report a vulnerability](security/security-notes.md#reporting-a-vulnerability).

## Where to find us

- [GitHub organisation](https://github.com/PQBlocks): source code and issues.
- [PyPI](https://pypi.org/user/pqblocks/): the Python packages.
- [npm](https://www.npmjs.com/~pqblocks): the JavaScript packages.
- [Glama](https://glama.ai/mcp/servers/PQBlocks/pqblocks-mcp) and [M8ven](https://m8ven.ai/mcp/pqblocks/pqblocks-mcp): listings of the MCP server.

## Licence

PQBlocks code is released under the Apache License 2.0.

</div>
