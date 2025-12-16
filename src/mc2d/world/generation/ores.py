
import noise
import random
from mc2d.world.chunk import Chunk, CHUNK_SIZE
from mc2d.gameplay.blocks import BLOCKS

# Ore definitions: (block_id, rarity, min_depth, max_depth)
ORE_TYPES = [
    ("coal", 12, 0.02),      # Common
    ("iron", 13, 0.015),     # Less common  
    ("gold", 14, 0.008),     # Rare
    ("diamond", 15, 0.003),  # Very rare
]

def generate_ores(chunk: Chunk, seed: int):
    """Scatter ores throughout stone areas"""
    stone_id = BLOCKS.name_to_id.get('stone', 3)
    
    base_x = chunk.cx * CHUNK_SIZE
    base_y = chunk.cy * CHUNK_SIZE
    
    # Use deterministic random based on chunk position
    rng = random.Random(seed + chunk.cx * 1000 + chunk.cy)
    
    for y in range(CHUNK_SIZE):
        for x in range(CHUNK_SIZE):
            current_block = chunk.get_block(x, y, 0)
            
            if current_block == stone_id:
                # Check each ore type
                for ore_name, ore_id, rarity in ORE_TYPES:
                    if rng.random() < rarity:
                        # Check if this ore exists in registry
                        if ore_id in BLOCKS.blocks:
                            chunk.set_block(x, y, ore_id, 0)
                            break  # Only one ore per tile
