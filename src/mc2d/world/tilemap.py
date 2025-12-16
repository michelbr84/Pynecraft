
from typing import Dict, Tuple
from mc2d.world.chunk import Chunk, CHUNK_SIZE

class Tilemap:
    def __init__(self):
        self.chunks: Dict[Tuple[int, int], Chunk] = {}

    def get_chunk(self, cx: int, cy: int) -> Chunk:
        if (cx, cy) not in self.chunks:
            self.chunks[(cx, cy)] = Chunk(cx, cy)
            # Todo: Generate here if not exists
        return self.chunks[(cx, cy)]

    def get_block(self, world_x: int, world_y: int, layer: int = 0) -> int:
        cx = world_x // CHUNK_SIZE
        cy = world_y // CHUNK_SIZE
        lx = world_x % CHUNK_SIZE
        ly = world_y % CHUNK_SIZE
        
        chunk = self.chunks.get((cx, cy))
        if chunk:
            return chunk.get_block(lx, ly, layer)
        return 0

    def set_block(self, world_x: int, world_y: int, block_id: int, layer: int = 0):
        cx = world_x // CHUNK_SIZE
        cy = world_y // CHUNK_SIZE
        lx = world_x % CHUNK_SIZE
        ly = world_y % CHUNK_SIZE
        
        chunk = self.get_chunk(cx, cy)
        chunk.set_block(lx, ly, block_id, layer)
