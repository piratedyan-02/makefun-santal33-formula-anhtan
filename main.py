import os

TEXT = "Santal 33-inspired kitchen perfume, original blend (not Le Labo's formula), 100 g batch, about 20% fragrance in perfumer's alcohol. Top: cardamom oil 1.2 g, violet leaf absolute 10% dilution 0.3 g. Heart: orris/iris butter 1.8 g, papyrus oil 1.2 g. Base: sandalwood oil 6.0 g, cedarwood oil 3.5 g, ambroxan 10% dilution 4.0 g, cosmetic-grade leather accord 2.0 g. Perfumer's alcohol 80.0 g. Total 100.0 g. Weigh on a 0.01 g scale into amber glass: dissolve ambroxan and iris in the alcohol, stir in base, then heart, then top last. Cap, label, macerate 21 days cool and dark, shaking gently in week 1; chill 24 hours, coffee-filter into a spray bottle, rest 7 days. Safety: cosmetic-grade materials only, follow supplier limits, keep from flames, eyes and broken skin; patch-test inside the elbow 24 hours and stop if itching, burning or redness appears."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
