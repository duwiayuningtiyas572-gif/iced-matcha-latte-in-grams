import os

ENTRY = """Iced Matcha Latte — 1 glass, 256 g before ice
4 g ceremonial matcha
60 g water, 75°C
180 g cold whole milk
12 g honey
120 g ice
1. Sift matcha into a bowl; no lumps should remain.
2. Add 20 g water, whisk to a thick smooth paste.
3. Add the other 40 g; whisk in a fast W 20 seconds, until glossy, bright green, with fine foam.
4. Stir honey into milk in a tall glass, add ice, float matcha over a spoon's back so it layers. Stir once.
Tip: hold water at 75°C — hotter makes matcha bitter and dull.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
