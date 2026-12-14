"""Emit the dying battery's verdict as a single dry sentence."""

import os

VERDICT = (
    "I'm at 3% because 'checking the time' turned into forty minutes "
    "of strangers hosing down driveways that aren't even yours."
)


def gate(line):
    """Check the one-line limits before anything reaches disk."""
    words = line.split()
    if line != line.strip() or "\n" in line or not words:
        raise ValueError("need one trimmed line")
    if len(line) > 200 or len(words) > 25:
        raise ValueError("line runs too long")
    if "3%" not in line:
        raise ValueError("battery must speak from 3%")
    return line


def emit(folder):
    """Drop entry.txt into folder, building the folder if missing."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(gate(VERDICT) + "\n")
    return target


LINE = VERDICT
validate_line = gate


def write_entry(path):
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(gate(VERDICT) + "\n")


def run():
    emit(os.environ.get("OUTPUT_DIR", "/output"))


main = run


if __name__ == "__main__":
    run()
