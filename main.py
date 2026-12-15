#!/usr/bin/env python3
"""Dan Gave Away My Parking Spot: a one-line excuse for a missed 9 AM call.

The sting is not the dead headset, it is what filled the gap: Dan gave
the update, then gave away the parking spot too. One small cable hunt,
one colleague promoted by default, one concrete loss nobody forgets.
No alarm clock, no traffic, just a morning that kept going without
its owner and a spot that will not be there tomorrow either.
Forgivable, because everyone has hunted a cable; stinging, because
the parking spot is gone for good.
"""
import os
from pathlib import Path

TEXT = (
    "Sorry, my headset died at 9:01; by the time I found its cable, "
    "Dan had given my update and my parking spot away."
)
GATE = 120


def validate(text: str) -> None:
    """Hold the excuse to the bounty gate: one line, 1 to 120 chars."""
    if not 1 <= len(text) <= GATE:
        raise ValueError(f"text is {len(text)} characters, gate is {GATE}")
    if "\n" in text:
        raise ValueError("excuse must stay on one line")
    # The joke needs both beats: the dead headset and Dan's giveaway.
    for beat in ("headset died at 9:01", "Dan had given my update",
                 "my parking spot away"):
        if beat not in text:
            raise ValueError(f"excuse lost the {beat!r} beat")
    # Dodge the stock lines the brief warns against.
    for stock in ("alarm", "traffic", "overslept", "snooze"):
        if stock in text.lower():
            raise ValueError(f"excuse uses the stock {stock!r} line")


def output_dir() -> Path:
    """The harness names the output directory; locally it is ./out."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))


def main() -> None:
    validate(TEXT)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print(f"{len(TEXT)}/{GATE} characters")


if __name__ == "__main__":
    main()
