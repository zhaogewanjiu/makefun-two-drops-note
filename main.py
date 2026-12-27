"""Two drops left: a passive-aggressive note to the coworker who never brews.

One line, self-checked against the bounty cap before writing.
"""

import os

LINE = "Dear coworker: two drops is not 'some left,' it's a tasting menu. Next time finish it or brew it — the rest of us also have a 9 a.m. and feelings. — Table 4, still uncaffeinated"
CAP = 180


def write_entry():
    assert len(LINE) == 177, len(LINE)
    assert len(LINE) <= CAP, (len(LINE), CAP)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()
