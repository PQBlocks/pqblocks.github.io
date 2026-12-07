from pqblocks_cbom_ccf import validate_bom

bom = {
    "bomFormat": "CycloneDX",
    "specVersion": "1.6",
    "components": [{
        "type": "library",
        "name": "pqc-tls",
        "properties": [
            {"name": "appliedquantum:pqc:vulnerabilityStatus", "value": "mitigated"},
            {"name": "appliedquantum:conc:serviceRef", "value": "tls-gateway"},
            {"name": "appliedquantum:conc:evidenceTier", "value": "tier-1"},
            {"name": "pki:trustAnchorRef", "value": "root-ca-1"},
        ],
    }],
}

result = validate_bom(bom, level="CCF-1")
print(result["conformanceClaim"])
