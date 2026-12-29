#!/usr/bin/env python3
"""CSV column counter for the make.fun bounty.

Reads the single ``<id>.in`` file in the input directory and writes
``<id>.out`` in the output directory: one decimal field count per
input line, LF-terminated, in order.

Scanner (taken to the letter): a double-quote toggles the in-quotes
flag wherever it stands, except that a double-quote immediately
followed by another double-quote while inside quotes consumes both
as one literal quote and leaves the flag on. A comma while the flag
is off ends a field, so a line's field count is one plus its
outside-quote commas; an empty line has one field. Lines end at LF
only (no CR, and no other separator ends a line), every line ends
with an LF, and a trailing empty line is a real line. Input/output
directories come from MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR when
set, else /input and /output.

Why counting commas in every other quote-split piece is exact: the
flag after any prefix of a line is the parity of the double-quotes
in that prefix. A doubled pair inside quotes consumes two quotes
and leaves the flag unchanged, so it preserves parity; every other
quote toggles the flag and flips parity. The only place the scanner
and plain parity could disagree is between the two quotes of a
doubled pair, and that piece is empty, so it holds no comma. Hence
a comma is outside quotes exactly when an even number of quotes
precede it -- i.e. when it sits in an even-indexed piece of the line
split at double-quotes. All counting then happens in C-level
``bytes.count`` calls, which keeps 12 MB / 500,000-line inputs fast.
Only the ASCII comma (0x2C) and double-quote (0x22) bytes matter;
UTF-8 multibyte sequences never contain them, so working on raw
bytes is safe for any script, emoji, BOM or NUL in the input.
"""

import os

_COMMA = 44  # b","
_QUOTE = b'"'

# Pre-rendered answers for the common small counts (index = count).
_SMALL = tuple(b"%d\n" % n for n in range(129))


def count_fields(data: bytes) -> bytes:
    """Return the answer bytes for the whole input file content."""
    if not data:
        return b""

    lines = data.split(b"\n")
    if data[-1] == 10:  # trailing LF ends the last line; no line follows
        lines.pop()

    out = []
    append = out.append
    small = _SMALL
    for line in lines:
        if _QUOTE in line:
            pieces = line.split(_QUOTE)
            commas = sum(piece.count(_COMMA) for piece in pieces[::2])
        else:
            commas = line.count(_COMMA)
        fields = commas + 1
        append(small[fields] if fields < 129 else b"%d\n" % fields)

    return b"".join(out)


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    name = next(n for n in os.listdir(input_dir) if n.endswith(".in"))
    with open(os.path.join(input_dir, name), "rb") as fh:
        data = fh.read()

    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, name[:-3] + ".out")
    with open(out_path, "wb") as fh:
        fh.write(count_fields(data))


if __name__ == "__main__":
    main()
