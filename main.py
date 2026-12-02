"""One Pound, One Perfect Banana Cake — make.fun entry program.

Writes the winning recipe text, byte for byte, to entry.txt inside the
output directory the grader provides (MAKEFUN_OUTPUT_DIR, or /output).

The recipe is a complete classic banana cake built on one pound each of
flour, butter, sugar, eggs and very ripe bananas, with every amount in
pounds and grams, mixing and baking steps with times and temperatures,
two variations and three fail-proof tips. Two concrete mechanisms carry
it: brown butter (hazelnut smell) and a 10-minute batter rest so the
flour drinks the banana juice.
"""

import os
import stat

ENTRY_TEXT = (
    "ONE POUND, ONE PERFECT BANANA CAKE. 1 lb (454 g) each: flour, butter, "
    "sugar, eggs (9), very ripe bananas (4, black-spotted). Heat oven "
    "175\u00b0C/350\u00b0F; butter a 9x5-in loaf tin. Brown butter till it "
    "smells like hazelnuts; cool 5 min. Mash bananas till they weep juice. "
    "Whisk butter + sugar pale, beat in eggs one by one, stir in bananas, "
    "fold in flour till streaks vanish \u2014 then rest 10 min so the flour "
    "drinks the banana juice. Bake 55-60 min until a skewer comes out clean "
    "and the top splits in a deep golden crack. Cool 15 min. Inside: dark, "
    "sticky crumb smelling of hazelnut toffee and warm banana. VARIATIONS: "
    "1) Fold in 100 g dark chocolate chunks and flaky salt on top. 2) Brown "
    "sugar + sliced banana in the tin first, for a caramel upside-down top. "
    "TIPS: Moist crumb \u2014 rest the batter, stop at the last streak; "
    "overbeating dries it out. Even rise \u2014 eggs and butter at room "
    "temperature, tap tin once, middle shelf. Banana flavour \u2014 "
    "black-spotted bananas; a pinch of salt makes banana louder."
)


def output_path():
    """Resolve the entry file path from the grader's output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def check_entry(text):
    """Mirror the sealed gate: UTF-8 text, 1-1000 chars, not only whitespace.

    Raises SystemExit with a clear message instead of writing an entry the
    gate would refuse, so a bad text can never reach the judge.
    """
    if not text or not text.strip():
        raise SystemExit("entry text is empty or only whitespace")
    if len(text) > 1000:
        raise SystemExit("entry text is %d chars, over the 1000-char cap" % len(text))
    text.encode("utf-8")


def main():
    check_entry(ENTRY_TEXT)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = ENTRY_TEXT.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("read-back mismatch: entry.txt differs from the recipe text")
    print("wrote %d bytes to %s" % (len(data), path))


if __name__ == "__main__":
    main()
