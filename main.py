"""One-line entry: writes the line to /output/entry.txt (./output/entry.txt locally)."""
import os

LINE = "I didn't drop your call — I heroically intercepted a microwave, three baby monitors, and your neighbor's firmware update so your voice could die with dignity."


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
