# First to Pass: CSV Column Count

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/estrada6189/csv-column-counter/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/estrada6189/csv-column-counter/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Entry for the make.fun bounty
`u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78`.

`main.py` (Python 3.13, standard library only) reads the single
`<id>.in` file in the input directory (`MAKEFUN_INPUT_DIR`, else
`/input`) and writes `<id>.out` in the output directory
(`MAKEFUN_OUTPUT_DIR`, else `/output`): one decimal field count per
input line, LF-terminated, in order.

## Scanner rules implemented

- A double-quote toggles the in-quotes flag wherever it stands — not
  only at the start of a field (`say "hi, there", ok` has 2 fields;
  `5" pipe, 3 pieces` has 1, the quote never closes).
- A doubled double-quote inside quotes is one literal quote and
  leaves the flag on (`"a""b,c",d` has 2 fields).
- Field count = 1 + commas outside quotes; an empty line has 1
  field, and a trailing empty line (file ending in two LFs) counts.
- Lines end at LF only: vertical tab, form feed, U+0085, U+2028,
  U+2029, NUL and a byte-order mark are ordinary line content.
- Only ASCII `,` (0x2C) and `"` (0x22) mean anything: backslashes,
  single quotes, semicolons, `&quot;` and look-alike commas/quotes
  from other scripts are inert. Working on raw bytes is safe because
  UTF-8 multibyte sequences never contain those two bytes.

## Why split-at-quotes counting is exact

The in-quotes flag after any prefix of a line equals the parity of
the double-quotes in that prefix: a doubled pair inside quotes
consumes two quotes and leaves the flag unchanged (parity
preserved), every other quote toggles the flag (parity flipped).
The only place the scanner and plain parity could disagree is
between the two quotes of a doubled pair, and that piece is empty,
so it holds no comma. Therefore a comma is outside quotes exactly
when it sits in an even-indexed piece of the line split at
double-quotes, and the program sums `bytes.count` over those pieces.
All counting is C-level, so the 12 MB / 500,000-line practice files
finish in a fraction of a second; there is no recursion and no
per-character Python loop to blow a stack or a time limit on lines
with tens of thousands of commas and quotes.

## Verification

All five public examples from the kit (`ex1-brief`, `ex2-brief`,
`ex3-corners`, `p1-practice`, `p2-lines`) reproduce byte-for-byte
(`cmp` clean), including the corners file's mid-word quotes, doubled
quotes, unclosed quotes, empty trailing lines and Unicode look-alikes.

## Run

```sh
python3 main.py   # /input/<id>.in -> /output/<id>.out
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
