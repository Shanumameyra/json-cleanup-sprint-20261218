# SPDX-License-Identifier: MIT
"""Write the JSON Cleanup Sprint entry: a Node.js 22 program (<=1000 chars).

Design notes for the program text below:
- One pass with a Map keeps the FIRST record per id (later duplicates,
  even with different data, are dropped); original record objects are
  kept untouched, so every field is preserved exactly.
- Sorting compares ids directly instead of subtracting them, so the
  order stays exact for negative and large safe-integer ids.
- Complexity: O(n) dedupe + O(n log n) sort, O(n) extra space.
- Standard library only, reads stdin once, writes only the JSON array.
"""
import os

ENTRY = r'''// JSON cleanup: keep the first record per id, sort ids numerically.
// One Map pass dedupes in O(n); the sort makes it O(n log n) time, O(n) space.
const fs = require("node:fs");

// Read all of stdin once; input is a valid JSON array (possibly empty).
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// First record per id wins: later duplicates are never stored, and the
// original objects are kept untouched so every field is preserved.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids directly rather than subtracting: exact for negative and
// large safe-integer ids, where a difference could lose precision.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

// Output discipline: exactly the resulting JSON array, nothing else.
process.stdout.write(JSON.stringify(cleaned) + "\n");
'''


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
