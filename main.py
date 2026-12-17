"""One line: the worst advice I ever actually followed."""

import os

# Revised pick (see RESEARCH.md): the giver's authority is the joke — Dad is a
# mechanic, the victim is a driving-school car, the pads outlive the repair bill.
LINE = (
    "Dad the mechanic taught me: 'Brake late, save the pads.' "
    "I rear-ended a driving-school car at 12 mph; repairs: $2,309. Pads survived."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
