
import pygame
import os

class AssetManager:
    def __init__(self, asset_path: str):
        self.base_path = asset_path
        self.images = {}
        self.fonts = {}

    def load_image(self, path: str, key: str = None) -> pygame.Surface:
        if key is None:
            key = path
        
        if key in self.images:
            return self.images[key]
        
        full_path = os.path.join(self.base_path, path)
        try:
            surface = pygame.image.load(full_path).convert_alpha()
            self.images[key] = surface
            return surface
        except Exception as e:
            print(f"Failed to load image {full_path}: {e}")
            # Return magenta square
            s = pygame.Surface((32, 32))
            s.fill((255, 0, 255))
            return s

    def get_image(self, key: str) -> pygame.Surface:
        return self.images.get(key)
