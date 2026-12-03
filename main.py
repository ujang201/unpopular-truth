#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth.

Writes one brutally honest line about work to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13, standard library only,
no network, fully deterministic.
"""
import os
from pathlib import Path

LINE = (
    "The real reason most people stay in jobs they hate is that quitting "
    "would mean admitting the last five years were a mistake."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = LINE + "\n"
    encoded = text.encode("utf-8")
    # Gate: 1-200 characters, not only whitespace, valid UTF-8, one line.
    assert 1 <= len(text.rstrip("\n")) <= 200, "entry length out of range"
    assert text.rstrip("\n").strip(), "entry must not be only whitespace"
    assert "\n" not in text.rstrip("\n"), "entry must be one line"
    encoded.decode("utf-8")  # raises if not valid UTF-8
    (output_dir / "entry.txt").write_bytes(encoded)


if __name__ == "__main__":
    main()
