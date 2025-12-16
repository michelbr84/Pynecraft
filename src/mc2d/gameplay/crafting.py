
from dataclasses import dataclass
from typing import List, Dict

@dataclass
class Ingredient:
    item_id: int
    count: int = 1

@dataclass
class Recipe:
    inputs: List[Ingredient]
    output_id: int
    output_count: int = 1

class CraftingManager:
    def __init__(self):
        self.recipes = []
    
    def add_recipe(self, recipe: Recipe):
        self.recipes.append(recipe)

    def find_recipe(self, input_ids: List[int]) -> Recipe | None:
        # Very simple shapeless crafting for now
        # Check if we have a recipe where inputs match
        # This is a naive implementation
        import collections
        input_counts = collections.Counter(input_ids)
        
        for r in self.recipes:
            req_counts = collections.Counter()
            for inp in r.inputs:
                req_counts[inp.item_id] += inp.count
            
            # Simple check, exact match
            if input_counts == req_counts:
                return r
        return None

CRAFTING = CraftingManager()
