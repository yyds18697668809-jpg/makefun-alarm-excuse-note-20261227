"""Your Alarm Clock Writes Your Excuse Note.

The note starts as an excuse and turns into evidence: the alarm
rang on time, the owner snoozed it in his sleep, then blamed
traffic from inside his own bed. The alarm keeps the timestamps
and stops covering for him for free.
"""

import os

LINE = (
    "Please excuse him: I rang at 6:30, he snoozed me mid-dream and "
    "rehearsed 'traffic was awful' to the ceiling—awake enough to "
    "lie means awake."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod(output_path, 0o644)
    except OSError:
        # Local run outside the gate sandbox: fall back to ./entry.txt.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
        os.chmod("entry.txt", 0o644)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
