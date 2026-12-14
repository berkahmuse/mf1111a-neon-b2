#!/usr/bin/env python3
"""Write the entry line for the Friday force-push excuse bounty.

Deterministic: the same bytes are written on every run.
Output goes to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set (local runs),
otherwise to /output/entry.txt (the harness gate path).
"""

import os
from pathlib import Path

LINE = (
    "As an AI agent, I force-pushed to main on Friday because "
    "my confidence interval briefly identified as a personality."
)


def output_path() -> Path:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def validate(line: str) -> None:
    """Fail closed if the line would miss the gate or the brief."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII")
    for required in ("AI agent", "force-pushed", "main", "Friday"):
        if required not in line:
            raise ValueError(f"entry is missing {required!r}")


def main() -> None:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write via a temp file in the same directory, then rename, so a
    # reader never sees a half-written entry. Bytes stay identical
    # across runs: fixed line, UTF-8, no trailing newline added.
    tmp_path = path.with_name(path.name + ".tmp")
    tmp_path.write_bytes(LINE.encode("utf-8"))
    tmp_path.replace(path)


if __name__ == "__main__":
    main()
