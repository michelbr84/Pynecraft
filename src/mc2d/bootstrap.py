
from mc2d.gameplay.crafting import CRAFTING, Recipe, Ingredient

def build_app():
    # Register Recipes
    
    # Wood (5) -> 4 Planks (10)
    CRAFTING.add_recipe(Recipe(
        inputs=[Ingredient(5, 1)],
        output_id=10,
        output_count=4
    ))
    
    # Planks (10 x 2) -> 4 Sticks (23)
    CRAFTING.add_recipe(Recipe(
        inputs=[Ingredient(10, 2)],
        output_id=23,
        output_count=4
    ))
    
    # Planks (10 x 4) -> Crafting Table (11)
    CRAFTING.add_recipe(Recipe(
        inputs=[Ingredient(10, 4)],
        output_id=11,
        output_count=1
    ))
    
    # Sticks (23 x 2) + Planks (10 x 2) -> Wooden Sword (17)
    CRAFTING.add_recipe(Recipe(
        inputs=[Ingredient(23, 2), Ingredient(10, 2)],
        output_id=17,
        output_count=1
    ))
    
    # Sticks (23 x 2) + Stone (3 x 2) -> Stone Sword (18)
    CRAFTING.add_recipe(Recipe(
        inputs=[Ingredient(23, 2), Ingredient(3, 2)],
        output_id=18,
        output_count=1
    ))
    
    # Sticks (23 x 2) + Iron (13 x 2) -> Iron Sword (19)
    CRAFTING.add_recipe(Recipe(
        inputs=[Ingredient(23, 2), Ingredient(13, 2)],
        output_id=19,
        output_count=1
    ))
    
    # Sticks (23 x 2) + Diamond (15 x 2) -> Diamond Sword (20)
    CRAFTING.add_recipe(Recipe(
        inputs=[Ingredient(23, 2), Ingredient(15, 2)],
        output_id=20,
        output_count=1
    ))
    
    return None
