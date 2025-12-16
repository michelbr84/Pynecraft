
import json
import os
from dataclasses import dataclass
from typing import Dict

@dataclass
class BlockDef:
    id: int
    name: str
    solid: bool
    texture: str
    liquid: bool = False
    transparent: bool = False

class BlockRegistry:
    def __init__(self):
        self.blocks: Dict[int, BlockDef] = {}
        self.name_to_id: Dict[str, int] = {}
    
    def load(self, path: str):
        with open(path, 'r') as f:
            data = json.load(f)
        
        for key, props in data.items():
            b = BlockDef(
                id=props['id'],
                name=props['name'],
                solid=props.get('solid', True),
                texture=props.get('texture', ''),
                liquid=props.get('liquid', False),
                transparent=props.get('transparent', False)
            )
            self.blocks[b.id] = b
            self.name_to_id[key] = b.id
            
    def get(self, block_id: int) -> BlockDef:
        return self.blocks.get(block_id)

BLOCKS = BlockRegistry()
