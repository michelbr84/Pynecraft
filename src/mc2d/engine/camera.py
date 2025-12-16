
from dataclasses import dataclass
from mc2d.core.config import SETTINGS

class Camera:
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.x = 0.0
        self.y = 0.0
        self.target = None

    def update(self):
        if self.target:
            # Center on target
            # Assuming target has property x, y (Position component)
            target_x = self.target.x * SETTINGS.world.tile_size
            target_y = self.target.y * SETTINGS.world.tile_size
            
            self.x += (target_x - self.x - self.width / 2) * 0.1
            self.y += (target_y - self.y - self.height / 2) * 0.1

    def follow(self, target_entity_pos):
        self.target = target_entity_pos

    def to_screen(self, world_x: float, world_y: float) -> tuple[int, int]:
        return int(world_x - self.x), int(world_y - self.y)
    
    def to_world(self, screen_x: int, screen_y: int) -> tuple[float, float]:
        return (screen_x + self.x), (screen_y + self.y)
