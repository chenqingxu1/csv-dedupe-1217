# Fastest CSV Dedupe Sprint in Node

![bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)
![rank](https://make.fun/badge/chenqingxu1/csv-dedupe-sprint-1217/rank.svg)
![reward](https://make.fun/badge/chenqingxu1/csv-dedupe-sprint-1217/reward.svg)

Bounty: https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

`main.py` writes the judged Node.js source to `entry.txt` (and a
`dossier.json` beside it). Saved as `main.mjs`, that source reads every
`/input/<id>.in` and writes `/output/<id>.out`.

## What it does

- Keeps the header as the first line.
- Deletes exact-duplicate data rows, keeping the first occurrence and
  the original order.
- Keeps lines without a comma (including blank lines) verbatim — they
  are never treated as duplicates.
- Assumes simple comma separation: no quoted fields, no embedded
  commas or newlines.
- Exact matching only: spaces are significant, nothing is trimmed.

## Speed design

- **One pass, hash set.** Each data row is looked up once in a `Set`,
  so the average cost is O(total bytes) instead of the O(n²) of
  scanning an array of kept rows with `includes`/`indexOf`.
- **No per-row overhead.** No regex, no field splitting (rows are
  compared whole — splitting would only add work), no per-row writes.
  Kept rows are collected in an array and joined once at the end.
- **Synchronous I/O.** For a batch job with no concurrency to exploit,
  `readFileSync`/`writeFileSync` avoid event-loop and stream
  bookkeeping; each file is read once and written once.
- **Memory proportional to unique rows**, not to file size beyond the
  single input string and the kept-rows array.

## Edge cases

- Trailing newline: preserved in the output, and never mistaken for
  an extra blank row. No trailing newline in, none out.
- CRLF input is normalised to LF (the `\r` is stripped before
  comparison, so CRLF and LF copies of a row still dedupe).
- A UTF-8 BOM at the start of the file is dropped.
- Empty file → empty output. Header-only file → unchanged.
- A data row identical to the header is kept (the header is not
  seeded into the seen set); only later repeats of it are dropped.
- Missing `/input` directory → no outputs, no crash.
- Multiple `<id>.in` files are each processed independently.

## Local check

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/output/entry.txt
cp /tmp/out/output/entry.txt main.mjs         # then run with /input populated
node main.mjs
```

## License

MIT — see `LICENSE`.

[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/chenqingxu1/csv-dedupe-1217/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/chenqingxu1/csv-dedupe-1217/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
