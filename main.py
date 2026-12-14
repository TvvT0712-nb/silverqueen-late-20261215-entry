"""Write one short excuse for being late to /output/entry.txt.

The bounty gate: a single non-empty line, at most 140 characters,
UTF-8. The excuse must read like something you could actually send,
with the laugh landing in the final clause.
"""

import os
from pathlib import Path

# Setup is mundane (a toddler, an oven); the ransom is the twist.
LINE = (
    "Sorry I'm late\u2014my toddler held my keys hostage in her toy oven, "
    "and the ransom was two biscuits."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} chars, gate is 140")
    line.encode("utf-8")  # raises if not encodable
    return line


def output_path() -> Path:
    # The server sandbox mounts /output; the kit's process driver instead
    # points MAKEFUN_OUTPUT_DIR at its output directory.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry(path: Path | None = None) -> Path:
    """Write the validated line exactly as judged: no trailing newline."""
    target = output_path() if path is None else path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(validate(LINE).encode("utf-8"))
    return target


if __name__ == "__main__":
    write_entry()
