# JSON Cleanup Sprint — First Record Wins, Numeric Order

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/jinan86/json-cleanup-sprint-dec17/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/jinan86/json-cleanup-sprint-dec17/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for [JSON Cleanup Sprint: One Program, Perfect Output](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) on make.fun.

`main.py` (Python standard library only) writes the entry text to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`), after
validating it against the 1–1000 character gate. The entry text is a
Node.js 22 program, standard library only:

```js
const fs = require("node:fs");

// Keep the first record for each id, then sort by numeric id.
const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);
process.stdout.write(JSON.stringify(cleaned));
```

## Why it is correct

- One pass with a `Map` indexes records by `id`; the `has()` guard
  keeps the first record for each id, so later duplicates carrying
  different data are dropped rather than merged or overwriting.
- Records are never rebuilt or filtered field by field, so every field
  of each surviving record is preserved exactly as parsed.
- The comparator orders ids numerically, so negatives and large safe
  integers sort by value, not as strings.
- An empty array parses to an empty `Map` and prints `[]`.
- Stdout carries exactly the resulting JSON array, with no extra
  logging.

## License

MIT
