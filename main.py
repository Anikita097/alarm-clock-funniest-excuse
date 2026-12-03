"""The Alarm Clock's Funniest Excuse.

Writes one line, at most 100 characters, spoken by an alarm clock
giving its excuse for failing to wake its owner, to /output/entry.txt.
"""

import os

ENTRY = "I rang. You snoozed me nine times, then told your boss I never went off. I quit."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
