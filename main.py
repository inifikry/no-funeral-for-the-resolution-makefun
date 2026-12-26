"""Write a one-line review of my own life in 2026 to /output/entry.txt."""

import os

LINE = (
    "★★☆☆☆: The hero survived twelve rent payments and 4,000 unread emails, "
    "but his New Year's resolution died on January 3rd and nobody held a funeral."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
