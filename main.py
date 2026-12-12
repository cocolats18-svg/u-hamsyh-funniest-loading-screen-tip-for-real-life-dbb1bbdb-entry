#!/usr/bin/env python3
"""Write one loading-screen tip for real life to /output/entry.txt."""

import os

LINE = (
    "Tip: Pre-rinsing a plate so the dishwasher can wash it means "
    "you have successfully washed the same plate twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
