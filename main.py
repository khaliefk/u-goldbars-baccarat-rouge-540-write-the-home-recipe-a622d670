#!/usr/bin/env python3
"""Write the BR540-inspired home recipe entry.

Gate: UTF-8 text, 1-1000 characters, not only whitespace.
Output: /output/entry.txt, falling back to ./entry.txt.
"""
import pathlib

ENTRY = """BR540-inspired home blend (original, public notes)
10ml concentrate (10% pre-dilutions in ethanol, Perfumer's Apprentice etc.): Ambroxan 10% 2.4ml, Ethyl Maltol 10% 2.0ml, Iso E Super 1.5ml, Hedione 1.2ml, Jasmine Absolute 10% 0.7ml, Cedarwood Virginia 0.6ml, Safraleine (saffron) 10% 0.6ml, Fir Balsam 10% 0.5ml, Amber Xtreme 10% 0.3ml, Oakmoss Replacer 10% 0.2ml = 10.0ml. Iso E/Amber Xtreme=amberwood, Ambroxan=ambergris, Ethyl Maltol=burnt sugar cane.
Warm Ethyl Maltol till clear. Add base (Ambroxan, Cedar, Fir, Oakmoss), heart (Iso E, Amber Xtreme), then Hedione/Jasmine/Safraleine. Rest 48h.
Dilute 1.5ml + 8.5ml perfumer alcohol (95%) = 10ml/15%; max 1.8+8.2ml/18%. Macerate dark/cool 3-4 weeks, shake daily week 1. Ready when bite fades, saffron melts into burnt-sugar wood; blotter-test weekly.
Patch-test. 1-2 sprays chest/neck, never rub. Lasts 6-10h; ambroxan nose-blindness is normal, do not overspray. Store dark, upright, no flame. Replacer avoids oakmoss IFRA limits."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    assert text.strip(), "entry must not be only whitespace"
    # Validate UTF-8 encodability explicitly.
    text.encode("utf-8")

    out = pathlib.Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        out = pathlib.Path("./entry.txt")
        out.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars)")


if __name__ == "__main__":
    main()
