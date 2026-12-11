#!/usr/bin/env python3
"""Write the 3-ingredient recipe line to /output/entry.txt (stdlib only)."""
import os

LINE = (
    "Scallops, butter, lemon: pat the scallops bone-dry, sear hard in "
    "foaming butter, squeeze lemon off the heat \u2014 golden crust, "
    "sweet, briny centre, fine dining."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
