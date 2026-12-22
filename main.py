# Creative angle: the tree as an unpaid night-shift worker -- specific
# grievances (crooked star, no water, cat) ending in a small reversal
# where its complaint turns into the household's real Christmas wish.
# Final line: 166 characters, one line, tree's own voice.

TEXT = (
    "Three weeks I've held your crooked star, forty baubles and hot lights, "
    "standing bone-dry, cat up me twice while you slept -- you unwrap presents, "
    "I just want a drink."
)

assert "\n" not in TEXT
assert len(TEXT) <= 200

if __name__ == "__main__":
    print(TEXT)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        pass
