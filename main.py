#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry.

Writes one text message from a thirsty houseplant to its owner after a
week without water, as a single line of at most 20 words.
"""

LINE = "Seven days dry. Your ice melted on my soil today. It did your job."


def check_gate(line: str) -> None:
    """Fail loudly if the line would break the contest gate."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if len(line.split()) > 20:
        raise ValueError(f"entry must be at most 20 words, got {len(line.split())}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    import os

    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
