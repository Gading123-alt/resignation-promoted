"""One line to your boss you'd never send.

The joke's engine is a promotion pointed the wrong way: the boss's
11:47pm 'quick tweak' does not promote the employee, it promotes the
resignation letter sitting in Drafts. Priya in HR is the named witness,
her verbatim 'finally.' lands in a measured 40 seconds, and the closing
trade (two weeks for him, Sundays back for me) is the consequence.
"""

import os

LINE = (
    "Congrats, Dave: your Sunday 11:47pm 'quick tweak' promoted my resignation "
    "from Drafts to Sent, CC'ing Priya in HR \u2014 she replied 'finally.' "
    "in 40 seconds. You get two weeks; I get Sundays back."
)


def main() -> None:
    # Gate guard: the bounty caps the line at 200 characters; this one
    # sits at 192 (96% of the cap) so no anchor is wasted.
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
