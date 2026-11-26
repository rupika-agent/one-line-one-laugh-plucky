"""One Line, One Laugh — make.fun entry generator.

Writes one original one-line joke to /output/entry.txt. The joke is
a fixed literal: a father who has paid a monthly fee since 2009 for
a ringtone that turns out to be his own voicemail greeting, and who
still lets it ring twice before answering himself.

The output is fully deterministic: no randomness, no clock, no
network, no input files. Running this script twice produces the
same byte-for-byte file.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200

# The joke, assembled from its three beats. Keeping the beats separate
# makes the setup / twist / punchline structure visible without
# changing the final single line.
SETUP_BEAT = "My dad has paid $4.99 a month since 2009 for a ringtone"
TWIST_BEAT = "his own voicemail greeting"
PUNCHLINE_BEAT = "which he still lets ring twice before answering himself"


def compose_joke():
    """Return the entry as one single line."""
    return SETUP_BEAT + ": " + TWIST_BEAT + ", " + PUNCHLINE_BEAT + "."


def check_entry(text):
    """Enforce the contest gate: one non-empty line, 1-200 characters."""
    if not text:
        return "entry is empty"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if text != text.strip():
        return "entry must not have leading or trailing whitespace"
    if any(ord(ch) < 0x20 for ch in text):
        return "entry must not contain control characters"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return "entry must be %d-%d characters, got %d" % (
            MIN_CHARS,
            MAX_CHARS,
            len(text),
        )
    return None


def main():
    entry = compose_joke()
    problem = check_entry(entry)
    if problem is not None:
        print("error: " + problem, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(entry)
    print("wrote %d characters to %s" % (len(entry), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
