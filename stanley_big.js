// Greedy 3-AP-free sequence with a bitset up to CAP. Usage: node stanley_big.js a0,a1 CAP NMAX out.bin (float64)
// Forbidden values of a new b are 2b-a (a earlier); only those <= CAP are stored.
const [seedS, capS, nS, out] = process.argv.slice(2);
const CAP = Number(capS), NMAX = Number(nS);
const bits = new Uint32Array(Math.floor(CAP / 32) + 2);
const seq = new Float64Array(NMAX);
let n = 0;
function add(b) {
  for (let i = n - 1; i >= 0; i--) {
    const f = 2 * b - seq[i];
    if (f > CAP) break;
    { const w = Math.floor(f / 32); bits[w] |= 1 << (f - w * 32); }
  }
  seq[n++] = b;
}
for (const s of seedS.split(',').map(Number)) add(s);
let c = seq[n - 1] + 1, t0 = Date.now();
while (n < NMAX && c <= CAP) {
  while (c <= CAP) { const w = Math.floor(c / 32); if (!((bits[w] >>> (c - w * 32)) & 1)) break; c++; }
  if (c > CAP) break;
  add(c); c++;
  if (n % 20000 === 0) console.log(n, seq[n - 1], ((Date.now() - t0) / 1000).toFixed(0) + 's');
}
const u = seq.slice(0, n);  // float64, exact below 2^53
require('fs').writeFileSync(out, Buffer.from(u.buffer));
console.log('done', n, seq[n - 1]);
