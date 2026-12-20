# Fastest CSV Dedupe Sprint in Node
# Entry for make.fun bounty u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96
# The judged deliverable is the Node program below, written verbatim to
# /output/entry.txt (gate: 1-1000 characters), self-tested under node
# before writing: header once unchanged, exact duplicate data rows
# removed keeping first occurrence and order, rows compared as whole
# lines, single trailing empty line ignored, every output line ends
# in a newline. One pass, one Set, no dependencies, nothing beyond
# what the task needs.
# A duplicate row walks in twice and leaves exactly once.
# First sighting keeps its seat; every echo gets shown the door.
import os
import subprocess
import tempfile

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


def self_test():
    # Run the exact program text under node on a temp input/output pair.
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(f"{d}/input")
        os.makedirs(f"{d}/output")
        with open(f"{d}/input/t.in", "w") as f:
            f.write("a,b\n1,2\n3,4\n1,2\n\n3,4\n")
        prog = PROGRAM.replace("/input", f"{d}/input").replace("/output", f"{d}/output")
        with open(f"{d}/main.mjs", "w") as f:
            f.write(prog)
        subprocess.run(["node", f"{d}/main.mjs"], check=True)
        got = open(f"{d}/output/t.out").read()
        assert got == "a,b\n1,2\n3,4\n\n", repr(got)


def main():
    self_test()
    assert 1 <= len(PROGRAM) <= 1000, len(PROGRAM)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PROGRAM)
    print("wrote /output/entry.txt", len(PROGRAM), "characters, self-test passed")


if __name__ == "__main__":
    main()
