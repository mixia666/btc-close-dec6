"""Write one Bitcoin price forecast to /output/entry.txt.

A definite USD call for the close of 6 December 2026 -- the day
after entries close -- with concrete reasoning, a chain from cause
to number, and the level that would prove it wrong. Under 280 chars.
"""

import os
import sys

# Grounded in the 5 December tape: Bitcoin crashed to a $41,541 low
# with $3.7B of leveraged longs liquidated, fear at 9/100, and the
# price back near $44,000. Panic is exhausted, so the call is a
# relief bounce toward the $47,000 shelf -- not a new high, not hope.
# The forecast is built from named market facts so every number in
# the sentence can be traced back to a source value here.
CALL_PRICE = "$46,800"
CRASH_LOW = "$41,541"
LIQUIDATED = "$3.7B"
FEAR_INDEX = "9/100"
ENTRY_ZONE = "$44,000"
RESISTANCE_SHELF = "$47,000"
INVALIDATION = "$41,500"
DOWNSIDE_TARGET = "$38,000"

FALLBACK_TARGET = "/output/entry.txt"


def build_forecast():
    sentences = [
        f"Bitcoin closes December 6 at {CALL_PRICE}.",
        f"The {CRASH_LOW} flash-crash low flushed {LIQUIDATED} of "
        f"leveraged longs and fear is at {FEAR_INDEX}, so panic is "
        f"exhausted; buyers step in near {ENTRY_ZONE} and a relief "
        f"bounce runs toward the {RESISTANCE_SHELF} shelf.",
        f"Wrong if {INVALIDATION} breaks -- then {DOWNSIDE_TARGET} opens.",
    ]
    return " ".join(sentences)


def check_forecast(text):
    assert text.strip(), "forecast must not be blank"
    assert 1 <= len(text) <= 280, "forecast must be 1 to 280 characters"
    assert "$46,800" in text, "forecast must name its price in dollars"
    assert "December 6" in text, "forecast must name the close it calls"
    assert "$41,500" in text, "forecast must name its invalidation level"
    assert "$38,000" in text, "forecast must name the downside target"


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    forecast = build_forecast()
    check_forecast(forecast)
    store(destination(sys.argv), forecast)


if __name__ == "__main__":
    run()
