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


def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    assert TEXT.strip(), "entry must not be only white space"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
