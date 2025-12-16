
import numpy as np

CHUNK_SIZE = 32

class Chunk:
    def __init__(self, cx: int, cy: int):
        self.cx = cx
        self.cy = cy
        # Layer 0: Ground, Layer 1: Objects (Trees etc)
        self.layers = np.zeros((2, CHUNK_SIZE, CHUNK_SIZE), dtype=np.uint16)
    
    def get_block(self, x: int, y: int, layer: int = 0) -> int:
        if 0 <= x < CHUNK_SIZE and 0 <= y < CHUNK_SIZE:
            return self.layers[layer, y, x]
        return 0

    def set_block(self, x: int, y: int, block_id: int, layer: int = 0):
        if 0 <= x < CHUNK_SIZE and 0 <= y < CHUNK_SIZE:
            self.layers[layer, y, x] = block_id
