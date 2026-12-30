---
title: How to encrypt files with a post-quantum key in Python
description: Encrypt files to an ML-KEM-768 + X25519 hybrid public key with passphrase-sealed key files using pqblocks-files. Complete, tested code.
---

# How to encrypt files with a post-quantum key in Python

<p class="pqb-lead">Create a hybrid ML-KEM-768 + X25519 key pair, store it on disk with the private key sealed under a passphrase, encrypt a file to the public key and decrypt it again. Uses <code>pqblocks-files</code>.</p>

## What this example protects

If a backup must stay confidential for years, someone who copies the encrypted archive today may still have it after you rotate your keys. That is the [harvest now, decrypt later](../glossary.md#harvest-now-decrypt-later) concern. Here, ML-KEM-768 and X25519 protect a random file key. ChaCha20-Poly1305 encrypts the contents in authenticated 64 KiB chunks.

Anyone with the public key can create a valid file. Verify the recipient's public key through a trusted channel before sending the file. If you also need proof of who sent it, plan a separate [signature verification](../glossary.md#digital-signature) step.

## Install

```bash
pip install git+https://github.com/PQBlocks/hybrid-file-encryption
```

Use Python 3.11 or later. The Python package needs the [liboqs](https://openquantumsafe.org/liboqs/) shared library for ML-KEM. If it is outside the system library path, set `OQS_LIB_PATH` to the library file before starting Python. Check the [installation notes](../packages/files.md#install) for details.

## Complete working code

```python title="encrypt_files.py"
--8<-- "recipes/code/encrypt_files.py"
```

The program uses a temporary directory and deletes the keys and encrypted report on exit. Run it with normal Python settings so the round-trip assertion executes. A successful run prints the following line.

```text
encrypted 31000 bytes and decrypted them back: OK
```

## How it works

1. `keygen()` creates one ML-KEM-768 and one X25519 key pair.
2. `save_private_key` seals the private half with scrypt and a random salt and writes it with mode `0600`.
3. `encrypt` draws a fresh random file key, wraps it for each recipient with **both** algorithms, and encrypts the content in authenticated chunks. Several recipients can be listed.
4. By default, `decrypt` rejects a file if this recipient can open it only with X25519. Passing `require_pq=False` explicitly permits classical-only recovery.

## How to test a restore

For a multi-chunk test, change the repeat count in `report` from `1000` to `3000`. The expected size is 93,000 bytes, which crosses the 65,536-byte boundary. Repeat the test with a second recipient before relying on a recovery key.

| What you observe | What to check |
|---|---|
| The private key fails to load | A wrong passphrase and a damaged key file can both raise `ValueError`. Check the key backup as well as the passphrase. |
| Decryption raises `ClassicalOnlyRejected` | The recipient has only a classical wrapping. Confirm who created the file and how it was encrypted before changing policy. |
| A large restore runs out of memory | The file format uses chunks, but this Python API buffers the whole input and output. Limit input size before reading it. |

For real archives, keep the private key and its passphrase recoverable through separate protected channels. Test a restore with the stored key and compare the entire recovered file with the original before deleting any source data.

## Things to know

- The [security notes](https://github.com/PQBlocks/hybrid-file-encryption/blob/main/SECURITY_NOTES.md) document the visible metadata, memory limitations and lack of an external audit.
- Never hard-code the passphrase. Prompt for it or read it from a secret store.
- A command-line interface ships with the package; see its [README](https://github.com/PQBlocks/hybrid-file-encryption#readme).

## Related

- [`pqblocks-files`](../packages/files.md) · [Hybrid X25519 + ML-KEM](hybrid-kem.md)
