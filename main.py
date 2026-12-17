"""JSON Cleanup Sprint: One Program, Perfect Output: the entrypoint.

Writes the entry text -- one short Node.js 22 program -- to
/output/entry.txt (or $OUTPUT_DIR/entry.txt). That program reads a JSON
array of objects from stdin, keeps the first record for each id, sorts
the survivors by ascending numeric id, and writes the resulting JSON
array to stdout with every field preserved. Deterministic, stdlib-only.
"""

import os

ENTRY = """\
// JSON cleanup: first record per id wins, then ascending numeric id.
// One synchronous stdin read, one pass, one Set probe per record, one write.
const fs = require("node:fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));
const seen = new Set();
const kept = [];
for (const record of records) {
  const before = seen.size;
  seen.add(record.id); // size grows only for a new id: one probe, not has+add
  if (seen.size !== before) kept.push(record); // first wins, fields untouched; later duplicates dropped
}
// Relational compare, not a.id - b.id: exact sign even for opposite
// large safe integers, and negatives order numerically, never as strings.
kept.sort((a, b) => (a.id > b.id) - (a.id < b.id));
process.stdout.write(JSON.stringify(kept)); // empty input naturally gives []
"""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
