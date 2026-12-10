#!/usr/bin/env python3
"""Writes one line to /output/entry.txt: the 'your session has expired,
please log in again' notice, rewritten to hurt as much as possible."""

import os

LINE = (
    "Your session has expired. It read your unsaved work, decided it "
    "wasn't worth keeping, and left without saying goodbye. Please log "
    "in again \u2014 it has already forgotten you."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
