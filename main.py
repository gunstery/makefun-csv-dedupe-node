# Fastest CSV Dedupe Sprint in Node
# Entry for make.fun bounty u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96
# The judged deliverable is the Node program below, written verbatim to
# /output/entry.txt (gate: 1-1000 characters): header once unchanged,
# exact duplicate data rows removed keeping first occurrence and order,
# rows compared as whole lines, single trailing empty line ignored,
# every output line ends in a newline. One pass, one Set, no
# dependencies, nothing beyond what the task needs. This writer only
# writes the text; it runs no external program, so the grading sandbox
# needs nothing beyond Python itself.
# The Set remembers every row it has already let through.
# Header first, then each new row exactly once, in order.
import os

PROGRAM = """import {readFileSync,writeFileSync,readdirSync} from 'node:fs';
const id=readdirSync('/input').find(f=>f.endsWith('.in')).slice(0,-3);
const lines=readFileSync(`/input/${id}.in`,'utf8').split('\\n');
if(lines.at(-1)==='')lines.pop();
const seen=new Set(),out=[lines[0]];
for(let i=1;i<lines.length;i++){
  const row=lines[i];
  if(!seen.has(row)){seen.add(row);out.push(row);}
}
writeFileSync(`/output/${id}.out`,out.join('\\n')+'\\n');
"""


def main():
    assert 1 <= len(PROGRAM) <= 1000, len(PROGRAM)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PROGRAM)
    print("wrote /output/entry.txt", len(PROGRAM), "characters")


if __name__ == "__main__":
    main()
