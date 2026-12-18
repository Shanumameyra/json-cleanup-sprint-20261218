# JSON Cleanup Sprint

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Shanumameyra/json-cleanup-sprint-20261218/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Shanumameyra/json-cleanup-sprint-20261218/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the make.fun bounty "JSON Cleanup Sprint: One Program, Perfect
Output". `main.py` writes `/output/entry.txt`: the source of a Node.js 22
program (standard library only) that reads a JSON array of objects from
stdin, keeps the first record for each `id`, sorts survivors by ascending
numeric `id` (negatives and large safe integers handled exactly), and
writes the resulting JSON array to stdout with every field preserved.

Algorithm: one `Map` pass for first-wins dedupe (O(n)), then a numeric
sort (O(n log n) time, O(n) extra space). Ids are compared directly
rather than subtracted, so ordering stays exact at the safe-integer
extremes.

Verified locally against a naive reference implementation on fixed edge
cases (empty array, duplicates with different data, negative ids,
±9007199254740991) and 300 randomized fuzz inputs, plus a 200k-record
run.

License: MIT (see `LICENSE`).
