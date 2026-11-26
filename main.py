"""One Line, One Laugh — make.fun entry generator.

Writes one original one-line joke to /output/entry.txt. The joke is
a fixed literal: a father who has paid a monthly fee since 2009 for
a ringtone that turns out to be his own voicemail greeting, and who
still lets it ring twice before answering himself.

Entry structure — three beats joined into a single line:

1. Setup:    "My dad has paid $4.99 a month since 2009 for a ringtone"
              — establishes the long-running, oddly specific habit.
2. Twist:     "his own voicemail greeting"
              — reveals the ringtone is his own voice, not a song.
3. Punchline: "which he still lets ring twice before answering himself"
              — he treats his own greeting as a call he must answer.

The beats are joined with ": " after the setup and ", " before the
punchline, then closed with a single period. The finished line is
exactly 141 characters.

Contest limits enforced here: the entry must be a single line of
1-200 characters with no leading/trailing whitespace and no control
characters. EXPECTED_CHARS pins the exact length of this fixed entry
so any accidental edit to the wording fails loudly instead of
silently submitting a different joke.

The output is fully deterministic: no randomness, no clock, no
network, no input files. Running this script twice produces the
same byte-for-byte file.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200
# Exact length of the fixed entry below. The joke text is frozen;
# this constant exists so a typo in a beat is caught at runtime
# instead of changing the submitted line.
EXPECTED_CHARS = 141

# The joke, assembled from its three beats. Keeping the beats separate
# makes the setup / twist / punchline structure visible without
# changing the final single line.
SETUP_BEAT = "My dad has paid $4.99 a month since 2009 for a ringtone"
TWIST_BEAT = "his own voicemail greeting"
PUNCHLINE_BEAT = "which he still lets ring twice before answering himself"


def compose_joke():
    """Return the entry as one single line.

    Joins the three beats (setup, twist, punchline) with ": " and
    ", " and a trailing period. The beats are constants, so the
    result is always the same 141-character line.
    """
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
    if len(entry) != EXPECTED_CHARS:
        print(
            "error: entry must be exactly %d characters, got %d"
            % (EXPECTED_CHARS, len(entry)),
            file=sys.stderr,
        )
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
