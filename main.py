"""Write one short excuse for being late to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late\u2014my toddler held my keys hostage in her toy oven, "
    "and the ransom was two biscuits."
)


def output_path() -> Path:
    # The server sandbox mounts /output; the kit's process driver instead
    # points MAKEFUN_OUTPUT_DIR at its output directory.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_entry(path: Path | None = None) -> None:
    target = output_path() if path is None else path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
