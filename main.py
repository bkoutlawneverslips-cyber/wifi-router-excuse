"""Wi-Fi router excuse entry: writes one line (<=160 chars) to /output/entry.txt.

Locally, when /output does not exist, writes ./output/entry.txt instead.
"""
import os

LINE = "I dropped your call to save you: the microwave was eavesdropping, the baby monitor was judging, and you needed a dramatic pause."


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
