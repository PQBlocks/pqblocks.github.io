import json
import os
import tempfile
from pqblocks_binary_cbom import ScanConfig, pqblocks_scan

# Minimal valid ELF64 binary embedding an ECDSA P-384 marker
elf_bytes = (
    b"\x7fELF\x02\x01\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00"
    b"\x02\x00>\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
    b"@\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
    b"\x00\x00\x00\x00@\x008\x00\x01\x00\x00\x00\x00\x00\x00\x00"
    b"\x01\x00\x00\x00\x05\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00"
    b"\x00\x00@\x00\x00\x00\x00\x00\x00\x00@\x00\x00\x00\x00\x00"
    b"\x0e\x02\x00\x00\x00\x00\x00\x00\x0e\x02\x00\x00\x00\x00\x00\x00"
    b"\x00\x00 \x00\x00\x00\x00\x00" + b"\x00" * 200 + b"P-384\x00" + b"\x00" * 200
)

fd, tmp_bin = tempfile.mkstemp(suffix=".bin")
try:
    os.write(fd, elf_bytes)
    os.close(fd)
    config = ScanConfig(
        scan_parallelism=1,
        timestamp_source="fixed",
        fixed_timestamp="2026-01-01T00:00:00Z",
    )
    cbom_bytes = pqblocks_scan(tmp_bin, config)
    doc = json.loads(cbom_bytes.decode("utf-8"))
    print(f"CBOM format={doc.get('bomFormat', 'CycloneDX1.6')} version={doc.get('version', '1.6')} components={len(doc.get('components', []))}")
finally:
    if os.path.exists(tmp_bin):
        os.remove(tmp_bin)
