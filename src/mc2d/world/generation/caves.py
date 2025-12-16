
import noise
from mc2d.world.chunk import Chunk, CHUNK_SIZE
from mc2d.gameplay.blocks import BLOCKS

def generate_caves(chunk: Chunk, seed: int):
    """Generate cave systems using 3D noise (simulated with different offsets)"""
    scale = 0.15
    threshold = 0.6
    
    stone_id = BLOCKS.name_to_id.get('stone', 3)
    
    base_x = chunk.cx * CHUNK_SIZE
    base_y = chunk.cy * CHUNK_SIZE
    
    for y in range(CHUNK_SIZE):
        for x in range(CHUNK_SIZE):
            world_x = base_x + x
            world_y = base_y + y
            
            # Only carve caves in stone/underground areas
            current_block = chunk.get_block(x, y, 0)
            
            # Use simplex noise for cave generation
            cave_noise = noise.snoise2(world_x * scale, world_y * scale, 
                                       octaves=2, base=seed + 100)
            
            # Create cave if noise is above threshold
            if abs(cave_noise) > threshold and current_block == stone_id:
                chunk.set_block(x, y, 0, 0)  # Set to air
