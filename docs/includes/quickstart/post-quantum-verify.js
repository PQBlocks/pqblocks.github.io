import { verifyArtifact } from '@pqblocks/post-quantum-verify';

export async function acceptRelease(download, signatures, trustedKeys) {
  // Keep the exact bytes being verified private until acceptance.
  const payload = new Uint8Array(download);
  const ok = await verifyArtifact({
    algorithm: 'ML-DSA-65',
    publicKey: trustedKeys.mlDsa,
    ed25519PublicKey: trustedKeys.ed25519,
    payloadType: 'application/vnd.example.release.v1',
    payload,
    signatures
  });
  if (!ok) throw new Error('Release verification failed');
  return payload;
}
