"""Write the funniest excuse for being late to work entry to entry.txt."""

import os

ENTRY = (
    "The elevator stopped at every floor to gossip with the "
    "other elevators, and I was its plus-one."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140 and "\n" not in ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
