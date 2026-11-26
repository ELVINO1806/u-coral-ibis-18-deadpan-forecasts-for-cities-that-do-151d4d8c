
import os

# One deadpan forecast for a city that does not exist, filed as-is.
ENTRY = "Tonight in Wobbleford: light rain, heavy regret, and a 40 percent chance the river changes its mind and takes the high street with it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)  # No trailing newline: the entry is exactly 134 chars.


if __name__ == "__main__":
    main()
