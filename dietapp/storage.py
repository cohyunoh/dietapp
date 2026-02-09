from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path
from typing import List

from .models import Ingredient, MacroProfile, Recipe


class RecipeStore:
    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> List[Recipe]:
        if not self.path.exists():
            return []
        raw = json.loads(self.path.read_text())
        recipes = []
        for recipe_data in raw:
            ingredients = []
            for ingredient_data in recipe_data["ingredients"]:
                macros = MacroProfile(**ingredient_data["macros_per_unit"])
                ingredients.append(
                    Ingredient(
                        name=ingredient_data["name"],
                        quantity=ingredient_data["quantity"],
                        unit=ingredient_data["unit"],
                        macros_per_unit=macros,
                    )
                )
            recipes.append(
                Recipe(
                    title=recipe_data["title"],
                    source_url=recipe_data["source_url"],
                    ingredients=ingredients,
                )
            )
        return recipes

    def save(self, recipes: List[Recipe]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = []
        for recipe in recipes:
            recipe_data = asdict(recipe)
            payload.append(recipe_data)
        self.path.write_text(json.dumps(payload, indent=2))
