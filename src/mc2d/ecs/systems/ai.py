
from mc2d.ecs.mini_esper import Processor
from mc2d.ecs.components import Position, Velocity, Player
from mc2d.world.tilemap import Tilemap
from dataclasses import dataclass
import math
import random

@dataclass
class MobAI:
    mob_type: str
    target_entity: int = -1
    speed: float = 2.0
    detect_range: float = 10.0
    wander_timer: float = 0.0
    wander_dir_x: float = 0.0
    wander_dir_y: float = 0.0

class AISystem(Processor):
    def __init__(self, tilemap: Tilemap, day_night=None):
        self.tilemap = tilemap
        self.day_night = day_night

    def process(self, dt: float):
        # Find Player Position
        player_pos = None
        for ent, (pos, _) in self.world.get_components(Position, Player):
            player_pos = pos
            break

        # Update Mobs
        for ent, (pos, vel, ai) in self.world.get_components(Position, Velocity, MobAI):
            if ai.mob_type == "zombie":
                self._process_zombie(pos, vel, ai, player_pos, dt)
            elif ai.mob_type in ["cow", "pig", "sheep", "chicken"]:
                self._process_passive(pos, vel, ai, player_pos, dt)
    
    def _process_zombie(self, pos, vel, ai, player_pos, dt):
        if not player_pos:
            vel.x = 0
            vel.y = 0
            return
        
        # Only active at night or always for now
        dx = player_pos.x - pos.x
        dy = player_pos.y - pos.y
        dist = math.sqrt(dx*dx + dy*dy)
        
        if dist < ai.detect_range:
            if dist > 0.5:
                vel.x = (dx / dist) * ai.speed
                vel.y = (dy / dist) * ai.speed
            else:
                vel.x = 0
                vel.y = 0
        else:
            vel.x = 0
            vel.y = 0

    def _process_passive(self, pos, vel, ai, player_pos, dt):
        # Wander behavior
        ai.wander_timer -= dt
        
        if ai.wander_timer <= 0:
            # New random direction or stop
            if random.random() < 0.3:
                # Stop
                ai.wander_dir_x = 0
                ai.wander_dir_y = 0
                ai.wander_timer = random.uniform(1.0, 3.0)
            else:
                # Random direction
                angle = random.uniform(0, 2 * math.pi)
                ai.wander_dir_x = math.cos(angle)
                ai.wander_dir_y = math.sin(angle)
                ai.wander_timer = random.uniform(2.0, 5.0)
        
        # Flee from player if too close
        if player_pos:
            dx = pos.x - player_pos.x
            dy = pos.y - player_pos.y
            dist = math.sqrt(dx*dx + dy*dy)
            
            if dist < 3.0:  # Flee range
                if dist > 0:
                    vel.x = (dx / dist) * ai.speed * 1.5
                    vel.y = (dy / dist) * ai.speed * 1.5
                return
        
        # Apply wander
        vel.x = ai.wander_dir_x * ai.speed * 0.5
        vel.y = ai.wander_dir_y * ai.speed * 0.5
