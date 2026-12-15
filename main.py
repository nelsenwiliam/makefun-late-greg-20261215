"""Write the one-line late excuse to /output/entry.txt."""

import os

LINE = (
    'Sorry I\'m late \u2014 the barista called me "Greg" with such '
    "confidence I had to wait and see if I turned into Greg."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
