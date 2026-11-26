"""One-Liner Laughs: a single funny line, written to the grader output.

The joke is appliance dishonesty: a washing machine labels a cycle "quick
wash", the cycle takes 47 minutes, and the verdict is not that the machine
is slow but that it is lying. 90 characters, one line, all ASCII; the turn
lands twice (the number, then the verdict), the punchline is the final two
words, and short is also a tie-break asset (fewer bytes wins exact ties).
"""

import os

LINE = "My washing machine's 'quick wash' takes 47 minutes; it's not quick, it's just less honest."

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE and LINE == LINE.strip(), "entry must be one clean line"
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
