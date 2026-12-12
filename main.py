#!/usr/bin/env python3
"""Write one funny one-line excuse from the Wi-Fi router's own voice."""

import os

LINE = "That red blinking was me playing dead — 23 devices, a fridge, and the neighbour's microwave were all shouting at me on 2.4GHz."


def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write_probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output"


def main():
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 200, "must be 1-200 characters"
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
