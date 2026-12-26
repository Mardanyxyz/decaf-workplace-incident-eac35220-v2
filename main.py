"""Decaf Workplace Incident: a one-line excuse for dozing off in a meeting.

The program writes a single clean excuse to /output/entry.txt.
The joke turns on one concrete detail: the coffee was decaf, so the
nap gets reclassified, in the final clause, as a workplace incident.
"""

import os

EXCUSE = (
    "Sorry \u2014 that coffee was decaf, so legally this nap "
    "counts as a workplace incident."
)

MAX_CHARS = 160


def build_entry():
    """Return the excuse as one line of text."""
    line = " ".join(EXCUSE.split())
    return line


def check_entry(text):
    """Check the gate: UTF-8 text, 1 to 160 characters, not only space."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert "\n" not in text, "entry must be one line"
    text.encode("utf-8")
    return len(text)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def sentence_count(text):
    """Count sentence-ending punctuation in the excuse."""
    return sum(text.count(mark) for mark in ".!?")


def main():
    text = build_entry()
    count = check_entry(text)
    sentences = sentence_count(text)
    assert sentences == 1, sentences
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    print(text)
    print(f"chars={count} sentences={sentences} path={path}")


if __name__ == "__main__":
    main()
