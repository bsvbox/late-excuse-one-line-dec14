"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late, my neighbor's toddler hid my left shoe "
    "in the rice cooker, and I found it only when it started steaming."
)
assert 1 <= len(LINE) <= 160


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
