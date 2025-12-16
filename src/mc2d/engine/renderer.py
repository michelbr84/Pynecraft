
import pygame
import math
from mc2d.core.config import SETTINGS
from mc2d.core.assets import AssetManager
from mc2d.world.tilemap import Tilemap, CHUNK_SIZE
from mc2d.ecs.components import Position, Sprite
from mc2d.engine.camera import Camera
from mc2d.gameplay.blocks import BLOCKS

class Renderer:
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.assets = AssetManager("assets/sprites")
        self.font = pygame.font.SysFont("arial", 24)
        
        # Load block textures
        self.block_textures = {}
    
    def load_block_textures(self):
        # Ensure we have loaded block definitions
        for block_id, block_def in BLOCKS.blocks.items():
            if block_def.texture:
                self.block_textures[block_id] = self.assets.load_image(f"tiles/{block_def.texture}")

    def render(self, tilemap: Tilemap, camera: Camera, world):
        # 1. Render Visible Tiles
        # Calculate visible area in world coordinates
        start_x = int(camera.x) // SETTINGS.world.tile_size
        start_y = int(camera.y) // SETTINGS.world.tile_size
        end_x = (int(camera.x) + camera.width) // SETTINGS.world.tile_size + 1
        end_y = (int(camera.y) + camera.height) // SETTINGS.world.tile_size + 1
        
        tile_size = SETTINGS.world.tile_size

        # Iterate loops (optimization: iterate chunks then tiles)
        # For now, simple loop over view bounds
        for y in range(start_y, end_y):
            for x in range(start_x, end_x):
                # Layer 0
                block_id = tilemap.get_block(x, y, 0)
                if block_id != 0:
                    tex = self.block_textures.get(block_id)
                    if tex:
                        screen_pos = camera.to_screen(x * tile_size, y * tile_size)
                        self.screen.blit(tex, screen_pos)
                
                # Layer 1
                block_id_l1 = tilemap.get_block(x, y, 1)
                if block_id_l1 != 0:
                    tex = self.block_textures.get(block_id_l1)
                    if tex:
                        screen_pos = camera.to_screen(x * tile_size, y * tile_size)
                        self.screen.blit(tex, screen_pos)

        # 2. Render Entities
        for ent, (pos, sprite) in world.get_components(Position, Sprite):
            # Culling check
             # Convert world pos (tiles) to pixels
            px = pos.x * tile_size
            py = pos.y * tile_size
            
            sx, sy = camera.to_screen(px, py)
            
            # Simple bounds check
            if -tile_size < sx < camera.width and -tile_size < sy < camera.height:
                 self.screen.blit(sprite.image, (sx + sprite.offset_x, sy + sprite.offset_y))

        # 3. Debug Text
        fps = f"FPS: {int(SETTINGS.window.fps)}" # Mock, should use clock
        # self.screen.blit(self.font.render(fps, True, (255, 255, 255)), (10, 10))

    def render_hud(self, world, player_entity):
        from mc2d.gameplay.inventory import Inventory
        from mc2d.ecs.components import Player, Health
        
        # Get Screen size
        w, h = self.screen.get_size()
        
        # 0. Draw Health Bar
        health_comp = world.try_component(player_entity, Health)
        if health_comp:
            # Draw hearts (10 hearts = 20 HP)
            heart_width = 16
            for i in range(10):
                x = 10 + i * (heart_width + 2)
                y = 10
                
                # Calculate if this heart is full, half, or empty
                hp_for_heart = health_comp.hp - (i * 2)
                if hp_for_heart >= 2:
                    color = (255, 0, 0)  # Full heart
                elif hp_for_heart >= 1:
                    color = (200, 0, 0)  # Half heart (darker)
                else:
                    color = (50, 0, 0)  # Empty heart
                
                pygame.draw.rect(self.screen, color, (x, y, heart_width, heart_width))
                pygame.draw.rect(self.screen, (0, 0, 0), (x, y, heart_width, heart_width), 1)
        
        # 1. Draw Hotbar Background
        hotbar_w = 9 * 40 # 9 slots * 40px
        start_x = (w - hotbar_w) // 2
        y = h - 50
        
        pygame.draw.rect(self.screen, (50, 50, 50), (start_x - 5, y - 5, hotbar_w + 10, 50))
        
        # 2. Draw Slots
        inv = world.try_component(player_entity, Inventory)
        player_comp = world.try_component(player_entity, Player)
        
        selected_idx = player_comp.selected_slot if player_comp else 0

        if inv:
            for i in range(9):
                slot_x = start_x + i * 40
                
                # Highlight selected
                color = (100, 100, 100)
                if i == selected_idx:
                    color = (255, 255, 255) # White highlight
                
                pygame.draw.rect(self.screen, color, (slot_x, y, 36, 36), 2)
                
                # Draw Item
                item = inv.slots[i]
                if item:
                    tex = self.block_textures.get(item.item_id)
                    if tex:
                         # Scale down if needed
                         self.screen.blit(pygame.transform.scale(tex, (24, 24)), (slot_x + 6, y + 6))
                    
                    # Draw Count
                    if item.count > 1:
                        count_text = self.font.render(str(item.count), True, (255, 255, 255))
                        # Scale font down? SysFont size 24 is big
                        self.screen.blit(count_text, (slot_x + 20, y + 20))
