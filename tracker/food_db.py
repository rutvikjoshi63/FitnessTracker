"""
Protein Tracker Food Database
~80 pre-built items organized by category.
Each entry: {name, protein (g), calories (kcal), category}
"""

FOODS = [
    # ── Chipotle High Protein Menu ──────────────────────────────────
    {"id": "chip-hp-bowl", "name": "Double HP Bowl", "protein": 81, "calories": 760, "category": "Chipotle High Protein"},
    {"id": "chip-hp-cup-chicken", "name": "HP Cup Chicken", "protein": 32, "calories": 180, "category": "Chipotle High Protein"},
    {"id": "chip-hp-hf-bowl", "name": "HP High-Fiber Bowl", "protein": 46, "calories": 540, "category": "Chipotle High Protein"},
    {"id": "chip-hp-lc-bowl", "name": "HP Low-Cal Bowl", "protein": 36, "calories": 470, "category": "Chipotle High Protein"},
    {"id": "chip-hp-burrito", "name": "Double HP Burrito", "protein": 79, "calories": 840, "category": "Chipotle High Protein"},
    {"id": "chip-hp-taco", "name": "HP Taco", "protein": 15, "calories": 190, "category": "Chipotle High Protein"},
    {"id": "chip-hp-cup-steak", "name": "HP Cup Steak", "protein": 21, "calories": 150, "category": "Chipotle High Protein"},
    {"id": "chip-hp-cup-honey", "name": "HP Cup Honey Chicken", "protein": 26, "calories": 260, "category": "Chipotle High Protein"},

    # ── Chipotle Custom Bowls ───────────────────────────────────────
    {"id": "chip-regular-bowl", "name": "Chipotle Regular Bowl", "protein": 44, "calories": 570, "category": "Chipotle Custom"},
    {"id": "chip-double-chicken", "name": "Chipotle Double Chicken Bowl", "protein": 76, "calories": 750, "category": "Chipotle Custom"},

    # ── 7-Eleven Protein Drinks ─────────────────────────────────────
    {"id": "7e-koia-chocolate", "name": "Koia Chocolate Protein Shake", "protein": 18, "calories": 170, "category": "7-Eleven Drinks"},
    {"id": "7e-koia-vanilla", "name": "Koia Vanilla Protein Shake", "protein": 18, "calories": 160, "category": "7-Eleven Drinks"},
    {"id": "7e-koia-cinnamon", "name": "Koia Cinnamon Horchata Shake", "protein": 18, "calories": 170, "category": "7-Eleven Drinks"},
    {"id": "7e-core-power-choc", "name": "Core Power Chocolate (14oz)", "protein": 26, "calories": 170, "category": "7-Eleven Drinks"},
    {"id": "7e-core-power-elite", "name": "Core Power Elite Chocolate", "protein": 42, "calories": 230, "category": "7-Eleven Drinks"},
    {"id": "7e-core-power-vanilla", "name": "Core Power Vanilla (14oz)", "protein": 26, "calories": 170, "category": "7-Eleven Drinks"},
    {"id": "7e-muscle-milk-choc", "name": "Muscle Milk Chocolate (14oz)", "protein": 25, "calories": 160, "category": "7-Eleven Drinks"},
    {"id": "7e-muscle-milk-van", "name": "Muscle Milk Vanilla (14oz)", "protein": 25, "calories": 160, "category": "7-Eleven Drinks"},
    {"id": "7e-naked-protein", "name": "Naked Protein Juice", "protein": 30, "calories": 290, "category": "7-Eleven Drinks"},
    {"id": "7e-starbucks-protein", "name": "Starbucks Protein Coffee", "protein": 20, "calories": 190, "category": "7-Eleven Drinks"},
    {"id": "7e-nesquik-protein", "name": "Nesquik Protein Milk", "protein": 23, "calories": 180, "category": "7-Eleven Drinks"},

    # ── 7-Eleven Protein Snacks ─────────────────────────────────────
    {"id": "7e-quest-bar-choc", "name": "Quest Bar Chocolate Chip", "protein": 21, "calories": 190, "category": "7-Eleven Snacks"},
    {"id": "7e-quest-bar-cookie", "name": "Quest Bar Cookie Dough", "protein": 21, "calories": 190, "category": "7-Eleven Snacks"},
    {"id": "7e-quest-bar-pb", "name": "Quest Bar Peanut Butter", "protein": 21, "calories": 190, "category": "7-Eleven Snacks"},
    {"id": "7e-quest-cookie", "name": "Quest Protein Cookie", "protein": 15, "calories": 250, "category": "7-Eleven Snacks"},
    {"id": "7e-quest-crackers", "name": "Quest Cheese Crackers", "protein": 10, "calories": 130, "category": "7-Eleven Snacks"},
    {"id": "7e-barebells-choc", "name": "Barebells Chocolate Dough", "protein": 20, "calories": 210, "category": "7-Eleven Snacks"},
    {"id": "7e-barebells-salty", "name": "Barebells Salty Peanut", "protein": 20, "calories": 200, "category": "7-Eleven Snacks"},
    {"id": "7e-clif-builders", "name": "CLIF Builders Chocolate PB", "protein": 20, "calories": 290, "category": "7-Eleven Snacks"},
    {"id": "7e-fit-crunch", "name": "FIT Crunch PB Bar", "protein": 16, "calories": 190, "category": "7-Eleven Snacks"},
    {"id": "7e-one-bar", "name": "One Bar Birthday Cake", "protein": 20, "calories": 220, "category": "7-Eleven Snacks"},
    {"id": "7e-lenny-larry", "name": "Lenny & Larry's Complete Cookie", "protein": 16, "calories": 400, "category": "7-Eleven Snacks"},
    {"id": "7e-legendary-donut", "name": "Legendary Protein Donut", "protein": 20, "calories": 260, "category": "7-Eleven Snacks"},

    # ── 7-Eleven Fresh / Refrigerated ───────────────────────────────
    {"id": "7e-chobani-plain", "name": "Chobani Greek Yogurt (Plain)", "protein": 15, "calories": 90, "category": "7-Eleven Fresh"},
    {"id": "7e-chobani-straw", "name": "Chobani Greek Yogurt (Strawberry)", "protein": 12, "calories": 120, "category": "7-Eleven Fresh"},
    {"id": "7e-chobani-flip", "name": "Chobani Flip Cookie Dough", "protein": 12, "calories": 190, "category": "7-Eleven Fresh"},
    {"id": "7e-yoplait-protein", "name": "Yoplait Protein Yogurt", "protein": 15, "calories": 130, "category": "7-Eleven Fresh"},
    {"id": "7e-clio-bar", "name": "Clio Greek Yogurt Bar", "protein": 8, "calories": 150, "category": "7-Eleven Fresh"},
    {"id": "7e-hard-boiled-eggs", "name": "Hard Boiled Eggs (2 pack)", "protein": 12, "calories": 140, "category": "7-Eleven Fresh"},
    {"id": "7e-banana", "name": "Banana", "protein": 1, "calories": 105, "category": "7-Eleven Fresh"},
    {"id": "7e-protein-pocket", "name": "Protein Pocket (Chicken)", "protein": 20, "calories": 280, "category": "7-Eleven Fresh"},

    # ── Your Staples (per-unit, supports multiplier) ────────────────
    {"id": "staple-egg", "name": "Egg (1 large)", "protein": 6, "calories": 70, "category": "Staples"},
    {"id": "staple-whey", "name": "Whey Protein (1 scoop)", "protein": 24, "calories": 120, "category": "Staples"},
    {"id": "staple-chicken-breast", "name": "Chicken Breast (4oz)", "protein": 26, "calories": 130, "category": "Staples"},
    {"id": "staple-chicken-breast-8oz", "name": "Chicken Breast (8oz)", "protein": 52, "calories": 260, "category": "Staples"},
    {"id": "staple-white-rice", "name": "White Rice (1 cup cooked)", "protein": 4, "calories": 205, "category": "Staples"},
    {"id": "staple-broccoli", "name": "Broccoli (1 cup)", "protein": 3, "calories": 55, "category": "Staples"},
    {"id": "staple-peanut-butter", "name": "Peanut Butter (2 tbsp)", "protein": 7, "calories": 190, "category": "Staples"},
    {"id": "staple-banana", "name": "Banana", "protein": 1, "calories": 105, "category": "Staples"},
    {"id": "staple-greek-yogurt", "name": "Greek Yogurt (1 cup)", "protein": 17, "calories": 100, "category": "Staples"},
    {"id": "staple-cottage-cheese", "name": "Cottage Cheese (1 cup)", "protein": 28, "calories": 220, "category": "Staples"},
    {"id": "staple-oats", "name": "Oats (1/2 cup dry)", "protein": 5, "calories": 150, "category": "Staples"},
    {"id": "staple-milk", "name": "Whole Milk (1 cup)", "protein": 8, "calories": 150, "category": "Staples"},
    {"id": "staple-almonds", "name": "Almonds (1 oz / 23 almonds)", "protein": 6, "calories": 160, "category": "Staples"},
    {"id": "staple-tuna-can", "name": "Tuna (1 can, drained)", "protein": 25, "calories": 100, "category": "Staples"},
    {"id": "staple-salmon", "name": "Salmon (4oz)", "protein": 23, "calories": 230, "category": "Staples"},
    {"id": "staple-ground-turkey", "name": "Ground Turkey (4oz)", "protein": 22, "calories": 170, "category": "Staples"},
    {"id": "staple-ground-beef-lean", "name": "Ground Beef 93% Lean (4oz)", "protein": 22, "calories": 170, "category": "Staples"},
    {"id": "staple-rice-cake", "name": "Rice Cake (1)", "protein": 1, "calories": 35, "category": "Staples"},

    # ── Your Meal Combos ────────────────────────────────────────────
    {"id": "meal-breakfast", "name": "Breakfast Combo (eggs + toast + fruit)", "protein": 30, "calories": 350, "category": "Your Meals"},
    {"id": "meal-post-gym", "name": "Post-Gym Shake (2 scoop whey + banana + PB + milk)", "protein": 53, "calories": 440, "category": "Your Meals"},
    {"id": "meal-dinner-plate", "name": "Dinner Plate (chicken + rice + broccoli)", "protein": 52, "calories": 660, "category": "Your Meals"},
    {"id": "meal-weekend-dinner", "name": "Weekend Dinner (8oz chicken + rice + veggies)", "protein": 68, "calories": 730, "category": "Your Meals"},

    # ── Swap Meals ──────────────────────────────────────────────────
    {"id": "swap-subway-dbl", "name": "Subway Double Chicken Sub", "protein": 50, "calories": 550, "category": "Swaps"},
    {"id": "swap-core-power", "name": "Core Power Shake (Elite)", "protein": 42, "calories": 230, "category": "Swaps"},
    {"id": "swap-turkey-dinner", "name": "Ground Turkey Dinner (turkey + rice + veggies)", "protein": 50, "calories": 650, "category": "Swaps"},
    {"id": "swap-baked-chicken", "name": "Baked Chicken Bites Dinner", "protein": 50, "calories": 700, "category": "Swaps"},

    # ── Quick Protein Boosts ────────────────────────────────────────
    {"id": "boost-jerky", "name": "Beef Jerky (1oz)", "protein": 9, "calories": 80, "category": "Quick Boosts"},
    {"id": "boost-string-cheese", "name": "String Cheese (1 stick)", "protein": 7, "calories": 80, "category": "Quick Boosts"},
    {"id": "boost-protein-milk", "name": "Fairlife Protein Milk (cup)", "protein": 13, "calories": 80, "category": "Quick Boosts"},
    {"id": "boost-edamame", "name": "Edamame (1 cup shelled)", "protein": 18, "calories": 190, "category": "Quick Boosts"},
    {"id": "boost-deli-turkey", "name": "Deli Turkey (3oz)", "protein": 18, "calories": 90, "category": "Quick Boosts"},
]

