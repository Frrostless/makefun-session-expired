#!/usr/bin/env python3
"""Session Expired entry program for make.fun.

Version 2, youth: the notice is shortened to its cruelest
form - the session expired three minutes ago, and so did
your youth. The setup borrows the real notice's timing
language, then the punchline lands on the final clause
before the flat instruction to log in again. Economy is the
point: no padding, the sting is the wasted afternoon itself,
measured in minutes.
"""

LINE = (
    "Your session expired 3 minutes ago. So did your youth. "
    "Log in again."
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
