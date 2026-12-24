"""Write the Wi-Fi router's one-line excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry, I dropped your call to flirt with the microwave — same "
    "2.4 GHz, warmer personality, and it never asks why I'm blinking."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
