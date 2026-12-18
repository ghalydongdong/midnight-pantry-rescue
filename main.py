#!/usr/bin/env python3
"""u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9 entry."""
from pathlib import Path
PARTS=['MIDNIGHT GARLIC-CHILI NOODLES (serves 1, 9 minutes)\nIngredients: 90 g dry instant noodles (discard seasoning), 2 tbsp neutral oil, 4 garlic cloves finely sliced, 1 tsp chili flakes, 1 tbsp soy sauce, 1 tsp sugar, 1 tsp vinegar, 60 ml hot noodle water, 1 egg, 1 spring onion if you have it.\nRatio to remember: 1 soy : 1/3 sugar : 1/3 vinegar, loosened with 4 tbsp starchy water.\n1. Boil noodles 2 minutes, just shy of done. Save the water, drain.\n2. Cold pan: oil + garl', 'ic. Heat gently 90 seconds until pale gold — brown garlic turns bitter at 1:13 AM and everywhere else.\n3. Off heat, add chili, soy, sugar, vinegar and hot water; it should hiss, not smoke.\n4. Toss noodles in the sauce 45 seconds until glossy. Fry or soft-boil the egg alongside.\n5. Bowl it, egg on top, spring onion over. Eat standing up; you have earned it.\nPro tip: bloom chili off the heat and add vinegar last — the sauce stays bright instead of tasting like a dare.']
def emit():
    out=Path("/output/entry.txt"); out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("".join(PARTS),encoding="utf-8")
if __name__=="__main__": emit()
