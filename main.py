"""One Percent, One Last Line.

Writes one dramatic, funny final line from a smartphone at 1% battery
to /output/entry.txt (1-159 characters, per the bounty gate).

Drafting notes (two polish iterations over ten candidates):
  Iteration 1 compared angles: the ignored low-battery warnings, a
  farewell to the charger, "one more scroll", surviving drops and a
  toddler, 4,000 forgotten screenshots, and a plea to the outlet.
  The warnings angle won: it is unmistakably this exact moment, it
  escalates in a rule of three, and it can end on a single punch word.
  Iteration 2 tightened that winner: "whispered" (the screen dimming)
  beat "screamed"; a full stop before the farewell gives the line its
  comic pause; "please" adds the pleading, dying-phone voice; and
  "ignored" beat "unplugged" as the final word because it blames the
  owner, which is where the laugh is.
"""

import os

# The shortlist the final line was chosen from (all under 160 chars).
CANDIDATES = [
    "Tell my charger I loved it. I dimmed, I begged at 20%, I waited - and you still opened one more video.",
    "I survived drops, a toddler, and your pocket keys. But sure, let's see if 1% lasts one more video.",
    "This is my last percent. Spend it wisely - no, not on another video of a cat falling off a couch.",
    "I warned you at 20%, begged at 10%, whispered at 5%. Tell my charger I died as I lived: ignored.",
    "Please tell the outlet I tried to reach it. I was dimming, not being dramatic - okay, a little dramatic.",
    "If anyone asks, I didn't die at 1%. I was murdered by 'just one more scroll.'",
    "My final wish: delete the 4,000 screenshots you'll never look at. I'll die knowing I carried less.",
    "Don't cry. Just plug me in and pretend this was a dramatic nap, not your third warning ignored.",
    "Tell Wi-Fi I loved her, tell the charger I'm sorry, and tell your thumb: this scroll is on you.",
    "I have 1% left, so make it count: no flashlight, no video, just - oh, you're filming this, aren't you?",
]

LINE = (
    "I warned you at 20%, begged at 10%, whispered at 5%. "
    "Please tell my charger I died as I lived: ignored."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159, len(LINE)
    assert LINE.strip() == LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local run outside the grader sandbox.
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
