import { validateCcbom } from '@pqblocks/aq-cbom-ccf';

const bom = {
  bomFormat: 'CycloneDX',
  specVersion: '1.6',
  version: 1,
  metadata: { component: { name: 'payments-api', version: '1.0.0' } },
  components: [
    {
      type: 'library',
      name: 'tls-kem-module',
      version: '1.0.0',
      properties: [
        { name: 'appliedquantum:algorithm:kem', value: 'ML-KEM-768' },
        { name: 'appliedquantum:algorithm:signature', value: 'ML-DSA-65' },
        { name: 'appliedquantum:conc:evidenceTier', value: 'internal' },
        { name: 'appliedquantum:conc:serviceRef', value: 'svc-payments-01' },
        { name: 'appliedquantum:pki:trustAnchorRef', value: 'ta-root-ca' },
        { name: 'appliedquantum:path:negotiatedOutcome', value: 'pqc' },
        { name: 'appliedquantum:pqc:vulnerabilityStatus', value: 'not-known-quantum-vulnerable' }
      ]
    }
  ]
};

const report = validateCcbom(bom, { level: 'L1' });
console.log(JSON.stringify({ valid: report.valid, status: report.status, exitCode: report.exitCode }));
if (!report.valid) {
  process.exit(report.exitCode);
}
