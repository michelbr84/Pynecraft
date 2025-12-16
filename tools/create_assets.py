
import pygame
import os

BLOCK_COLORS = {
    "grass.png": (100, 200, 50),
    "dirt.png": (120, 90, 40),
    "stone.png": (100, 100, 100),
    "water.png": (50, 100, 255),
    "wood.png": (100, 60, 20),
    "leaves.png": (50, 150, 50),
    "sand.png": (240, 240, 150),
    "bedrock.png": (20, 20, 20),
    "plank.png": (180, 120, 60),
    "table.png": (140, 90, 40),
    "coal.png": (40, 40, 40),
    "iron.png": (200, 180, 160),
    "gold.png": (255, 215, 0),
    "diamond.png": (0, 255, 255),
    "torch.png": (255, 200, 100),
    "sword_wood.png": (139, 90, 43),
    "sword_stone.png": (120, 120, 120),
    "sword_iron.png": (200, 200, 210),
    "sword_diamond.png": (0, 255, 255),
    "rotten_flesh.png": (100, 50, 50),
    "raw_meat.png": (200, 100, 100),
    "stick.png": (150, 100, 50),
}

PLAYER_COLOR = (255, 0, 0)
SIZE = 32

def create_assets():
    pygame.init()
    
    tile_dir = "assets/sprites/tiles"
    os.makedirs(tile_dir, exist_ok=True)
    
    for name, color in BLOCK_COLORS.items():
        s = pygame.Surface((SIZE, SIZE))
        s.fill(color)
        pygame.draw.rect(s, (min(255, color[0]+20), min(255, color[1]+20), min(255, color[2]+20)), (2, 2, SIZE-4, SIZE-4), 1)
        
        # Add ore sparkles for ore blocks
        if name in ["coal.png", "iron.png", "gold.png", "diamond.png"]:
            for i in range(5):
                px = 8 + (i * 5) % 20
                py = 8 + (i * 7) % 20
                pygame.draw.rect(s, (min(255, color[0]+60), min(255, color[1]+60), min(255, color[2]+60)), (px, py, 3, 3))
        
        pygame.image.save(s, os.path.join(tile_dir, name))
        print(f"Created {name}")

    # Player
    player_dir = "assets/sprites/player"
    os.makedirs(player_dir, exist_ok=True)
    s = pygame.Surface((SIZE, SIZE))
    s.fill(PLAYER_COLOR)
    pygame.draw.rect(s, (255, 255, 255), (8, 8, 8, 8))
    pygame.draw.rect(s, (255, 255, 255), (20, 8, 8, 8))
    pygame.image.save(s, os.path.join(player_dir, "player_idle.png"))
    print("Created player_idle.png")
    
    # Mobs
    mobs_dir = "assets/sprites/mobs"
    os.makedirs(mobs_dir, exist_ok=True)
    
    # Zombie (green)
    s = pygame.Surface((SIZE, SIZE))
    s.fill((0, 150, 0))
    pygame.draw.rect(s, (50, 50, 50), (8, 8, 6, 6))
    pygame.draw.rect(s, (50, 50, 50), (18, 8, 6, 6))
    pygame.image.save(s, os.path.join(mobs_dir, "zombie.png"))
    print("Created zombie.png")
    
    # Cow (brown with spots)
    s = pygame.Surface((SIZE, SIZE))
    s.fill((139, 69, 19))
    pygame.draw.rect(s, (255, 255, 255), (5, 5, 8, 8))
    pygame.draw.rect(s, (255, 255, 255), (18, 15, 6, 6))
    pygame.image.save(s, os.path.join(mobs_dir, "cow.png"))
    print("Created cow.png")
    
    # Pig (pink)
    s = pygame.Surface((SIZE, SIZE))
    s.fill((255, 182, 193))
    pygame.draw.rect(s, (255, 150, 150), (12, 12, 8, 8))
    pygame.image.save(s, os.path.join(mobs_dir, "pig.png"))
    print("Created pig.png")

if __name__ == "__main__":
    create_assets()
