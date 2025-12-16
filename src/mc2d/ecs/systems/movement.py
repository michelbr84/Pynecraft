
from mc2d.ecs.mini_esper import Processor
import pygame
from mc2d.ecs.components import Position, Velocity, Player
from mc2d.world.tilemap import Tilemap, CHUNK_SIZE
from mc2d.core.config import SETTINGS
from mc2d.gameplay.blocks import BLOCKS

class MovementSystem(Processor):
    def __init__(self, tilemap: Tilemap):
        self.tilemap = tilemap

    def process(self, dt: float):
        # 1. Handle Player Input
        keys = pygame.key.get_pressed()
        for ent, vel in self.world.get_components(Velocity): # Getting generic velocity components
             # Check if this entity has Player tag
             if self.world.try_component(ent, Player):
                vel.x = 0
                vel.y = 0
                speed = 5.0 # tiles per second
                
                if keys[pygame.K_w]:
                    vel.y = -speed
                if keys[pygame.K_s]:
                    vel.y = speed
                if keys[pygame.K_a]:
                    vel.x = -speed
                if keys[pygame.K_d]:
                    vel.x = speed

        # 2. Apply Velocity with Collision
        # get_components(A, B) returns list of (ent, [a, b])
        for ent, data in self.world.get_components(Position, Velocity):
            pos, vel = data
            
            # Helper to check collision at world coords (x,y)
            def is_solid(wx, wy):
                tx, ty = int(wx), int(wy)
                # Check bounds (infinite world but check loaded)
                # Check Layer 1 (Walls/Trees)
                b1 = self.tilemap.get_block(tx, ty, 1)
                def1 = BLOCKS.get(b1)
                if def1 and def1.solid:
                    return True
                
                # Check Layer 0 (Water/Lava)
                b0 = self.tilemap.get_block(tx, ty, 0)
                def0 = BLOCKS.get(b0)
                # If water, treat as solid for walking for now
                if def0 and def0.liquid: 
                    return True
                if def0 and not def0.solid and not def0.liquid: # Void?
                     return False
                     
                return False

            player_size = 0.5
            
            # Move X
            pos.x += vel.x * dt
            # Check corners
            if is_solid(pos.x + 0.2, pos.y + 0.2) or \
               is_solid(pos.x + 0.8, pos.y + 0.2) or \
               is_solid(pos.x + 0.2, pos.y + 0.8) or \
               is_solid(pos.x + 0.8, pos.y + 0.8):
                pos.x -= vel.x * dt # Revert
                
            # Move Y
            pos.y += vel.y * dt
            if is_solid(pos.x + 0.2, pos.y + 0.2) or \
               is_solid(pos.x + 0.8, pos.y + 0.2) or \
               is_solid(pos.x + 0.2, pos.y + 0.8) or \
               is_solid(pos.x + 0.8, pos.y + 0.8):
                pos.y -= vel.y * dt # Revert
