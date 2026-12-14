"""One funny line about daily life with AI assistants.

Writes the entry line to /output/entry.txt, deterministically:
the same bytes on every run. The gate is 1 to 140 UTF-8 characters,
not only white space, so the line is validated before it is written
and the written bytes are verified afterwards.
"""

import os

LINE = (
    "My AI notetaker crashed our anniversary dinner, caught "
    "'pass the salt' and 1 sigh, then emailed action items: "
    "buy salt; communicate better."
)

# The beats the joke is built on; if an edit drops one, fail loudly
# instead of silently shipping a weaker line.
BEATS = (
    "AI notetaker",
    "anniversary dinner",
    "pass the salt",
    "1 sigh",
    "action items",
    "buy salt",
    "communicate better",
)


def validate(line):
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, gate is 1..140")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    for beat in BEATS:
        if beat not in line:
            raise ValueError(f"missing beat: {beat!r}")


def main():
    validate(LINE)
    data = LINE.encode("utf-8")
    # Byte guard: the gate counts characters, the file holds UTF-8 bytes;
    # refuse a line whose encoding would drift from what was validated.
    if len(data) < len(LINE):
        raise ValueError("utf-8 byte length shorter than character count")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("written bytes differ from the entry line")
    print(f"wrote {len(LINE)} characters ({len(data)} bytes) to {path}")


if __name__ == "__main__":
    main()
