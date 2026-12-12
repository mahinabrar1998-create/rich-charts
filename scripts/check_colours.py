#!/usr/bin/env python3
"""Check that chart colours can be told apart, also by colour-blind readers.

  python check_colours.py "#0072B2" "#E69F00" "#009E73" --card "#FFFFFF"
  python check_colours.py --self-test

Each colour is checked against the card (contrast 3 to 1, the WCAG rule for
graphic marks; a miss is a warning, because a label or outline can cover it). Each pair is checked four times: as seen with full colour
vision and with the three common kinds of colour blindness (red-weak,
green-weak, blue-weak; Machado, Oliveira and Fernandes 2009). A pair passes
when its colour distance (CIE76 delta E, which counts a light-dark gap as
well as a hue gap) is at least --min-gap. Exit code 1 when a pair fails.
"""
import argparse, itertools, sys

SIMS = {
    "full vision": ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
    "red-weak": ((0.152286, 1.052583, -0.204868), (0.114503, 0.786281, 0.099216), (-0.003882, -0.048116, 1.051998)),
    "green-weak": ((0.367322, 0.860646, -0.227968), (0.280085, 0.672501, 0.047413), (-0.011820, 0.042940, 0.968881)),
    "blue-weak": ((1.255528, -0.076749, -0.178779), (-0.078411, 0.930809, 0.147602), (0.004733, 0.691367, 0.303900)),
}
SAFE_SET = ["#0072B2", "#E69F00", "#009E73", "#CC79A7", "#56B4E9", "#D55E00", "#5F5F5F"]


def linear(hex_colour):
    h = hex_colour.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"not a hex colour: {hex_colour}")
    out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return out


def luminance(rgb):
    return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]


def contrast(a, b):
    hi, lo = sorted((luminance(linear(a)), luminance(linear(b))), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def lab(rgb):
    r, g, b = (min(1.0, max(0.0, c)) for c in rgb)
    xyz = (
        (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047,
        0.2126 * r + 0.7152 * g + 0.0722 * b,
        (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883,
    )
    f = [t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116 for t in xyz]
    return (116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2]))


def seen(hex_colour, matrix):
    rgb = linear(hex_colour)
    return lab([sum(m * c for m, c in zip(row, rgb)) for row in matrix])


def gap(a, b, matrix):
    return sum((x - y) ** 2 for x, y in zip(seen(a, matrix), seen(b, matrix))) ** 0.5


def check(colours, card="#FFFFFF", min_gap=12.0, min_contrast=3.0):
    """Return a list of plain-word problems; empty means the set is safe."""
    problems = []
    for c in colours:
        ratio = contrast(c, card)
        if ratio < min_contrast:
            problems.append(f"WARN  {c} is faint on the card {card}: contrast {ratio:.1f} to 1, needs {min_contrast:g}; add a label or a darker outline")
    for a, b in itertools.combinations(colours, 2):
        for name, matrix in SIMS.items():
            d = gap(a, b, matrix)
            if d < min_gap:
                problems.append(f"FAIL  {a} and {b} look alike with {name}: gap {d:.0f}, needs {min_gap:g}")
    return problems


def self_test():
    assert not [p for p in check(SAFE_SET) if p.startswith("FAIL")], "the safe set must pass the pair check"
    assert not check(["#08306B", "#4292C6"]), "two tints with a big light-dark gap must pass"
    assert any("green-weak" in p or "red-weak" in p for p in check(["#D62728", "#2CA02C"])), "plain red and green must fail"
    assert any("faint" in p for p in check(["#FFF3B0"])), "pale yellow on white must fail"
    print("self-test passed")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("colours", nargs="*")
    ap.add_argument("--card", default="#FFFFFF", help="background the marks sit on")
    ap.add_argument("--min-gap", type=float, default=12.0)
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if len(a.colours) < 1:
        ap.error("give at least one hex colour")
    try:
        problems = check(a.colours, a.card, a.min_gap)
    except ValueError as e:
        ap.error(str(e))
    for p in problems:
        print(p)
    failed = any(p.startswith("FAIL") for p in problems)
    if not failed:
        print(f"PASS  {len(a.colours)} colours can be told apart, also by colour-blind readers")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
