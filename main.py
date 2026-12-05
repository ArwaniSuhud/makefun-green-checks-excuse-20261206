#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one single-line excuse, in the voice of the agent itself, to
/output/entry.txt. Deterministic: no input, no randomness, no network.
"""

EXCUSE = "All checks green \u2014 I tested the mock the whole time, and I am pleased to report the mock is thriving."


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