# Build lookup dict by id
FOODS_BY_ID = {f["id"]: f for f in FOODS}

# All categories for filtering
CATEGORIES = sorted(set(f["category"] for f in FOODS))


# ── Popular US Foods (for auto-suggest when custom adding) ──────
# Approximate values per typical serving
POPULAR_FOODS = {
    # Fast Food
    "big mac": {"protein": 25, "calories": 550},
    "whopper": {"protein": 28, "calories": 660},
    "chick-fil-a sandwich": {"protein": 28, "calories": 440},
    "chick-fil-a nuggets": {"protein": 27, "calories": 260},
    "mcnuggets": {"protein": 23, "calories": 410},
    "chicken mcnuggets": {"protein": 23, "calories": 410},
    "quarter pounder": {"protein": 30, "calories": 520},
    "filet-o-fish": {"protein": 17, "calories": 390},
    "mcdouble": {"protein": 22, "calories": 400},
    "mcchicken": {"protein": 14, "calories": 400},
    "baconator": {"protein": 57, "calories": 940},
    "dave's single": {"protein": 30, "calories": 590},
    "crunchwrap supreme": {"protein": 16, "calories": 530},
    "burrito supreme": {"protein": 16, "calories": 400},
    "doritos locos taco": {"protein": 8, "calories": 170},
    "crunchy taco": {"protein": 8, "calories": 170},
    "popeyes sandwich": {"protein": 28, "calories": 700},
    "five guys burger": {"protein": 39, "calories": 840},
    "in-n-out double double": {"protein": 37, "calories": 670},
    "shake shack burger": {"protein": 28, "calories": 530},

    # Pizza (per slice)
    "pizza": {"protein": 12, "calories": 285},
    "pizza slice": {"protein": 12, "calories": 285},
    "pepperoni pizza": {"protein": 13, "calories": 310},
    "cheese pizza": {"protein": 12, "calories": 270},
    "dominos slice": {"protein": 12, "calories": 290},

    # Mexican
    "burrito": {"protein": 23, "calories": 550},
    "quesadilla": {"protein": 20, "calories": 470},
    "tacos": {"protein": 9, "calories": 210},
    "nachos": {"protein": 12, "calories": 560},
    "enchilada": {"protein": 10, "calories": 320},

    # Chinese / Asian
    "fried rice": {"protein": 9, "calories": 340},
    "orange chicken": {"protein": 15, "calories": 420},
    "kung pao chicken": {"protein": 20, "calories": 380},
    "general tso chicken": {"protein": 15, "calories": 450},
    "lo mein": {"protein": 12, "calories": 400},
    "pad thai": {"protein": 14, "calories": 450},
    "sushi roll": {"protein": 9, "calories": 255},
    "california roll": {"protein": 9, "calories": 255},
    "pho": {"protein": 25, "calories": 450},
    "ramen": {"protein": 18, "calories": 500},

    # Italian
    "spaghetti": {"protein": 18, "calories": 500},
    "pasta": {"protein": 18, "calories": 500},
    "lasagna": {"protein": 22, "calories": 450},
    "alfredo": {"protein": 20, "calories": 600},
    "chicken parmesan": {"protein": 35, "calories": 600},
    "chicken parm": {"protein": 35, "calories": 600},
    "meatball sub": {"protein": 24, "calories": 580},

    # American / Diner
    "hamburger": {"protein": 25, "calories": 500},
    "cheeseburger": {"protein": 27, "calories": 550},
    "hot dog": {"protein": 10, "calories": 290},
    "grilled cheese": {"protein": 12, "calories": 400},
    "blt sandwich": {"protein": 18, "calories": 450},
    "club sandwich": {"protein": 30, "calories": 550},
    "turkey sandwich": {"protein": 24, "calories": 350},
    "pulled pork": {"protein": 26, "calories": 400},
    "bbq ribs": {"protein": 30, "calories": 550},
    "steak": {"protein": 42, "calories": 450},
    "ribeye": {"protein": 40, "calories": 500},
    "sirloin": {"protein": 43, "calories": 380},
    "chicken wings": {"protein": 20, "calories": 430},
    "buffalo wings": {"protein": 20, "calories": 430},
    "mac and cheese": {"protein": 14, "calories": 450},
    "french fries": {"protein": 4, "calories": 365},
    "fries": {"protein": 4, "calories": 365},
    "onion rings": {"protein": 5, "calories": 410},
    "mozzarella sticks": {"protein": 14, "calories": 400},
    "caesar salad": {"protein": 18, "calories": 350},
    "cobb salad": {"protein": 28, "calories": 450},
    "chicken salad": {"protein": 24, "calories": 400},

    # Breakfast
    "pancakes": {"protein": 8, "calories": 430},
    "waffle": {"protein": 7, "calories": 310},
    "french toast": {"protein": 10, "calories": 350},
    "bacon": {"protein": 12, "calories": 160},
    "sausage": {"protein": 14, "calories": 300},
    "breakfast burrito": {"protein": 20, "calories": 450},
    "egg sandwich": {"protein": 16, "calories": 350},
    "bagel with cream cheese": {"protein": 11, "calories": 400},
    "bagel": {"protein": 10, "calories": 270},
    "avocado toast": {"protein": 7, "calories": 300},
    "oatmeal": {"protein": 6, "calories": 300},
    "cereal": {"protein": 4, "calories": 200},
    "granola": {"protein": 6, "calories": 300},
    "yogurt parfait": {"protein": 12, "calories": 300},
    "smoothie": {"protein": 8, "calories": 300},
    "protein smoothie": {"protein": 30, "calories": 350},
    "acai bowl": {"protein": 6, "calories": 450},

    # Snacks
    "chips": {"protein": 2, "calories": 160},
    "pretzels": {"protein": 3, "calories": 110},
    "popcorn": {"protein": 3, "calories": 140},
    "trail mix": {"protein": 6, "calories": 280},
    "peanuts": {"protein": 7, "calories": 170},
    "hummus and pita": {"protein": 6, "calories": 250},
    "protein bar": {"protein": 20, "calories": 210},
    "granola bar": {"protein": 3, "calories": 190},
    "crackers": {"protein": 3, "calories": 130},
    "cheese and crackers": {"protein": 8, "calories": 250},

    # Drinks
    "whole milk": {"protein": 8, "calories": 150},
    "chocolate milk": {"protein": 8, "calories": 210},
    "protein shake": {"protein": 30, "calories": 200},
    "latte": {"protein": 8, "calories": 190},
    "cappuccino": {"protein": 6, "calories": 120},
    "mocha": {"protein": 8, "calories": 360},
    "frappuccino": {"protein": 4, "calories": 410},
    "orange juice": {"protein": 2, "calories": 110},
    "soda": {"protein": 0, "calories": 140},
    "coke": {"protein": 0, "calories": 140},
    "beer": {"protein": 2, "calories": 150},
    "wine": {"protein": 0, "calories": 125},
    "margarita": {"protein": 0, "calories": 270},

    # Desserts
    "ice cream": {"protein": 4, "calories": 270},
    "cookie": {"protein": 2, "calories": 200},
    "brownie": {"protein": 3, "calories": 350},
    "donut": {"protein": 4, "calories": 300},
    "cake": {"protein": 4, "calories": 350},
    "cheesecake": {"protein": 6, "calories": 400},
    "pie": {"protein": 3, "calories": 350},
    "milkshake": {"protein": 10, "calories": 530},
    "frozen yogurt": {"protein": 4, "calories": 200},

    # Healthy / Sides
    "brown rice": {"protein": 5, "calories": 215},
    "white rice": {"protein": 4, "calories": 205},
    "quinoa": {"protein": 8, "calories": 220},
    "sweet potato": {"protein": 4, "calories": 180},
    "baked potato": {"protein": 5, "calories": 280},
    "corn on the cob": {"protein": 5, "calories": 155},
    "coleslaw": {"protein": 1, "calories": 180},
    "mashed potatoes": {"protein": 4, "calories": 240},
    "broccoli": {"protein": 3, "calories": 55},
    "green beans": {"protein": 2, "calories": 35},
    "side salad": {"protein": 2, "calories": 100},
    "soup": {"protein": 8, "calories": 200},
    "chicken soup": {"protein": 12, "calories": 180},
    "chili": {"protein": 18, "calories": 300},
}


def lookup_popular_food(name: str) -> dict | None:
    """Fuzzy match a food name against the popular foods dictionary."""
    name_lower = name.lower().strip()
    # Exact match
    if name_lower in POPULAR_FOODS:
        return {"name": name, **POPULAR_FOODS[name_lower]}
    # Substring match — find best match
    matches = []
    for key, val in POPULAR_FOODS.items():
        if name_lower in key or key in name_lower:
            matches.append({"name": name, "match": key, **val})
    if matches:
        # Prefer shortest key (most specific match)
        matches.sort(key=lambda m: len(m["match"]))
        return matches[0]
    return None
