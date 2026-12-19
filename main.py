"""Emit the judged Node program: CSV row deduplication.

The Node text below is the entry. It discovers the single
/input/<id>.in file, keeps the header and the first occurrence
of each exact data row, and writes /output/<id>.out.
"""

import os
import sys

NODE_PROGRAM = """import fs from 'node:fs';

// Single input file; its id names the output file.
const name = fs.readdirSync('/input').find(f => f.endsWith('.in'));
const text = fs.readFileSync('/input/' + name, 'utf8');
const crlf = text.includes('\\r');
const lines = text === '' ? [] : text.split('\\n');
if (lines.at(-1) === '') lines.pop(); // final newline, not a row
// Ignore one empty trailing line.
const last = lines.at(-1);
if (lines.length > 1 && (last === '' || last === '\\r')) lines.pop();

const seen = new Set();
const out = [];
for (let i = 0; i < lines.length; i++) {
  let row = lines[i];
  if (crlf && row.endsWith('\\r')) row = row.slice(0, -1);
  if (i === 0) {
    out.push(row); // header, unchanged
  } else {
    // Size grows only for a first occurrence.
    const size = seen.size;
    seen.add(row);
    if (seen.size > size) out.push(row);
  }
}
fs.writeFileSync('/output/' + name.slice(0, -3) + '.out',
  out.length ? out.join('\\n') + '\\n' : '');
"""


def main() -> None:
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(NODE_PROGRAM)
    else:
        sys.stdout.write(NODE_PROGRAM)


if __name__ == "__main__":
    main()
