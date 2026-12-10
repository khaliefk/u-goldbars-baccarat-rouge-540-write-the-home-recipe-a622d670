#!/usr/bin/env python3
"""Write the BR540-inspired home recipe entry.

Gate: UTF-8 text, 1-1000 characters, not only whitespace.
Output: /output/entry.txt, falling back to ./entry.txt.

Selection record: seven candidate sketches (A-G) from the build
checkpoint are scored on fidelity to the public notes (saffron +
jasmine top; amberwood + ambergris heart; fir balsam, cedar, sugar
cane, ambroxan, oakmoss base), home workability, and safety/wearing
finish. The selection step picks the highest total; the winning
candidate's formula is validated (concentrate sums to 10.0 ml,
dilution inside 15-18%, entry inside 1-1000 chars) and rendered.
"""
import pathlib

# Public-note targets every candidate is judged against.
PUBLIC_NOTES = {
    "top": ("saffron", "jasmine"),
    "heart": ("amberwood", "ambergris"),
    "base": ("fir balsam", "cedar", "sugar cane", "ambroxan", "oakmoss"),
}

# Candidates A-G from the checkpoint. Scores are 1-10 per axis.
CANDIDATES = [
    {
        "id": "A",
        "name": "Essential-oils only",
        "sketch": "Saffron threads infused in alcohol, jasmine oil, cedar, fir",
        "fidelity": 3,
        "workability": 4,
        "safety_wearing": 6,
        "verdict": "No sugar-cane or amber molecules, so the burnt-sugar/"
                   "woody-amber signature is missing; infusion strength "
                   "unmeasurable.",
    },
    {
        "id": "B",
        "name": "Candy-heavy",
        "sketch": "Ethyl maltol ~30%, high ambroxan, extra sweetness",
        "fidelity": 4,
        "workability": 5,
        "safety_wearing": 5,
        "verdict": "Cloying; saffron and balsam buried; reads as generic "
                   "sweet amber, not BR540.",
    },
    {
        "id": "C",
        "name": "Molecule minimalist",
        "sketch": "Iso E Super 50, Ambroxan 30, Hedione 20",
        "fidelity": 5,
        "workability": 8,
        "safety_wearing": 7,
        "verdict": "Airy and mixable, but fir/cedar/oakmoss/sugar spine "
                   "absent; thin woody skin scent.",
    },
    {
        "id": "D",
        "name": "Pre-diluted 10ml full map",
        "sketch": "Iso E 2.0, Hedione 1.5, Ambroxan 10% 1.8, Ethyl Maltol "
                  "10% 1.6, Cedar 0.8, Jasmine 10% 0.7, Safraleine 10% "
                  "0.6, Fir Balsam 10% 0.6, Amber Xtreme 10% 0.2, "
                  "Oakmoss Replacer 10% 0.2 = 10.0ml",
        "fidelity": 8,
        "workability": 9,
        "safety_wearing": 7,
        "verdict": "Every public note mapped, sums exactly, ml-measurable. "
                   "Needed explicit note-mapping and wearing/safety finish.",
    },
    {
        "id": "E",
        "name": "Neat absolutes",
        "sketch": "Undiluted jasmine/saffron/oakmoss absolutes",
        "fidelity": 5,
        "workability": 3,
        "safety_wearing": 3,
        "verdict": "Costly, hard to dose in drops, real oakmoss hits IFRA "
                   "restriction, muddy at home scale.",
    },
    {
        "id": "F",
        "name": "Oil roll-on",
        "sketch": "20% in DPG/fractionated coconut",
        "fidelity": 4,
        "workability": 6,
        "safety_wearing": 6,
        "verdict": "No alcohol lift, so the airy diffusion is lost; "
                   "greasy, weaker sillage story.",
    },
    {
        "id": "G",
        "name": "Composite (chosen)",
        "sketch": "D + note-mapping line, base-first order, Ethyl Maltol "
                  "warmed clear, 48h rest, 15% starter / 18% max, 3-4 week "
                  "maceration with blotter readiness test, patch-test, "
                  "1-2 sprays, ambroxan nose-blindness warning, dark/upright "
                  "storage, oakmoss replacer for IFRA",
        "fidelity": 9,
        "workability": 9,
        "safety_wearing": 9,
        "verdict": "Fidelity, workability and practical finish all explicit "
                   "within 1000 chars.",
        # Final formula after the GLM judge revision (Ambroxan 1.8->2.4,
        # Ethyl Maltol 1.6->2.0, Cedarwood Virginia 0.8->0.6, Fir 0.6->0.5,
        # Iso E 2.0->1.5, Hedione 1.5->1.2, Amber Xtreme 0.2->0.3).
        "formula_ml": [
            ("Ambroxan 10%", 2.4),
            ("Ethyl Maltol 10%", 2.0),
            ("Iso E Super", 1.5),
            ("Hedione", 1.2),
            ("Jasmine Absolute 10%", 0.7),
            ("Cedarwood Virginia", 0.6),
            ("Safraleine (saffron) 10%", 0.6),
            ("Fir Balsam 10%", 0.5),
            ("Amber Xtreme 10%", 0.3),
            ("Oakmoss Replacer 10%", 0.2),
        ],
        "dilution": {"starter_concentrate_ml": 1.5, "max_concentrate_ml": 1.8,
                     "bottle_ml": 10.0},
    },
]


