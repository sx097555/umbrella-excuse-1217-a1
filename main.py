"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

Three candidates, compared pairwise against the judging criteria
(funny on first read with a sharp twist; umbrella-specific concrete
detail; wit, quotability and originality; one English line, <=280 chars):

A. "Sorry, I saw the rain and remembered I'm basically a kite with
   commitment issues — one gust and I'd be introducing myself to a
   pigeon in the next postcode."
B. "I didn't vanish — I eloped with a gust of wind; he promised me
   Paris, ditched me in a puddle behind the bakery, and now my bent
   ribs spell 'regret' every time it drizzles."
C. "In my defence, you only ever call me when it's raining, you shove
   me headfirst into a wet bag afterwards, and frankly the bus
   shelter treats me like a person."

A vs C: A has a vivid kite/pigeon image but leans on the generic
fear-of-wind trope; C is more original and quotable (a neglected-
partner grievance in the umbrella's own voice) yet explains resentment
rather than the actual vanishing, so its twist lands softer.
C vs B: C wins on dry wit, but B wins on concrete umbrella detail —
gust, puddle, bent ribs — and on narrative: elopement, broken promise,
humiliating landing, all in one breath.
A vs B: both use wind, but A merely fears it while B runs off with it;
the Paris-to-puddle drop is the sharpest reversal of the three and the
bent-ribs image could belong to nothing but an umbrella.

Winner: B. It is the only candidate that is simultaneously a vanishing
story, a love story gone wrong, and unmistakably an umbrella talking.
"""

import os

ENTRY = (
    "I didn't vanish — I eloped with a gust of wind; he promised me "
    "Paris, ditched me in a puddle behind a bakery, and now my bent "
    "ribs spell 'regret' every time it drizzles."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
