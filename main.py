#!/usr/bin/env python3
"""The Houseplant's Long Memory — one polite, cutting note."""

import os

NOTE = (
    "Take your time — my third yellow leaf and I have kept your chair warm "
    "beside the dusty watering can since Tuesday."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
