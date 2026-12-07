from pqblocks_crypto_deprecation import check_algorithm

# Evaluate RSA-3072 before and after the NIST SP 800-131A / NIST IR 8547 transition boundary
current = check_algorithm("RSA-3072", "NIST", "2025-06-15")
future = check_algorithm("RSA-3072", "NIST", "2031-01-15")

print(f"{current.algorithm} @ {current.date}: {current.status} ({current.source_citation})")
print(f"{future.algorithm} @ {future.date}: {future.status} ({future.source_citation})")
