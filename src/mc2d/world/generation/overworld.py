
import noise
from mc2d.world.chunk import Chunk, CHUNK_SIZE
from mc2d.gameplay.blocks import BLOCKS

def generate_overworld_chunk(chunk: Chunk, seed: int):
    scale = 0.1
    octaves = 4
    persistence = 0.5
    lacunarity = 2.0
    
    # Cache block IDs
    grass_id = BLOCKS.name_to_id.get('grass', 1)
    water_id = BLOCKS.name_to_id.get('water', 4)
    sand_id = BLOCKS.name_to_id.get('sand', 7)
    stone_id = BLOCKS.name_to_id.get('stone', 3)
    leaves_id = BLOCKS.name_to_id.get('leaves', 6)
    wood_id = BLOCKS.name_to_id.get('wood', 5)

    base_x = chunk.cx * CHUNK_SIZE
    base_y = chunk.cy * CHUNK_SIZE

    for y in range(CHUNK_SIZE):
        for x in range(CHUNK_SIZE):
            world_x = base_x + x
            world_y = base_y + y
            
            # Use Simplex Noise (snoise2) instead of Perlin (pnoise2) for better quality and stability
            n = noise.snoise2(world_x * scale, world_y * scale, 
                              octaves=octaves, persistence=persistence, lacunarity=lacunarity, 
                              base=seed)
            
            # Ground Layer
            if n < -0.05:
                block = water_id
            elif n < 0.05:
                block = sand_id
            else:
                block = grass_id
            
            chunk.set_block(x, y, block, layer=0)

            # Simple Tree Generation (Random based on noise or rand)
            if block == grass_id:
                # Use another noise layer for density
                n_tree = noise.snoise2(world_x * 0.5, world_y * 0.5, base=seed+1)
                if n_tree > 0.4:
                    chunk.set_block(x, y, wood_id, layer=1)
