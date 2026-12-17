#!/usr/bin/env python3
"""Write the entry for "JSON Cleanup Sprint: One Program, Perfect Output".

The gate accepts UTF-8 text of 1 to 1000 characters in /output/entry.txt.
The entry text is itself a Node.js 22 program: it reads a JSON array of
objects from stdin, keeps the first record for each id, sorts the
survivors by ascending numeric id, and writes the resulting JSON array
to stdout with every field preserved. This program validates that text
against the gate before writing it, honouring MAKEFUN_OUTPUT_DIR when
the harness sets it.
"""

import os
import sys
from pathlib import Path

ENTRY = """\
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
"""

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text: str) -> None:
    """Raise ValueError unless the entry satisfies the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            f"entry is {count} characters; gate allows {MIN_CHARS}-{MAX_CHARS}"
        )
    # The judged program must stay plainly correct on every case the
    # brief names. Guard each load-bearing piece so an edit cannot
    # quietly break it: stdin is read whole and parsed as JSON, a Map
    # indexes records in one pass, the has() guard keeps the FIRST
    # record per id (later duplicates with different data are dropped,
    # never merged), the comparator orders ids numerically so negatives
    # and large safe integers sort by value rather than as strings or
    # by a subtraction that could lose precision, and stdout carries
    # exactly the resulting JSON array with no extra logging.
    for beat in (
        'fs.readFileSync(0, "utf8")',
        "JSON.parse(",
        "new Map()",
        "if (!firstById.has(record.id))",
        "(a.id > b.id) - (a.id < b.id)",
        "process.stdout.write(JSON.stringify(cleaned))",
    ):
        if beat not in text:
            raise ValueError(f"entry lost a required piece: {beat!r}")
    if "console.log" in text:
        raise ValueError("entry must not add stdout noise")
    if text.count("for (const record of records)") != 1:
        raise ValueError("entry must index records in a single pass")
    text.encode("utf-8")  # gate requires UTF-8 text


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
