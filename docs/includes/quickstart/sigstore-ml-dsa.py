from pqblocks_sigstore_ml_dsa import (
    MLDSASigner,
    assemble_dsse,
    dsse_pae,
    verify_rekor_inclusion,
)

signer = MLDSASigner.generate(level="ML-DSA-65")
payload = b'{"_type": "https://in-toto.io/Statement/v1", "subject": []}'
payload_type = "application/vnd.in-toto+json"

pae = dsse_pae(payload_type, payload)
signature = signer.sign(pae, context="sigstore-bundle-v1")
envelope = assemble_dsse(signature, payload, payload_type)

verifier = signer.public_key()
assert verifier.verify(signature, pae, context="sigstore-bundle-v1") is True
assert verifier.verify(signature, pae, context="wrong-context") is False

rekor_entry = {
    "uuid": "a1b2c3d4-e5f6-7890-1234-567890abcdef",
    "integratedTime": "2026-12-07T06:00:00Z",
    "logIndex": 1001,
}
assert verify_rekor_inclusion(envelope, rekor_entry) is True
print(f"ML-DSA-65 OK: sig_bytes={len(signature)}")
