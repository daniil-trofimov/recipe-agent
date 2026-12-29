import pandas as pd
from parser import parse_products
from matcher import find_recipes

def run_agent(goal: str) -> tuple[str, pd.DataFrame]:
    history = []
    products = parse_products(goal)
    history.append({
        "step": 1,
        "action": "parse products",
        "result": str(products)
    })
    recipes = find_recipes(products)
    history.append({
        "step": 2,
        "action": "find recipes",
        "result": str(recipes)
    })
    if not recipes:
        return "Nothing found", pd.DataFrame(history)
    the_best_recipe = recipes[0]
    history.append({
        "step": 3,
        "action": "find the best recipe",
        "result": str(the_best_recipe)
    })
    best_name = the_best_recipe["name"]
    missing = the_best_recipe["missing"]
    message = f"Best recipe: {best_name}. Missing: {missing}"
    return message, pd.DataFrame(history)
    