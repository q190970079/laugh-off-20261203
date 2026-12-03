"""One-line laugh-off entry: writes a single funny line to the output file."""

import os

LINE = (
    "Breaking news: a local man finally read the terms and conditions "
    "— all 47 pages — and now legally owns a small goat."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def check_line(line):
    """Mirror the gate locally: one line, 1-200 chars, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main():
    line = check_line(LINE)
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # Write raw UTF-8 bytes with no trailing newline, so every run
    # produces exactly the same file.
    with open(path, "wb") as f:
        f.write(line.encode("utf-8"))


if __name__ == "__main__":
    main()
