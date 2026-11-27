#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
No network, no randomness, deterministic: the same text every run.
The text is 291 characters, within the 1-1000 character gate.
"""
import os

TEXT = (
    "After the last entry, the room goes quiet again. "
    "The lamp is still warm. "
    "You stayed through every stranger's words, "
    "giving the hundredth the same care as the first. "
    "Here is one page that does not ask to be judged, "
    "only read slowly, like a letter left on a kitchen table "
    "in the morning light."
)


def write_entry(text: str, out_dir: str) -> str:
    """Write one entry text and return the path written."""
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "entry must not be only white space"
    text.encode("utf-8")  # fail fast if the text is not valid UTF-8
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return path


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    write_entry(TEXT, out_dir)


if __name__ == "__main__":
    main()
