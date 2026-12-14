"""Write one short late excuse for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Mum rang to say she'd already told you I'd be late, so I'm just confirming she was right."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        out_dir = os.environ["OUTPUT_DIR"]
    else:
        out_dir = "/output"
    folder = Path(out_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
