---
title: "pqblocks-verify · Rust ML-DSA and release verification"
description: "Verify raw ML-DSA signatures or require Ed25519 and ML-DSA on one release manifest. Review the Rust preview API, failure modes and test evidence."
---

# pqblocks-verify

**Rust · Developer preview 0.1.0** · [crates.io](https://crates.io/crates/pqblocks-verify) · [API](https://docs.rs/pqblocks-verify/0.1.0/) · [Source](https://github.com/PQBlocks/pqblocks-verify/tree/v0.1.0) · [Verification report](https://github.com/PQBlocks/pqblocks-verify/blob/v0.1.0/VERIFICATION_REPORT.md) · [Benchmarks](https://github.com/PQBlocks/pqblocks-verify/blob/v0.1.0/BENCHMARKS.md)

An updater receives a manifest and two detached signatures. Which bytes can it safely parse? The release policy returns a borrow of the original manifest only after both signatures verify against independently pinned keys.


```sh
cargo add pqblocks-verify@0.1.0
```

## Choose the verification path

| What the producer signed | Rust entry point | What you supply |
| --- | --- | --- |
| A message using pure ML-DSA | `PublicKey::verify` | Message, exact context and signature |
| A DSSEv1 frame using both schemes | `ReleasePolicy::verify` | Original payload and both detached signatures |

The raw API accepts ML-DSA-44, ML-DSA-65 and ML-DSA-87. The release API pairs one of those sets with strict Ed25519 verification. Neither path accepts prehashed ML-DSA signatures.

## Verify a release manifest

Add the crate under `[dependencies]`.

```toml
pqblocks-verify = "0.1.0"
```

Provision the public keys separately from the download. Construct the policy once. The example limits the manifest to 64 KiB.

```rust
use pqblocks_verify::{Algorithm, Error, ReleasePolicy};

fn policy(pq: &[u8], ed: &[u8]) -> Result<ReleasePolicy, Error> {
    ReleasePolicy::new(
        Algorithm::MlDsa65, pq, ed,
        "application/vnd.example.release.v1", 65_536,
    )
}

fn accept<'a>(
    policy: &ReleasePolicy, body: &'a [u8], signatures: &[&[u8]],
) -> Result<&'a [u8], Error> {
    Ok(policy.verify(body, signatures)?.payload())
}
```

1. Check the envelope's declared media type against the configured type. Pass the original payload without reserializing it.
2. The policy checks the byte limit and requires exactly one signature of each expected size, in either order.
3. Both providers verify the same [DSSE pre-authentication encoding](https://github.com/dsse-lf/dsse/blob/master/protocol.md). The ML-DSA context is empty.
4. Parse the returned bytes. Enforce product identity, expiry and rollback policy. Match the downloaded artifact to the authenticated digest.

!!! warning "A valid signature can belong to an old release"
    A previously signed manifest may still verify after a newer version ships. Store the last accepted version separately and reject rollback according to your application's policy.

## Diagnose a rejection

| Result | Check first |
| --- | --- |
| `InvalidPair` | Missing, duplicate, extra or incorrectly sized signatures |
| `InvalidSignature` | Changed bytes, type, signature or trusted key |
| `PayloadTooLarge` | Configured byte limit and transport limits |
| `ContextTooLong` | Raw verification contexts can contain at most 255 bytes |

Treat all errors as a failed verification. Never retry with only the remaining signature.

## What was tested

The Linux x86-64 preview passed 29 integration tests. These covered 45 selected NIST cases and 45 cross-language decisions using the [JavaScript verifier profile](../post-quantum-verify.md). All 18 expected accepts and 72 expected rejects matched. A separate replay of the packaged archive passed in debug and release builds.

The evidence applies to those inputs and that build. No independent security audit or formal validation is claimed.

[ML-DSA standard](https://csrc.nist.gov/pubs/fips/204/final) · [Rust package guides](../index.md#pkg-rust)