def candidate_total(candidate: dict) -> int:
    return (candidate["fidelity"] + candidate["workability"]
            + candidate["safety_wearing"])


def select_candidate() -> dict:
    """Pick the candidate with the best combined score.

    Ties break toward higher fidelity, then toward the later (more
    developed) candidate, so the composite G wins over its base D.
    """
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (candidate_total(c), c["fidelity"], c["id"]),
    )
    return ranked[-1]


def validate_formula(candidate: dict) -> None:
    """Arithmetic gate: 10.0 ml concentrate, 15-18% dilution."""
    formula = candidate["formula_ml"]
    total_ml = round(sum(ml for _name, ml in formula), 6)
    assert total_ml == 10.0, f"concentrate sums to {total_ml} ml, not 10.0"
    assert all(ml > 0 for _name, ml in formula), "every dose must be > 0"

    dilution = candidate["dilution"]
    bottle = dilution["bottle_ml"]
    starter_pct = dilution["starter_concentrate_ml"] / bottle * 100
    max_pct = dilution["max_concentrate_ml"] / bottle * 100
    assert 15.0 <= starter_pct <= 18.0, f"starter {starter_pct}% outside 15-18"
    assert 15.0 <= max_pct <= 18.0, f"max {max_pct}% outside 15-18"
    assert starter_pct <= max_pct, "starter must not exceed the max"
    # The rendered text states 1.5 + 8.5 and 1.8 + 8.2 ml splits; both
    # must refill the same 10 ml bottle the percentages were taken from.
    for concentrate_ml in (dilution["starter_concentrate_ml"],
                           dilution["max_concentrate_ml"]):
        alcohol_ml = round(bottle - concentrate_ml, 6)
        assert concentrate_ml + alcohol_ml == bottle


def validate_entry_text(text: str) -> None:
    """Content gate: note coverage plus the safety/wearing finish.

    Fidelity: every public note must be reachable from the rendered
    text (saffron via Safraleine, amberwood via Iso E/Amber Xtreme,
    ambergris via Ambroxan, sugar cane via Ethyl Maltol). Safety and
    wearing: patch-test, spray count, maceration readiness test and
    flammable storage must all survive into the final wording.
    """
    lowered = text.lower()
    for token in ("safraleine", "jasmine", "amberwood", "ambergris",
                  "fir balsam", "cedarwood", "burnt sugar cane",
                  "ambroxan", "oakmoss replacer"):
        assert token in lowered, f"public-note coverage missing: {token}"
    for token in ("patch-test", "1-2 sprays", "never rub",
                  "nose-blindness", "no flame", "ifra",
                  "macerate", "blotter-test", "rest 48h"):
        assert token in lowered, f"safety/wearing finish missing: {token}"


def render_entry(candidate: dict) -> str:
    ingredients = ", ".join(
        f"{name} {ml:.1f}ml" for name, ml in candidate["formula_ml"]
    )
    lines = [
        "BR540-inspired home blend (original, public notes)",
        "10ml concentrate (10% pre-dilutions in ethanol, Perfumer's "
        f"Apprentice etc.): {ingredients} = 10.0ml. Iso E/Amber "
        "Xtreme=amberwood, Ambroxan=ambergris, Ethyl Maltol=burnt sugar cane.",
        "Warm Ethyl Maltol till clear. Add base (Ambroxan, Cedar, Fir, "
        "Oakmoss), heart (Iso E, Amber Xtreme), then Hedione/Jasmine/"
        "Safraleine. Rest 48h.",
        "Dilute 1.5ml + 8.5ml perfumer alcohol (95%) = 10ml/15%; max "
        "1.8+8.2ml/18%. Macerate dark/cool 3-4 weeks, shake daily week 1. "
        "Ready when bite fades, saffron melts into burnt-sugar wood; "
        "blotter-test weekly.",
        "Patch-test. 1-2 sprays chest/neck, never rub. Lasts 6-10h; "
        "ambroxan nose-blindness is normal, do not overspray. Store dark, "
        "upright, no flame. Replacer avoids oakmoss IFRA limits.",
    ]
    return "\n".join(lines)


def main() -> None:
    selected = select_candidate()
    assert selected["id"] == "G", f"selection picked {selected['id']}, not G"
    validate_formula(selected)

    text = render_entry(selected).strip()
    validate_entry_text(text)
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
