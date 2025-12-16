
from mc2d.ecs.mini_esper import Processor
from mc2d.ecs.components import Position, Health, Dead, Player
from mc2d.ecs.systems.ai import MobAI
import math
import pygame

class CombatSystem(Processor):
    def __init__(self):
        self.attack_cooldown = 0.0

    def process(self, dt: float):
        # Update cooldowns
        if self.attack_cooldown > 0:
            self.attack_cooldown -= dt
        
        # 1. Update invulnerability timers
        for ent, health in self.world.get_components(Health):
            if health.invulnerable_timer > 0:
                health.invulnerable_timer -= dt
        
        # 2. Find player
        player_ent = -1
        player_pos = None
        player_health = None
        
        for ent, (pos, health, _) in self.world.get_components(Position, Health, Player):
            player_ent = ent
            player_pos = pos
            player_health = health
            break
        
        if not player_pos or not player_health:
            return
        
        # Check if player already dead
        if self.world.try_component(player_ent, Dead):
            return
        
        # 3. Player attack (Space key or Left Click while holding weapon)
        mouse = pygame.mouse.get_pressed()
        keys = pygame.key.get_pressed()
        
        if (keys[pygame.K_SPACE] or mouse[0]) and self.attack_cooldown <= 0:
            # Check if player has a weapon (check hotbar)
            from mc2d.gameplay.inventory import Inventory
            inv = self.world.try_component(player_ent, Inventory)
            player_comp = self.world.try_component(player_ent, Player)
            
            has_weapon = False
            attack_damage = 1.0  # Fist damage
            attack_range = 1.5
            
            if inv and player_comp:
                slot_idx = player_comp.selected_slot
                if 0 <= slot_idx < len(inv.slots):
                    stack = inv.slots[slot_idx]
                    if stack and stack.item_id >= 17 and stack.item_id <= 20:  # Weapon IDs
                        has_weapon = True
                        # Damage based on weapon
                        weapon_damage = {17: 2.0, 18: 3.0, 19: 4.0, 20: 5.0}  # Wood, Stone, Iron, Diamond
                        attack_damage = weapon_damage.get(stack.item_id, 2.0)
                        attack_range = 2.0
            
            # Find mobs in range and attack
            for ent, (pos, ai) in self.world.get_components(Position, MobAI):
                dx = pos.x - player_pos.x
                dy = pos.y - player_pos.y
                dist = math.sqrt(dx*dx + dy*dy)
                
                if dist < attack_range:
                    # Deal damage
                    mob_health = self.world.try_component(ent, Health)
                    if mob_health and mob_health.invulnerable_timer <= 0:
                        mob_health.hp -= attack_damage
                        mob_health.invulnerable_timer = 0.3
                        print(f"Hit mob for {attack_damage} damage! Mob HP: {mob_health.hp}")
                        
                        if mob_health.hp <= 0:
                            # Kill mob
                            self.world.delete_entity(ent)
                            print("Mob killed!")
                            # Drop loot
                            if ai.mob_type == "zombie":
                                if inv:
                                    inv.add_item(21, 1)  # Rotten flesh
                            elif ai.mob_type in ["cow", "pig"]:
                                if inv:
                                    inv.add_item(22, 2)  # Raw meat
                        break  # Only hit one mob
            
            self.attack_cooldown = 0.5  # Half second between attacks
        
        # 4. Mob attacks on Player
        for ent, (pos, ai) in self.world.get_components(Position, MobAI):
            if ai.mob_type != "zombie":
                continue
                
            dx = player_pos.x - pos.x
            dy = player_pos.y - pos.y
            dist = math.sqrt(dx*dx + dy*dy)
            
            if dist < 1.0 and player_health.invulnerable_timer <= 0:
                damage = 1.0
                player_health.hp -= damage
                player_health.invulnerable_timer = 0.5
                print(f"Player took {damage} damage! HP: {player_health.hp}/{player_health.max_hp}")
                
                if player_health.hp <= 0:
                    print("Player died!")
                    self.world.add_component(player_ent, Dead())
                break
