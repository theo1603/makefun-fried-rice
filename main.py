"""Smoky Chilli-Crisp Brown-Butter Fried Rice.

Writes one complete fried rice recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). The recipe is fixed text:
no randomness, no clock, no network, so every run is identical.
"""
import os

RECIPE = """SMOKY CHILLI-CRISP BROWN-BUTTER FRIED RICE (serves 2)
Rice: 3 cups cold day-old jasmine rice.
Sauce: 1 tbsp light soy, 1 tsp dark soy, 1 tsp oyster sauce, 1/2 tsp sugar, 1 tsp sesame oil.
Protein: 150g prawns or chicken. Veg: 100g peas and carrot. Egg: 2, beaten. Aromatics: 3 garlic cloves, 2 spring onions, 1 tsp ginger, 1 tbsp chilli crisp.
1. Heat wok on max 2 min till smoking; add 1 tbsp oil.
2. Fry protein 2 min; set aside.
3. Brown 1 tbsp butter till nutty (30 sec); add garlic, ginger, chilli crisp; fry 20 sec.
4. Add rice; press flat, leave 1 min to char; toss, repeat 2 min.
5. Push rice aside, scramble egg 30 sec, fold in.
6. Sauce round the wok edge, not on rice; add veg, protein; toss 1 min on high heat. Off heat, add spring onions.
Variations: lap cheong + edamame for prawns + peas; or kimchi stirred in, fried egg on top.
Tips: cold day-old rice stays separate; smoking wok + untouched char = wok hei; sauce on the hot edge, never pooled, keeps it dry, never soggy.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
