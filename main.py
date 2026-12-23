#!/usr/bin/env python3
"""One-line excuse from a Wi-Fi router that dropped your call.

The router frames the drop as protection, and the punchline lands last.
"""
import os

ENTRY = (
    "I dropped your call to protect you: he was about to say "
    "'per my last email,' and my firewall has standards."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
