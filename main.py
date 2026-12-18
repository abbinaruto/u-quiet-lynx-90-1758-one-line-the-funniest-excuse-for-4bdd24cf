"""One line: the funniest excuse for being late to work.

The joke needs one clean reversal. A lost bus driver is a delay anyone
can picture; being handed the wheel turns the passenger into the rescue
service, which makes the lateness sound heroic instead of careless. The
line stays sayable to a manager in one breath, and the last clause --
returning both of us -- quietly admits the driver needed saving too.
"""

import os

TEXT = (
    "Sorry — my bus driver got lost, handed me the wheel, "
    "and I have only just returned both of us to the correct route."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
