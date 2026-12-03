"""Sell something absurd to the person who needs it least - one line."""

CANDIDATES = [
    # life insurance -> ghost (already dead)
    "For only $8 a month, our life insurance protects your loved ones if anything should happen to you — again.",
    # alarm clock -> rooster (is the alarm)
    "Only $9, this alarm clock wakes the whole farm at 5 a.m. so you can finally sleep in — it crows, you don't.",
    # life jacket -> goldfish (lives underwater)
    "Sir, this $19 life jacket keeps you safely afloat on the surface, ideal for the days you tire of breathing underwater.",
    # running shoes -> snail (slowest commuter)
    "These $39 running shoes will shave minutes off your commute — you'll be home before next Tuesday, guaranteed.",
    # sunglasses -> mole (lives in darkness)
    "Just $15, these sunglasses cut the glare completely — perfect for a life spent underground in total darkness.",
    # diet plan -> skeleton (nothing left to lose)
    "Only $12, our diet plan melts those last stubborn pounds — in weeks you'll be nothing but bone, guaranteed.",
]

# Final pick: life insurance -> ghost. Conviction first (real monthly price +
# protects loved ones, a nudge a buyer could act on), absurdity dead straight,
# laugh lands on the very last word "again", original pair (not comb/bald),
# and every word earns its place at ~106 chars.
SELECTED = CANDIDATES[0]


def main() -> None:
    text = SELECTED.strip()
    assert "\n" not in text and "\r" not in text, "must be one line"
    assert 1 <= len(text) <= 199, f"length {len(text)} out of range"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        import os

        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
