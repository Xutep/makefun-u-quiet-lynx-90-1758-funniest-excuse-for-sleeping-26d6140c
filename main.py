"""Write one short excuse for sleeping through an alarm."""

import os

EXCUSE = (
    "Sorry... I heard it, thought 'someone else's problem,' "
    "then woke at 9:12 remembering I live alone."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
