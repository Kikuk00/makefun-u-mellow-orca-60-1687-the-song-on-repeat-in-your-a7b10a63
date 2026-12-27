"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "'Levitating' looped 4 hours while I mopped my flooded kitchen at "
    "2 a.m. because my phone sat across the water; Dua Lipa turned wet "
    "socks and ruined boxes into a music video."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
