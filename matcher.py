from recipes import RECIPES

def evaluate_recipe(user_products: list[str], recipe: dict) -> dict:
    ingredients = recipe["ingredients"]
    matched = []
    missing = []
    for i in ingredients:
        if i in user_products:
            matched.append(i)
        else:
            missing.append(i)
    score = len(matched) / len(ingredients)
    return {
        "matched": matched,
        "missing": missing,
        "score": score
    }

def find_recipes(user_products: list[str]) -> list[dict]:
    results = []
    for name, recipe in RECIPES.items():
        result = evaluate_recipe(user_products, recipe)
        result["name"] = name
        results.append(result)
    results.sort(key=lambda r: r["score"], reverse=True)
    return results