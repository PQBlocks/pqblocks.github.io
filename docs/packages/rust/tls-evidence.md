---
title: "pqblocks-tls-evidence · Rust TLS negotiation records"
description: "Separate supported, configured and negotiated TLS groups in Rust services. Capture local rustls handshake evidence and interpret fallback, resumption and unknown groups."
---

# pqblocks-tls-evidence

**Rust · Developer preview 0.1.0** · [crates.io](https://crates.io/crates/pqblocks-tls-evidence) · [API](https://docs.rs/pqblocks-tls-evidence/0.1.0/) · [Source](https://github.com/PQBlocks/pqblocks-tls-evidence/tree/v0.1.0) · [Verification report](https://github.com/PQBlocks/pqblocks-tls-evidence/blob/v0.1.0/VERIFICATION_REPORT.md) · [Benchmarks](https://github.com/PQBlocks/pqblocks-tls-evidence/blob/v0.1.0/BENCHMARKS.md)

A service enables a hybrid key exchange group. Its dashboard immediately reports that all traffic uses hybrid key exchange. The missing measurement is the group selected on each connection.


```sh
cargo add pqblocks-tls-evidence@0.1.0
```

## Three different questions

| Question | Evidence source | What it establishes |
| --- | --- | --- |
| What can this build use? | Provider capabilities | Supported groups |
| What did the operator enable? | Effective connection configuration | Allowed groups |
| What did these peers select? | Completed handshake state | Negotiated group, when available |

The adapter reads the application's own [rustls connection state](https://docs.rs/rustls/0.23.49/rustls/struct.CommonState.html#method.negotiated_key_exchange_group). The application chooses its TLS provider. Capturing evidence opens no network connections.

## Capture one local observation

Add these lines under `[dependencies]`. Keep your existing rustls provider and protocol feature selections. The example assumes your application already builds a working TLS connection.

```toml
pqblocks-tls-evidence = "0.1.0"
rustls = { version = "0.23.49", default-features = false, features = ["std"] }
```

```rust
use pqblocks_tls_evidence::Evidence;

fn observe(state: &rustls::CommonState) -> Option<Evidence> {
    Evidence::capture(state)
}
```

Call this once on one side of a successfully completed local handshake. An incomplete handshake can return `None`. A completed handshake can return a record with `negotiated_group` set to `None`. Keep those outcomes separate.

## Reproduce a fallback

Run the following from the package directory. The examples use paired in-memory clients and servers.

```sh
cargo run --locked --example fallback
cargo run --locked --example resumption
```

The fallback example configured client groups 4588 (X25519MLKEM768) and 29 (X25519). The server allowed only 29. Both peers observed the same selection. This was the recorded output on the test host. Cipher suite selection can vary by provider.

```json
{
  "protocol": 772,
  "cipher_suite": 4866,
  "handshake": "full",
  "negotiated_group": 29,
  "family": "classical"
}
```

Count this as one observed classical key exchange. The configuration alone would have produced a false positive. A connection without an observable group should stay in an **unknown** bucket. Report the size of that bucket alongside any adoption percentage.

## Interpret a resumption

In the TLS 1.2 example, the first handshake selected X25519. The resumed connection performed no fresh key exchange. Its group was null and its family was `unavailable`. The adapter preserves a reported but unrecognized code as `unclassified`.

## Local test matrix

| Paired client and server | Observed behavior |
| --- | --- |
| Both select the same hybrid group | Both endpoints agree on the observed group |
| Hybrid enabled, classical group selected | Record the selected classical group |
| Session resumption | Retain handshake kind and record only an observable group |
| Handshake still running or failed | Never count it as a completed negotiation |
| Provider returns an unfamiliar group | Preserve its identifier without guessing its classification |

The integration suite also exercises a TLS 1.3 retry, standalone ML-KEM, certificate rejection and peers without a shared group. Numeric identifiers follow the [IANA Supported Groups registry](https://www.iana.org/assignments/tls-parameters/tls-parameters.xhtml#tls-parameters-8). The record excludes session secrets, payloads and peer identifiers. A group observation alone cannot establish certificate authentication, application security or the state of other connections.

[TLS 1.3 key exchange](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.2.8) · [Rust package guides](../index.md#pkg-rust)
