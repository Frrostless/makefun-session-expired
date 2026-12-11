#!/usr/bin/env python3
"""Session Expired entry program for make.fun.

Version 1, obituary: the session's death is announced like
a death notice - died at 14:32, survived by your unsaved
changes - and logging in becomes attending the funeral. The
setup borrows obituary form, the sting is the unsaved work
every reader has lost to a login screen, and the punchline
lands on the final word, where the form turns cruel.
"""

LINE = (
    "Your session died at 14:32, survived by your unsaved "
    "changes. Log in to attend the funeral."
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
