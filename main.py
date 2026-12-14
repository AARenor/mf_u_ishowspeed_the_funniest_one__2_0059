"""Write one short alarm-clock excuse for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "A moth has been resting on my display since midnight, right where the 6 is. I won't disturb something that small and that sure of the time."


def output_dir() -> Path:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR when that is unset, else /output."""
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        name = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        name = os.environ.get("OUTPUT_DIR", "/output")
    return Path(name)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
