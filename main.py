import os
import sys
from pathlib import Path

TEXT = "I jammed because Tray 2 is full of warm air and one curled page; this is weather, and I do not print in weather."


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main():
    text = TEXT
    assert 1 <= len(text) <= 280
    directory = Path(output_dir())
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
