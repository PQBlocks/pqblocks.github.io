import { verifySignature } from '@pqblocks/post-quantum-verify';

const algorithm = 'ML-DSA-65';
const { subtle } = crypto;
const keys = await subtle.generateKey(algorithm, false, ['sign', 'verify']);
const publicKey = new Uint8Array(await subtle.exportKey('raw-public', keys.publicKey));
const message = new TextEncoder().encode('release-1');
const signature = new Uint8Array(await subtle.sign(algorithm, keys.privateKey, message));
const check = () => verifySignature({ algorithm, publicKey, signature, message });

if (await check() !== true) throw Error('Unexpected rejection');
message[0] ^= 1;
if (await check() !== false) throw Error('Unexpected acceptance');
console.log('Original accepted. Modified message rejected.');
