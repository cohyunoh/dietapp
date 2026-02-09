from __future__ import annotations

from pathlib import Path

from .models import GroceryItem, GroceryList, Ingredient, MacroProfile, Recipe
from .storage import RecipeStore

DATA_PATH = Path("data/recipes.json")


def prompt_float(label: str) -> float:
    while True:
        value = input(f"{label}: ").strip()
        try:
            return float(value)
        except ValueError:
            print("Please enter a number.")


def prompt_macros() -> MacroProfile:
    print("Enter macros per unit (e.g. per 100g or per 1 item).")
    return MacroProfile(
        calories=prompt_float("Calories"),
        protein=prompt_float("Protein (g)"),
        carbs=prompt_float("Carbs (g)"),
        fat=prompt_float("Fat (g)"),
    )


def add_recipe(recipes: list[Recipe]) -> None:
    title = input("Recipe title: ").strip()
    source_url = input("Source URL (YouTube/Instagram/TikTok/etc.): ").strip()
    ingredients: list[Ingredient] = []

    while True:
        name = input("Ingredient name (leave blank to finish): ").strip()
        if not name:
            break
        quantity = prompt_float("Quantity")
        unit = input("Unit (e.g. g, oz, item): ").strip() or "unit"
        macros = prompt_macros()
        ingredients.append(
            Ingredient(
                name=name,
                quantity=quantity,
                unit=unit,
                macros_per_unit=macros,
            )
        )

    recipes.append(Recipe(title=title, source_url=source_url, ingredients=ingredients))
    print(f"Added recipe '{title}' with {len(ingredients)} ingredient(s).")


def build_grocery_list(recipes: list[Recipe]) -> GroceryList:
    items: dict[str, GroceryItem] = {}
    total = MacroProfile(0, 0, 0, 0)

    for recipe in recipes:
        for ingredient in recipe.ingredients:
            key = ingredient.name.lower()
            item_macros = ingredient.total_macros()
            total = total + item_macros

            if key in items:
                existing = items[key]
                existing.quantity += ingredient.quantity
                existing.target_macros = existing.target_macros + item_macros
                if recipe.title not in existing.source_recipes:
                    existing.source_recipes.append(recipe.title)
            else:
                items[key] = GroceryItem(
                    name=ingredient.name,
                    quantity=ingredient.quantity,
                    unit=ingredient.unit,
                    target_macros=item_macros,
                    source_recipes=[recipe.title],
                )

    return GroceryList(items=items, total_macros=total)


def scan_item(grocery_list: GroceryList) -> None:
    name = input("Scanned item name: ").strip()
    if not name:
        print("No item name provided.")
        return

    key = name.lower()
    if key not in grocery_list.items:
        print("Item is not in the grocery list.")
        return

    item = grocery_list.items[key]
    print(
        "Enter the macros for the item you are scanning so we can compare with the target."
    )
    macros = prompt_macros()
    actual_total = macros.scale(item.quantity)
    diff = actual_total.difference(item.target_macros)

    print("Comparison with target macros:")
    print(
        f"Target: {item.target_macros.calories:.0f} kcal, "
        f"{item.target_macros.protein:.1f}g protein, "
        f"{item.target_macros.carbs:.1f}g carbs, "
        f"{item.target_macros.fat:.1f}g fat"
    )
    print(
        f"Actual: {actual_total.calories:.0f} kcal, "
        f"{actual_total.protein:.1f}g protein, "
        f"{actual_total.carbs:.1f}g carbs, "
        f"{actual_total.fat:.1f}g fat"
    )
    print(
        f"Difference: {diff.calories:.0f} kcal, "
        f"{diff.protein:.1f}g protein, "
        f"{diff.carbs:.1f}g carbs, "
        f"{diff.fat:.1f}g fat"
    )


def main() -> None:
    store = RecipeStore(DATA_PATH)
    recipes = store.load()

    while True:
        print("\nDietApp MVP")
        print("1. Add recipe")
        print("2. View grocery list")
        print("3. Scan item")
        print("4. Save & exit")
        choice = input("Select an option: ").strip()

        if choice == "1":
            add_recipe(recipes)
        elif choice == "2":
            grocery_list = build_grocery_list(recipes)
            print(grocery_list.to_summary())
        elif choice == "3":
            grocery_list = build_grocery_list(recipes)
            scan_item(grocery_list)
        elif choice == "4":
            store.save(recipes)
            print("Saved recipes. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
