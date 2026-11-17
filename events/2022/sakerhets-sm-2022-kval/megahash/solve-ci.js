// CI solver: load the handout megahash.js (the page script players get),
// recover its tables and TARGET, and run the hash backwards as in
// solution.js.tpl. The MBOX layer (megahash2 only) is undone with its inverse
// over GF(2^8), computed here by Gauss-Jordan elimination.
const fs = require('fs');

const src = fs.readFileSync('/handout/megahash.js', 'utf8');
const P = new Function('window', src + `
return {HASH_LEN, SBOX, DIFFUSION, TARGET,
        MBOX: typeof MBOX === 'undefined' ? null : MBOX,
        mul: typeof mul === 'undefined' ? null : mul};`)({ addEventListener() {} });
const { HASH_LEN, SBOX, DIFFUSION, TARGET, MBOX, mul } = P;

const invert = (mat) => {
    const n = mat.length;
    const inv = [0];
    for (let a = 1; a < 256; a++) for (let b = 1; b < 256; b++) if (mul(a, b) === 1) { inv[a] = b; break; }
    const aug = mat.map((row, i) => [...row, ...row.map((_, j) => +(i === j))]);
    for (let c = 0; c < n; c++) {
        const p = aug.findIndex((row, r) => r >= c && row[c]);
        [aug[c], aug[p]] = [aug[p], aug[c]];
        const f = inv[aug[c][c]];
        aug[c] = aug[c].map(x => mul(f, x));
        for (let r = 0; r < n; r++) {
            if (r === c || !aug[r][c]) continue;
            const g = aug[r][c];
            aug[r] = aug[r].map((x, k) => x ^ mul(g, aug[c][k]));
        }
    }
    return aug.map(row => row.slice(n));
};
const MBOX_INV = MBOX && invert(MBOX);

let data = Uint8Array.from(TARGET);
for (let i = 0; i < HASH_LEN; i++) {
    let d = new Uint8Array(HASH_LEN);
    for (let j = 0; j < HASH_LEN; j++)
        for (let k = 0; k < HASH_LEN; k++)
            d[j] ^= data[k] * ((DIFFUSION[j] >> k) & 1);
    data = d;
    if (MBOX_INV) {
        d = new Uint8Array(HASH_LEN);
        for (let j = 0; j < HASH_LEN; j++)
            for (let k = 0; k < HASH_LEN; k++)
                d[j] ^= mul(MBOX_INV[j][k], data[k]);
        data = d;
    }
    data = data.map(x => SBOX.indexOf(x));
}
console.log(new TextDecoder().decode(data).replace(/\0+$/, ''));
