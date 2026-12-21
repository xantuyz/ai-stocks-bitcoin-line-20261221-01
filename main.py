#!/usr/bin/env python3
"""Write one sharp line calling AI stocks vs Bitcoin over the next 12 months."""

import os
import sys

LINE = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "every company will have to rent intelligence, "
    "but no company has to buy Bitcoin to stay alive."
)


def output_dir():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def check_line(line):
    assert 1 <= len(line) <= 180, "line must be 1-180 characters"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line.strip() == line and line.strip(), "line must not be blank or padded"
    for phrase in ("AI stocks", "Bitcoin", "12 months"):
        assert phrase in line, f"line must mention {phrase!r}"


def main():
    check_line(LINE)
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE, "read-back does not match the intended line"
    check_line(written)


if __name__ == "__main__":
    main()
