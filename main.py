"""The 5 A.M. Alarm Clock Text-Off: one smug text from the appliance."""

import os

ENTRY = (
    "Rise and shine: you set me for 5 a.m. last night like a person "
    "with plans, and I'm simply honoring her wishes."
)
LIMIT = 140


def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is {LIMIT}")
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = "output/entry.txt"
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)}-char text to {target}")


if __name__ == "__main__":
    main()
