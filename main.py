#!/usr/bin/env python3
"""A late excuse with three culprits and one furry checkpoint.

Calendar, alarm, and cat each take a share of the blame, so the line
escalates instead of repeating one joke; the border-checkpoint image
is the part worth repeating to a friend.
"""
import os
import sys

EXCUSE = (
    "Sorry I'm late — my calendar moved the meeting, my alarm "
    "negotiated a snooze, and my cat sat on my shoes like a tiny, "
    "furry border checkpoint."
)
LIMIT = 200  # the excuse itself runs 142 characters


def send():
    assert len(EXCUSE) <= LIMIT, "excuse must fit one line"
    line = " ".join(EXCUSE.split())[:LIMIT].rstrip()
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        directory = os.path.dirname(target)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        os.chmod(target, 0o644)
    except OSError as error:
        print(f"could not save entry: {error}", file=sys.stderr)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(send())
