from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from pqblocks_openpgp import (
    SeipdDecoder,
    SeipdEncoder,
    composite_decrypt,
    composite_encrypt,
    composite_keypair_id35,
    composite_sign,
    composite_verify,
    mk_pqcbom,
    ml_dsa_65_keypair,
)

# 1. RFC 9980 Composite KEM ID 35 (X25519 || ML-KEM-768)
pk_kem, sk_kem = composite_keypair_id35()
session_key = b"\x01" * 32
pkesk = composite_encrypt(pk_kem, session_key)
assert composite_decrypt(sk_kem, pkesk) == session_key

# 2. RFC 9580 SEIPD v2 streaming encryption with the recovered session key
enc = SeipdEncoder(session_key)
enc.update(b"post-quantum OpenPGP payload")
seipd_packet = enc.finalize()
dec = SeipdDecoder(session_key)
dec.update(seipd_packet)
assert dec.finalize() == b"post-quantum OpenPGP payload"

# 3. RFC 9980 Composite Signature ID 30 (Ed25519 || ML-DSA-65)
sk_ed = Ed25519PrivateKey.generate()
pk_ed = sk_ed.public_key().public_bytes_raw()
pk_ml, sk_ml = ml_dsa_65_keypair()
sig = composite_sign(b"release manifest", sk_ed, sk_ml)
assert composite_verify(b"release manifest", sig, pk_ed, pk_ml) is True

# 4. CycloneDX 1.6 CBOM inventory
cbom = mk_pqcbom.generate()
assert cbom["bomFormat"] == "CycloneDX"
print(f"pqblocks-openpgp OK: pkesk={len(pkesk)}B sig={len(sig)}B components={len(cbom['components'])}")
