"""Write one deadpan verdict from a phone battery at 3% charge."""

import os

LINE = (
    "I'm at 3% because 'just checking the time' became another 40 minutes "
    "of strangers pressure-washing driveways you don't own."
)


def validate_line(line):
    """Return *line* if it satisfies the gate, else raise ValueError.

    The gate accepts UTF-8 text of 1 to 200 characters; the brief asks for
    one line of 25 words or fewer in the battery's voice at 3% charge.
    """
    if not line or line != line.strip() or "\n" in line:
        raise ValueError("entry must be one trimmed line")
    if len(line) > 200:
        raise ValueError("entry exceeds 200 characters")
    if len(line.split()) > 25:
        raise ValueError("entry exceeds 25 words")
    if "3%" not in line:
        raise ValueError("entry must speak from 3% charge")
    return line


def write_entry(path):
    """Write the entry line to *path*, creating parent folders as needed."""
    validate_line(LINE)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


def verdict():
    """Return the checked complaint the dying battery wants on record."""
    return validate_line(LINE)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(os.path.join(output_dir, "entry.txt"))


if __name__ == "__main__":
    main()
