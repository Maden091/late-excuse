#!/usr/bin/env python3
"""Late excuse entry: a single sentence, delivered plainly.

Most late excuses blame traffic or technology. This one blames
household logistics: a small child, a missing shoe, and a
refrigerator that briefly became a shoe cupboard. The closing
courtesy toward the milk is what turns an explanation into a
joke, so the sentence is assembled from two halves that keep
that beat intact.
"""

import os

# First half states the facts; second half pays them off. They
# are stored separately so the timing of the punchline can be
# adjusted without rewriting the setup.
FACTS = "Sorry I'm late — my toddler hid my shoe in the fridge, "
PAYOFF = "and I found it only after apologising to the milk."

# The bounty gate: the whole excuse must fit in 160 characters.
CHARACTER_LIMIT = 160


def compose() -> str:
    """Stitch the two halves into the finished sentence."""
    return FACTS + PAYOFF


def validate(line: str) -> str:
    """Refuse anything that is not one clean, in-budget line."""
    if not line.strip() or line != line.strip():
        raise ValueError("excuse must not be blank or padded")
    if any(ch in line for ch in ("\n", "\r", "\t")):
        raise ValueError("excuse must occupy exactly one line")
    if len(line) > CHARACTER_LIMIT:
        raise ValueError("excuse is longer than the 160-char gate")
    return line


def enforce_brief(line: str) -> str:
    """Second guard, aimed at the brief rather than the format.

    The excuse has to read as something a person would say out
    loud: it opens with the apology, stays a single sentence,
    and never reaches for the stock culprits the judges have
    seen a thousand times.
    """
    if not line.startswith("Sorry I'm late"):
        raise ValueError("excuse must open with the apology")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    banned = ("traffic", "alarm", "dog ate", "bus was late")
    lowered = line.lower()
    for culprit in banned:
        if culprit in lowered:
            raise ValueError(f"stock culprit not allowed: {culprit}")
    return line


def deliver(line: str) -> None:
    """Hand the line to the grader file when /output is present.

    The harness collects /output/entry.txt; on a plain local
    run that folder may not exist, and printing alone is the
    correct behaviour there. Either way stdout shows the line.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        pass
    print(line)


def main() -> int:
    deliver(enforce_brief(validate(compose())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
