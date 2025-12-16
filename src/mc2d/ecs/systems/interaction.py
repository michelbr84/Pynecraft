
from mc2d.ecs.mini_esper import Processor
from mc2d.world.tilemap import Tilemap
from mc2d.engine.camera import Camera
from mc2d.core.config import SETTINGS
from mc2d.gameplay.blocks import BLOCKS
from mc2d.gameplay.inventory import Inventory
from mc2d.ecs.components import Player
import pygame

class InteractionSystem(Processor):
    def __init__(self, tilemap: Tilemap, camera: Camera):
        self.tilemap = tilemap
        self.camera = camera
        self.cooldown = 0.0
        
    def process(self, dt: float):
        if self.cooldown > 0:
            self.cooldown -= dt
            
        # Hotbar Selection
        keys = pygame.key.get_pressed()
        
        # Get Player Component to update selection
        # Optimization: Store player entity ID if possible or query efficiently
        # We'll just query Player
        player_ent = -1
        player_comp = None
        for ent, p in self.world.get_components(Player):
            player_ent = ent
            player_comp = p
            break
            
        if player_comp:
            if keys[pygame.K_1]: player_comp.selected_slot = 0
            if keys[pygame.K_2]: player_comp.selected_slot = 1
            if keys[pygame.K_3]: player_comp.selected_slot = 2
            if keys[pygame.K_4]: player_comp.selected_slot = 3
            if keys[pygame.K_5]: player_comp.selected_slot = 4
            if keys[pygame.K_6]: player_comp.selected_slot = 5
            if keys[pygame.K_7]: player_comp.selected_slot = 6
            if keys[pygame.K_8]: player_comp.selected_slot = 7
            if keys[pygame.K_9]: player_comp.selected_slot = 8

        mouse_pressed = pygame.mouse.get_pressed()
        
        if (mouse_pressed[0] or mouse_pressed[2]) and self.cooldown <= 0 and player_comp:
            mx, my = pygame.mouse.get_pos()
            wx, wy = self.camera.to_world(mx, my)
            
            # Convert to tile
            tx = int(wx // SETTINGS.world.tile_size)
            ty = int(wy // SETTINGS.world.tile_size)
            
            inv = self.world.try_component(player_ent, Inventory)
            
            # Left Click: Mine (set to air)
            if mouse_pressed[0]: # Left
                # Check if block exists
                b = self.tilemap.get_block(tx, ty, 0) # Layer 0
                if b != 0:
                    print(f"Mined block {b} at {tx}, {ty}")
                    self.tilemap.set_block(tx, ty, 0, 0)
                    # Add to inventory (simple drop)
                    if inv: 
                        inv.add_item(b, 1)
                    self.cooldown = 0.2

            # Right Click: Place
            if mouse_pressed[2]: # Right
                # Check if empty (simple check)
                b = self.tilemap.get_block(tx, ty, 0)
                if b == 0:
                     # Get item from selected slot
                     if inv:
                         slot_idx = player_comp.selected_slot
                         if 0 <= slot_idx < len(inv.slots):
                             stack = inv.slots[slot_idx]
                             if stack:
                                 # Place it
                                 print(f"Placed block {stack.item_id} at {tx}, {ty}")
                                 self.tilemap.set_block(tx, ty, stack.item_id, 0)
                                 # Consume
                                 inv.remove_item(stack.item_id, 1)
                                 self.cooldown = 0.2
