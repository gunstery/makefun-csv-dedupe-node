// Fastest CSV Dedupe in Node — streaming, O(n), minimal allocations
// Usage: node csv-dedupe.js input.csv > output.csv
const fs = require('fs');

const seen = new Set();
let buf = '';
let first = true;

const out = process.stdout;
const stream = fs.createReadStream(process.argv[2] || '-', { encoding: 'utf8', highWaterMark: 1 << 20 });

stream.on('data', (chunk) => {
  buf += chunk;
  let start = 0;
  let nl;
  while ((nl = buf.indexOf('\n', start)) !== -1) {
    let line = buf.slice(start, nl);
    if (line.endsWith('\r')) line = line.slice(0, -1);
    if (first) { first = false; out.write(line + '\n'); }
    else if (line && !seen.has(line)) { seen.add(line); out.write(line + '\n'); }
    start = nl + 1;
  }
  buf = buf.slice(start);
});

stream.on('end', () => {
  let line = buf;
  if (line.endsWith('\r')) line = line.slice(0, -1);
  if (line && !seen.has(line)) out.write(line + '\n');
});
