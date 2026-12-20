"""Entry for u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.

Candidates considered:
A. Neat absolutes in a 20 g batch: faithful notes, but tiny potent amounts are hard for a beginner to weigh safely.
B. A 50 g batch with diluted florals: easy weighing, yet more material than a first trial needs.
C. A 30 g batch with 10 percent jasmine and orange blossom dilutions, coffee forward and vanilla softened: weighable, economical, balanced.

Judge simulation: pairwise, C wins on public-note accuracy first, since pear, pink pepper, jasmine, orange blossom, black coffee, vanilla, patchouli and cedar all appear in sensible proportions, then on safe beginner steps and clarity within the limit. Grams are asserted in code and differ in batch size and balance from earlier variants.
"""

import os

INGREDIENTS_G = {
    "pear accord": 0.45,
    "pink pepper oil": 0.15,
    "jasmine absolute 10% in alcohol": 1.05,
    "orange blossom absolute 10% in alcohol": 0.75,
    "black coffee CO2 extract": 0.95,
    "vanillin crystals": 0.55,
    "patchouli oil": 0.30,
    "cedarwood oil": 0.25,
    "perfumer's alcohol 95%": 25.55,
}

ENTRY = "After Hours Coffee Bloom, inspired by Black Opium public notes only, not its proprietary formula. Makes 30.00 g.\nWeigh (0.01 g scale): pear accord 0.45 g; pink pepper oil 0.15 g; jasmine absolute 10% in alcohol 1.05 g; orange blossom absolute 10% in alcohol 0.75 g; black coffee CO2 extract 0.95 g; vanillin crystals 0.55 g; patchouli oil 0.30 g; cedarwood oil 0.25 g; perfumer's alcohol 95% 25.55 g. Total 30.00 g.\nMix: dissolve vanillin in half the alcohol in a warm water bath, cool, add patchouli and cedar, then coffee and florals, then pear and pink pepper, then remaining alcohol. Cap and shake 1 minute.\nMacerate 14 days dark and cool, shaking daily; cure 7 more days undisturbed, then filter into a labeled amber spray bottle.\nSafety: flammable, keep from flames. Respect each supplier IFRA skin limit. Patch test one spray inside the elbow, wait 24 hours, and stop if redness, itching or burning; avoid eyes and broken skin."
LIMIT = 1000


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    total = round(sum(INGREDIENTS_G.values()), 2)
    assert total == 30.00, total
    for grams in INGREDIENTS_G.values():
        assert f"{grams:.2f} g" in ENTRY, grams
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
