#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint — variant B.

Writes the final one-liner to /output/entry.txt first, then mirrors the
same bytes to entry.txt in the repo root (guarded: the grader sandbox mounts
the repo read-only, so a failed root copy must not crash the run).
Stdlib only, no network, deterministic.
"""

import os

JOKE = "My guest Wi-Fi password is 'password'. Strangers connect from the sidewalk before knocking \u2014 my router has more friends than I do."

# Gate self-check: the competition requires a 1-140 character punchline.
assert 1 <= len(JOKE) <= 140, "joke must fit the 1-140 character gate"


def main() -> None:
    data = JOKE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "wb") as f:
            f.write(data)
    except OSError:
        pass


if __name__ == "__main__":
    main()
