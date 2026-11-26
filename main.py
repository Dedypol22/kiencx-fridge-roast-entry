"""One-line entry for make.fun: "Roast the Smart Fridge: One Line, Best Laugh Wins".

Joke logic: the gag is a legalistic escalation from a machine that should
just keep food cold. A push notification is a real, specific smart-fridge
behaviour -- and here it delivers a courtroom move: the leftovers have
"filed for emancipation", as if the food itself hired a lawyer to escape
the fridge. The sting lands in the last word: food that has been sitting
there so long it is now a legal party with rights. One concrete image,
no clever twist to decode, no second sentence to explain it.
"""

import os

LINE = "The fridge sent a push notification: 'Your leftovers have filed for emancipation.'"
# LINE is exactly 82 characters: inside the 1-160 gate, with no trailing newline.


def output_dir():
    """Return the directory entry.txt must be written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    """Write the one-line entry and verify it round-trips exactly."""
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE, "entry.txt does not match LINE"
    assert 1 <= len(written) <= 160, "entry.txt must be 1-160 characters"
    assert "\n" not in written, "entry.txt must contain no newline"
    assert written.strip(), "entry.txt must not be only whitespace"
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
