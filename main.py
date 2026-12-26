"""One excuse, blurted the second its owner wakes up in a meeting.

The joke turns the nap into the better-run meeting: the dream kept
an agenda, reached a decision, and adjourned on schedule, which is
more than the real meeting managed. The program writes that single
line to /output/entry.txt, exactly the same on every run.
"""

import os

# Apology first, indictment second: that order is the joke.
OPENING = "Sorry, I dozed off — my dream ran a better meeting:"
PAYOFF = "it had an agenda, made a decision, and ended on time."

EXCUSE = OPENING + " " + PAYOFF


def main():
    if "\n" in EXCUSE:
        raise ValueError("the excuse must stay on one line")
    if not 1 <= len(EXCUSE) <= 160:
        raise ValueError("the excuse must fit in 160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
