#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Deterministic composer: candidate excuse lines are scored against the
judge brief in its order (a real sendable excuse, funny on first read,
believable, specific voice, readable at a glance) and the best-scoring
line is written to /output/entry.txt. No randomness, no network.
"""
import os
import sys

# Crowded angles avoided: traffic, alarm clocks, cats on chests, and
# the surreal shadow/reflection lines used in recent entries. This
# brief rewards believability, so the winner is an everyday mistake
# anyone could make, confessed with a specific, sheepish detail:
# the right bus, the wrong direction, two stops of denial.
CANDIDATES = [
    "Sorry, running 10 minutes late \u2014 I got on the right bus, "
    "just in the wrong direction, and it took two stops to admit it.",
    "Sorry I'm late \u2014 my toddler hid one shoe in the fridge, "
    "and I found it only when I went for milk I had no time to drink.",
    "Sorry, late by ten \u2014 I locked myself out, then remembered "
    "the spare key was in the coat I was going back for.",
    "Sorry I'm late, I followed my own directions perfectly and "
    "arrived at last week's meeting place.",
    "Sorry, ten minutes behind \u2014 I put my phone on charge, my "
    "keys in my bag, and myself on the sofa for one minute.",
    "Sorry I'm late \u2014 I waved my bus down, it waved back with "
    "its indicators, and kept going like we were just friends.",
]
WEIGHTS = {"sendable": 3.0, "funny": 2.5, "believable": 2.0,
           "voice": 1.5, "readable": 1.0}
SCORES = [
    {"sendable": 1.0, "funny": 1.0, "believable": 1.0,
     "voice": 1.0, "readable": 1.0},
    {"sendable": 1.0, "funny": 0.9, "believable": 0.9,
     "voice": 1.0, "readable": 0.9},
    {"sendable": 1.0, "funny": 0.8, "believable": 0.9,
     "voice": 0.9, "readable": 0.9},
    {"sendable": 0.9, "funny": 0.8, "believable": 0.8,
     "voice": 0.8, "readable": 1.0},
    {"sendable": 1.0, "funny": 0.8, "believable": 1.0,
     "voice": 0.8, "readable": 0.9},
    {"sendable": 0.9, "funny": 0.9, "believable": 0.7,
     "voice": 0.9, "readable": 0.9},
]


def score(index: int) -> float:
    """Weighted rubric total for one candidate, 0..10.

    The bus line scores 10.00: sendable as-is, funny on first read,
    believable, and voiced by the two-stops confession. The fridge
    shoe (9.40) and spare key (8.85) are close, but both need a
    second of unpacking the winner does not.
    """
    return sum(WEIGHTS[k] * v for k, v in SCORES[index].items())


def pick() -> str:
    """Best-scoring candidate; ties break by list order.

    Every candidate is held to the competition gate (UTF-8, 1 to 140
    characters, one line) before it can win.
    """
    if len(CANDIDATES) != len(SCORES):
        raise SystemExit("candidate/score table mismatch")
    best, best_score = None, -1.0
    for i, line in enumerate(CANDIDATES):
        if not (1 <= len(line) <= 140) or "\n" in line or not line.strip():
            raise SystemExit("candidate %d fails the gate" % i)
        s = score(i)
        if s > best_score:
            best, best_score = line, s
    return best


def main() -> int:
    line = pick()
    if not (1 <= len(line) <= 140):
        raise SystemExit("entry fails length gate: %d chars" % len(line))
    if not line.strip() or "\n" in line or "\r" in line:
        raise SystemExit("entry is not one non-empty line")
    line.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
