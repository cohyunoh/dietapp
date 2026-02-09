from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class MacroProfile:
    calories: float
    protein: float
    carbs: float
    fat: float

    def __add__(self, other: "MacroProfile") -> "MacroProfile":
        return MacroProfile(
            calories=self.calories + other.calories,
            protein=self.protein + other.protein,
            carbs=self.carbs + other.carbs,
            fat=self.fat + other.fat,
        )

    def scale(self, multiplier: float) -> "MacroProfile":
        return MacroProfile(
            calories=self.calories * multiplier,
            protein=self.protein * multiplier,
            carbs=self.carbs * multiplier,
            fat=self.fat * multiplier,
        )

    def difference(self, other: "MacroProfile") -> "MacroProfile":
        return MacroProfile(
            calories=self.calories - other.calories,
            protein=self.protein - other.protein,
            carbs=self.carbs - other.carbs,
            fat=self.fat - other.fat,
        )


@dataclass
class Ingredient:
    name: str
    quantity: float
    unit: str
    macros_per_unit: MacroProfile

    def total_macros(self) -> MacroProfile:
        return self.macros_per_unit.scale(self.quantity)


@dataclass
class Recipe:
    title: str
    source_url: str
    ingredients: List[Ingredient] = field(default_factory=list)

    def total_macros(self) -> MacroProfile:
        total = MacroProfile(0, 0, 0, 0)
        for ingredient in self.ingredients:
            total += ingredient.total_macros()
        return total


@dataclass
class GroceryItem:
    name: str
    quantity: float
    unit: str
    target_macros: MacroProfile
    source_recipes: List[str]

    def total_macros(self) -> MacroProfile:
        return self.target_macros


@dataclass
class GroceryList:
    items: Dict[str, GroceryItem]
    total_macros: MacroProfile

    def to_summary(self) -> str:
        lines = ["Grocery List:"]
        for item in self.items.values():
            lines.append(
                f"- {item.name}: {item.quantity} {item.unit} (from {', '.join(item.source_recipes)})"
            )
        lines.append(
            "Total Macros: "
            f"{self.total_macros.calories:.0f} kcal, "
            f"{self.total_macros.protein:.1f}g protein, "
            f"{self.total_macros.carbs:.1f}g carbs, "
            f"{self.total_macros.fat:.1f}g fat"
        )
        return "\n".join(lines)
