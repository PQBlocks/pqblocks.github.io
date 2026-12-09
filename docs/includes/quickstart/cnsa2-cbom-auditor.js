import pkg from '@pqblocks/cnsa2-cbom-auditor';

const { generateCbom, verifyCbom, classify } = pkg;

// 1. Classify a classical RSA-2048 key against NSA CNSA 2.0 / NIST IR 8547
const verdict = classify({
  type: 'spki',
  oid: '1.2.840.113549.1.1.1',
  keyBytes: 256,
});

// 2. Construct and validate a CycloneDX 1.6 CBOM document
const bom = await generateCbom([], { timestamp: '2026-01-01T00:00:00Z' });
const check = verifyCbom(bom);
console.log('RSA-2048:', verdict.verdict, '| CBOM:', bom.bomFormat, bom.specVersion, '| Valid:', check.valid);
