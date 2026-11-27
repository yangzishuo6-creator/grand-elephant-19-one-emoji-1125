# A wordless postcard from a volcano trip.
import os
from pathlib import Path


TEXT = "🌋"


def main():
    output = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(TEXT + "\n")
    print(len(TEXT))


if __name__ == "__main__":
    main()
