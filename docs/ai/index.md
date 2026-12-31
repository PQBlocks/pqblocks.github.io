---
title: "Using PQBlocks with AI coding assistants"
description: "Look up exact Python, npm and Rust package names, check the API against examples and connect a coding assistant to PQBlocks documentation."
---

# Using PQBlocks with AI coding assistants

<div class="pqb-figure" data-figure="hub" data-label="A hub with tiles on dashed links: the tile under the pointer rises and its link turns solid."></div>

<p class="pqb-lead">A release verifier needs the right signature format, a trusted key and a library that runs in your environment. Start with those constraints when asking a coding assistant for an implementation.</p>

## Choose a package by task and runtime

| Your input | Package guide | Check before using it |
|---|---|---|
| A signed release in JavaScript | [`@pqblocks/post-quantum-verify`](../packages/post-quantum-verify.md) | Confirm the signing format and pin the expected public keys. |
| A release manifest in Rust | [`pqblocks-verify`](../packages/rust/verify.md) | Check whether the policy requires both Ed25519 and ML-DSA. |
| A DER public key in Rust | [`pqblocks-spki`](../packages/rust/spki.md) | Extract the SubjectPublicKeyInfo field before calling the parser. |
| A binary optimization model in Python | [`pqblocks-qubo`](../packages/qubo.md) | Compare energies with the conversion offset included. |

## Look up a dependency before writing code

The [package lookup](../packages.json) uses the exact registry name as its key, including the npm scope. This example reads public metadata without installing anything.

```python
import json
from urllib.request import urlopen

with urlopen("https://docs.pqblocks.org/packages.json", timeout=10) as response:
    packages = json.load(response)
entry = packages["@pqblocks/post-quantum-verify"]
print(entry["version"], entry["guide"], entry["registry"])
```

Compare the catalog version with your lockfile. An unpinned installation command may resolve a newer release. Open the linked guide for the API and platform requirements. For Python and npm, [catalog.json](../catalog.json) also includes the quickstart and its verification fields. For Rust, use the versioned API reference linked in each guide. Review example code before running it.

<div class="grid cards" markdown>

-   :material-connection:{ .lg .middle } __[MCP server](mcp.md)__

    ---

    `pqblocks-mcp` gives Claude Code, Cursor and any MCP client four tools: recommend a package, get its executed quickstart, check code for quantum-vulnerable algorithms, list the catalog.

-   :material-head-cog-outline:{ .lg .middle } __[Claude skill and Cursor rules](skills.md)__

    ---

    Drop-in guidance with no server: a Claude skill with one reference file per package, a Cursor rule and an `AGENTS.md` template.

-   :material-file-document-multiple-outline:{ .lg .middle } __[llms.txt and llms-full.txt](../llms.txt)__

    ---

    The whole catalog for agents that read the web: [`llms.txt`](../llms.txt) is the index, [`llms-full.txt`](../llms-full.txt) adds every quickstart and recipe.

-   :material-file-code-outline:{ .lg .middle } __AGENTS.md in every repository__

    ---

    Each package repository ships its own `AGENTS.md` with correct imports and pitfalls, so an agent working inside the repo has it too.

</div>

## Which one should I use?

| You use | Set up | What the agent gets |
|---|---|---|
| Claude Code, Claude Desktop, Cursor, Windsurf, any MCP client | [MCP server](mcp.md) | Live tools: recommendation, executed quickstarts, code check |
| Claude Code without a server | [Claude skill](skills.md#claude-skill) | Rules, task-to-package table, per-package reference |
| Cursor without a server | [Cursor rule](skills.md#cursor-rule) | Rules and task table, applied when crypto code is touched |
| Any other agent (Copilot, Codex, Gemini, Aider) | [`AGENTS.md` template](skills.md#agentsmd-template) | Rules and task table in the project root |

## Example request for a coding assistant

```text
I need to verify an ML-DSA signature in a browser. Look up
@pqblocks/post-quantum-verify in https://docs.pqblocks.org/packages.json.
Compare its guide with the version in my lockfile. Identify the exact bytes
to verify and where the trusted public key comes from. Show a passing test
and one that rejects an altered message. If the API does not support the
input format, explain the mismatch before proposing a dependency.
```
