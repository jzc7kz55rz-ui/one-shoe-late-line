# Late-to-work excuse: dressed, seated, defeated by one shoe.
"""Write the late excuse line to the entry file."""

from os import makedirs
from os.path import join

ENTRY = "Sorry I'm late: I got fully dressed, sat on my bed to put on one shoe, and woke up 40 minutes later still holding it like evidence."
LIMIT = 160


def checked_entry():
    cleaned = ENTRY.strip()
    if not 1 <= len(cleaned) <= LIMIT:
        raise ValueError("late excuse line is outside the gate")
    return cleaned


def destination():
    folder = "/output"
    try:
        makedirs(folder, exist_ok=True)
    except OSError:
        return "entry.txt"
    return join(folder, "entry.txt")


def main():
    target = destination()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(checked_entry())
    return 0


raise SystemExit(main())
