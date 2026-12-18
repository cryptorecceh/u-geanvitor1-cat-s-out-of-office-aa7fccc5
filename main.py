#!/usr/bin/env python3
"""Cat's out-of-office auto-reply, filed under formal objection.

The cat tried sabotage first: passport hidden, suitcase occupied.
The human left anyway, so the auto-reply is the protest, and any
email that arrives during the vacation will be sat on. This entry
keeps the reply in one constant, guards it against the 200-char
single-line gate, and writes it to entry.txt in the output dir.
"""

import os
import sys

REPLY_PARTS = [
    "Auto-reply from the cat:",
    "I hid her passport Tuesday,",
    "slept in her suitcase Wednesday,",
    "she left Thursday anyway —",
    "your email is filed under formal objection",
    "and will be sat on.",
]

CHAR_LIMIT = 200


def reply():
    """Join the beats into the one line that gets judged."""
    return " ".join(REPLY_PARTS)


def check_gate(text):
    """Reject anything the gate would reject, before writing."""
    problems = []
    if not isinstance(text, str):
        problems.append("not text")
    else:
        if text != text.strip() or not text:
            problems.append("blank or padded")
        if any(mark in text for mark in ("\n", "\r")):
            problems.append("more than one line")
        if len(text) > CHAR_LIMIT:
            problems.append("over %d characters" % CHAR_LIMIT)
    if problems:
        raise ValueError("; ".join(problems))
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = check_gate(reply())
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("%d chars -> %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
