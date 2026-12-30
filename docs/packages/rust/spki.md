---
title: "pqblocks-spki · Inspect post-quantum public keys in Rust"
description: "Recognize ML-DSA, SLH-DSA and ML-KEM public keys in X.509 SubjectPublicKeyInfo, with zero-copy key extraction and typed profile errors."
---

# pqblocks-spki

**Rust · Developer preview 0.1.0** · [crates.io](https://crates.io/crates/pqblocks-spki) · [API](https://docs.rs/pqblocks-spki/0.1.0/) · [Source](https://github.com/PQBlocks/pqblocks-spki/tree/v0.1.0) · [Verification report](https://github.com/PQBlocks/pqblocks-spki/blob/v0.1.0/VERIFICATION_REPORT.md) · [Benchmarks](https://github.com/PQBlocks/pqblocks-spki/blob/v0.1.0/BENCHMARKS.md)

A certificate inventory reports the issuer's signature algorithm as ML-DSA. Does the subject also have an ML-DSA key? Read the subject's public key field to answer that question. The issuer and subject can use different algorithms.


```sh
cargo add pqblocks-spki@0.1.0
```

## Read the two fields

Pass one DER-encoded `SubjectPublicKeyInfo` (SPKI) structure to `inspect`. Extract it from the certificate first. The library accepts neither PEM text nor a whole certificate.

```text
Certificate
├── tbsCertificate
│   └── subjectPublicKeyInfo         ← input
│       ├── algorithm
│       │   ├── algorithm OID        ← identify the parameter set
│       │   └── parameters           ← check the algorithm profile
│       └── subjectPublicKey         ← BIT STRING containing key bytes
└── signatureAlgorithm               ← issuer's signature scheme
```

Consider the object identifier `2.16.840.1.101.3.4.3.18`. [RFC 9881 §2](https://www.rfc-editor.org/rfc/rfc9881.html#section-2) identifies ML-DSA-65. Its parameters must be absent. A DER NULL value is still a present parameter and should produce a profile error.

## Inspect a local key

Add the following entry under `[dependencies]`.

```toml
pqblocks-spki = "0.1.0"
```

The library works without the Rust standard library. The returned bytes borrow the input slice. Keep that buffer alive while you use the key.

```rust
use pqblocks_spki::{inspect, Error, Role};

fn inventory(der: &[u8]) -> Result<(&'static str, Role, usize), Error> {
    let key = inspect(der)?;
    Ok((key.profile.name, key.profile.role, key.bytes.len()))
}
```

Run these commands from the crate directory to see the difference between a single public key and a mixed inventory.

```sh
cargo run --locked --example inspect
cargo run --locked --example inventory
```

The first example prints the profile, role and byte length of an ML-DSA-65 key followed by its public bytes. The second checks three different key families and rejects a truncated input for each.

## Supported profiles

| Key family | Algorithm role | Encoding reference |
| --- | --- | --- |
| ML-DSA | Signature verification | [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) |
| SLH-DSA | Signature verification | [RFC 9909](https://www.rfc-editor.org/rfc/rfc9909.html) |
| ML-KEM | Key encapsulation | [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html) |

The 30 profiles cover three ML-DSA, three ML-KEM, twelve SLH-DSA and twelve HashSLH-DSA identifiers. The result retains the observed OID, parameter set and borrowed key bytes. The algorithm role describes what the scheme does. A certificate's permitted uses also depend on policy and extensions.

## How to interpret errors

| Input | Result |
| --- | --- |
| Published DER examples for each supported family | Return the identifier and extracted bytes |
| Unknown but well-formed identifier | Return `UnknownOid` with the identifier |
| Truncated length, trailing data or malformed BIT STRING | Return `MalformedDer` or `UnalignedKey` |
| Recognized identifier with forbidden parameters or incorrect length | Return `UnexpectedParameters` or `WrongLength` |
| Recognized identifiers outside this profile set, such as Ed25519 | Return `UnsupportedOid` with the identifier |

## Evidence and limits

The preview uses [RustCrypto SPKI](https://docs.rs/spki/0.8.1/spki/) for DER decoding. The checks included seven published RFC examples and 36 stored or freshly generated OpenSSL samples. Twelve HashSLH-DSA profiles were checked using structural fixtures. Those fixtures test encoding and dispatch only.

An integration check also carried 45 selected ML-DSA cases through DER encoding and inspection into [Verify](verify.md). All 9 expected accepts and 36 expected rejects matched the original NIST decisions.

Parsing alone cannot establish a valid chain, a trusted owner or possession of a private key.

[Verify signed data](verify.md) · [Rust package guides](../index.md#pkg-rust)
