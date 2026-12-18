"""One-line entry: the funniest excuse for missing a meeting.

Why the joke works: the excuse is itself a meeting, so the employee
was technically in one -- just the wrong one, alone, about the exact
problem it caused. "It ran long" is the deadpan punchline every boss
has heard about real meetings, applied to a meeting with nobody else
in it. It is sayable out loud in one breath, admits the fault without
inventing traffic or a sick dog, and the loop (missing meetings
because of a meeting about missing meetings) lands on first read.
"""

import os

LINE = (
    "Sorry, I was stuck in a meeting with myself about why I keep "
    "missing meetings, and it ran long."
)


def main():
    # Guards: fail loudly here rather than write a malformed entry.
    # The brief asks for one English sentence of at most 20 words
    # (this line is 19); the gate caps entry.txt at 150 characters
    # (this line is 95), so both limits hold with room to spare.
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= 150, "entry must be at most 150 characters"
    assert sum(LINE.count(mark) for mark in ".!?") == 1, (
        "entry must contain exactly one sentence-ending punctuation mark"
    )
    assert len(LINE.split()) <= 20, "entry must be at most 20 words"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
