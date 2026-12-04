#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days — writes the one-line plan to /output/entry.txt."""
import os

ENTRY = "Spend $18 on six $3 thrift-store lamps, clean and polish them, list each at $15 on Marketplace by Wednesday; $7 covers bulbs and bus fare. If none sells by Friday, cut to $10 — still $60."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
