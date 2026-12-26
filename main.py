"""Validate the bounty entry, copy it to the output folder, and report its length."""

from pathlib import Path
import os
import shutil


def main():
    source = Path(__file__).with_name("entry.txt")
    text = source.read_text(encoding="utf-8")
    line = text.rstrip("\n")
    if "\n" in line or "\r" in line or len(line) > 160:
        raise ValueError(
            "Invalid entry: entry.txt must contain exactly one line of at most 160 characters."
        )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.txt")
    print(len(line))


if __name__ == "__main__":
    main()
