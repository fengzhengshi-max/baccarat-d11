#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe to /output/entry.txt: an original inspired-by
extrait built from BR540's public notes (saffron and jasmine on top;
amberwood and ambergris in the heart; fir balsam, cedar, sugar cane,
ambroxan and oakmoss in the base). The recipe's arithmetic is computed
here, not hand-typed, so the drops, the dilution and the strength always
agree: 40 drops of aromatics plus 8 mL of perfumer's alcohol make a
10 mL bottle at 20%, extrait strength.
"""

import os

# (note group, material as sold, drops) - 1 mL is about 20 drops.
# Blend order is heaviest first: base, then heart, then top.
INGREDIENTS = [
    ("base", "oakmoss absolute", 2),
    ("base", "ambroxan 10%", 4),
    ("base", "fir balsam absolute", 4),
    ("base", "cedarwood Atlas", 6),
    ("heart", "amberwood", 6),
    ("heart", "ambergris tincture 3%", 6),
    ("top", "jasmine absolute", 6),
    ("top", "saffron absolute", 2),
    ("base", "ethyl maltol 10% (sugar-cane sweetness)", 4),
]

ALCOHOL_ML = 8.0          # perfumer's alcohol
BOTTLE_ML = 10.0          # finished bottle
MACERATION_WEEKS = 4
DROPS_PER_ML = 20

GROUP_ORDER = {"base": 0, "heart": 1, "top": 2}


def build_recipe() -> str:
    total_drops = sum(drops for _, _, drops in INGREDIENTS)
    aromatics_ml = total_drops / DROPS_PER_ML
    strength = aromatics_ml / BOTTLE_ML * 100
    assert total_drops == 40, total_drops
    assert abs(aromatics_ml + ALCOHOL_ML - BOTTLE_ML) < 1e-9
    assert strength == 20.0, strength

    # Materials list, in the order the nose meets them: top, heart, base.
    need_order = {"top": 0, "heart": 1, "base": 2}
    need = sorted(INGREDIENTS, key=lambda item: need_order[item[0]])
    materials = ", ".join(name for _, name, _ in need)

    # Blend line, heaviest first so the base anchors the mix.
    blend_order = sorted(INGREDIENTS, key=lambda item: GROUP_ORDER[item[0]])
    blend = ", ".join(f"{name} {drops}" for _, name, drops in blend_order)

    lines = [
        "Baccarat Rouge 540 at Home - an inspired-by extrait: "
        f"{BOTTLE_ML:.0f} mL, {strength:.0f}%.",
        "",
        "You need: " + materials + ", perfumer's alcohol, and a "
        f"{BOTTLE_ML:.0f} mL amber glass spray bottle. Buy small sizes from "
        "Perfumer's Apprentice or Eden Botanicals.",
        "",
        "Blend heaviest first: " + blend + ". That is "
        f"{total_drops} drops. Add {ALCOHOL_ML:.0f} mL "
        "perfumer's alcohol, cap, shake well.",
        "",
        f"Macerate {MACERATION_WEEKS} weeks in a cool, dark cupboard, shaking "
        "daily in week 1. Test at 2 weeks. Ready when the "
        "sharp alcohol note has faded and the scent smells round, sweet "
        "and woody.",
        "",
        "Wear: 1-2 sprays on wrist or neck, never rub. Patch-test "
        "first; oakmoss is restricted, keep it at 2 drops. Store "
        "upright, cool, dark; use within 12 months.",
    ]
    text = "\n".join(lines) + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip(), "recipe must not be only whitespace"
    return text


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    text = build_recipe()
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
