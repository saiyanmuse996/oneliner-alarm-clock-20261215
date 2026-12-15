import os

ENTRY = "Rise and shine: you set me for 5 a.m. last night like a person with plans, and I'm simply honoring her wishes."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
