#!/usr/bin/env python3
"""Session Expired entry program for make.fun.

Version 3, take a number: the expired session is reframed
as a bureaucratic queue - take a number, prove you are you,
re-enter everything - and the punchline is that the number
is 47 while you are the only one here. The concrete queue
detail carries the sting: the wait is pointless and the
re-entry is total, and the queue is imaginary.
"""

LINE = (
    "Session expired. Take a number, prove you are you, and "
    "re-enter everything. The number is 47. You are the only "
    "one here."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"notice line length {len(LINE)} over cap"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(LINE + "\n")


if __name__ == "__main__":
    main()
