
from mc2d.engine.window import Window
from mc2d.engine.renderer import Renderer
from mc2d.engine.camera import Camera
from mc2d.core.config import SETTINGS
from mc2d.world.tilemap import Tilemap
from mc2d.world.generation.overworld import generate_overworld_chunk
from mc2d.gameplay.blocks import BLOCKS
from mc2d.ecs.world import ECSWorld
from mc2d.ecs.components import Position, Velocity, Sprite, Player, Collider, Health, Dead
from mc2d.ecs.systems.movement import MovementSystem
from mc2d.ecs.systems.interaction import InteractionSystem
from mc2d.engine.ui import MainMenu, PauseMenu
from mc2d.world.lighting import DayNightCycle
import pygame
import os
import time

from mc2d.persistence.save_manager import SaveManager

class Game:
    def __init__(self):
        self.window = Window()
        
        # Load Data
        BLOCKS.load("data/registries/blocks.json")
        
        self.renderer = Renderer(self.window.screen)
        self.renderer.load_block_textures()
        
        self.tilemap = Tilemap()
        self.camera = Camera(SETTINGS.window.width, SETTINGS.window.height)
        
        self.save_manager = SaveManager()
        
        # Day/Night cycle
        self.day_night = DayNightCycle()
        
        # Game state
        self.state = "menu"  # menu, playing, paused
        self.main_menu = MainMenu(self.window.screen)
        self.pause_menu = PauseMenu(self.window.screen)
        
        # Auto-save timer
        self.auto_save_timer = 0.0
        self.auto_save_interval = 60.0  # Save every 60 seconds
        
        self.ecs = None
        self.player_entity = None
        self.running = True
        
    def generate_world(self, seed=None):
        """Generate world with given seed"""
        # Resolve Seed
        if seed:
            if isinstance(seed, str):
                import hashlib
                h = hashlib.sha256(seed.encode()).hexdigest()
                SETTINGS.world.seed = int(h[:7], 16) % 1000000
            else:
                SETTINGS.world.seed = seed % 1000000
            print(f"Using Seed: {SETTINGS.world.seed}")
        else:
            import random
            SETTINGS.world.seed = random.randint(0, 999999)
            print(f"No seed provided. Generated random seed: {SETTINGS.world.seed}")
        
        print("Generating world...")
        for cy in range(-1, 2):
            for cx in range(-1, 2):
                chunk = self.tilemap.get_chunk(cx, cy)
                generate_overworld_chunk(chunk, SETTINGS.world.seed)
        print("World generated.")
        
        # Initialize ECS
        self.ecs = ECSWorld()
        self.ecs.add_processor(MovementSystem(self.tilemap))
        
        from mc2d.ecs.systems.ai import AISystem
        self.ecs.add_processor(AISystem(self.tilemap, self.day_night))
        
        from mc2d.ecs.systems.combat import CombatSystem
        self.ecs.add_processor(CombatSystem())
        
        self.ecs.add_processor(InteractionSystem(self.tilemap, self.camera))
        
        self.setup_player()
        self.spawn_mobs()
        
    def spawn_mobs(self):
        from mc2d.ecs.systems.ai import MobAI
        
        # Zombie
        zombie_img = self.renderer.assets.load_image("mobs/zombie.png")
        self.ecs.create_entity(
            Position(5, 5),
            Velocity(0, 0),
            Sprite(zombie_img),
            MobAI("zombie", speed=2.0, detect_range=10.0),
            Collider(0.8, 0.8),
            Health(hp=10.0, max_hp=10.0)  # Zombie has 10 HP
        )
        
        # Passive mobs
        import random
        
        # Spawn some cows
        cow_img = self.renderer.assets.load_image("mobs/cow.png")
        for _ in range(3):
            self.ecs.create_entity(
                Position(random.uniform(-10, 10), random.uniform(-10, 10)),
                Velocity(0, 0),
                Sprite(cow_img),
                MobAI("cow", speed=1.0),
                Collider(0.8, 0.8),
                Health(hp=5.0, max_hp=5.0)
            )
        
        # Spawn some pigs
        pig_img = self.renderer.assets.load_image("mobs/pig.png")
        for _ in range(3):
            self.ecs.create_entity(
                Position(random.uniform(-10, 10), random.uniform(-10, 10)),
                Velocity(0, 0),
                Sprite(pig_img),
                MobAI("pig", speed=1.0),
                Collider(0.8, 0.8),
                Health(hp=5.0, max_hp=5.0)
            )

    def setup_player(self):
        from mc2d.gameplay.inventory import Inventory
        
        player_img = self.renderer.assets.load_image("player/player_idle.png")
        inv = Inventory()
        inv.add_item(1, 100)  # Grass
        inv.add_item(3, 100)  # Stone
        inv.add_item(5, 100)  # Wood
        inv.add_item(17, 1)   # Wooden Sword
        
        self.player_entity = self.ecs.create_entity(
            Position(0, 0),
            Velocity(0, 0),
            Sprite(player_img),
            Player(),
            Collider(0.8, 0.8),
            Health(hp=20.0, max_hp=20.0),
            inv
        )
        
        # Clear spawn area (3x3 around player)
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                self.tilemap.set_block(dx, dy, 0, 0)  # Set to air
        
        self.camera.x = -SETTINGS.window.width // 2
        self.camera.y = -SETTINGS.window.height // 2

    def run(self):
        while self.running and self.window.running:
            dt = self.window.dt
            
            if self.state == "menu":
                self._run_menu(dt)
            elif self.state == "playing":
                self._run_game(dt)
            elif self.state == "paused":
                self._run_paused(dt)
        
        pygame.quit()

    def _run_menu(self, dt):
        for event in self.window.handle_events():
            result = self.main_menu.handle_event(event)
            if result == "play":
                seed = self.main_menu.seed_input if self.main_menu.seed_input else None
                self.generate_world(seed)
                self.state = "playing"
            elif result == "quit":
                self.running = False
        
        self.window.clear()
        self.main_menu.render()
        self.window.flip()

    def _run_paused(self, dt):
        for event in self.window.handle_events():
            result = self.pause_menu.handle_event(event)
            if result == "resume":
                self.state = "playing"
            elif result == "save_game":
                self.save_manager.save_game(self.tilemap, self.ecs, self.player_entity)
            elif result == "main_menu":
                self.state = "menu"
            elif result == "quit":
                self.running = False
        
        self.pause_menu.render()
        self.window.flip()

    def _run_game(self, dt):
        # Update day/night
        self.day_night.update(dt)
        
        # Auto-save
        self.auto_save_timer += dt
        if self.auto_save_timer >= self.auto_save_interval:
            self.save_manager.save_game(self.tilemap, self.ecs, self.player_entity)
            self.auto_save_timer = 0.0
            print("Auto-saved!")
        
        # Input
        for event in self.window.handle_events():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.state = "paused"
                if event.key == pygame.K_F5:
                    self.save_manager.save_game(self.tilemap, self.ecs, self.player_entity)
                if event.key == pygame.K_F9:
                    self.save_manager.load_game(self.tilemap, self.ecs, self.player_entity)
                if event.key == pygame.K_e:
                    from mc2d.gameplay.inventory import Inventory
                    from mc2d.gameplay.crafting import CRAFTING
                    
                    inv = self.ecs.try_component(self.player_entity, Inventory)
                    if inv:
                        wood_count = sum(s.count for s in inv.slots if s and s.item_id == 5)
                        if wood_count >= 1:
                            recipe = CRAFTING.find_recipe([5])
                            if recipe:
                                inv.remove_item(5, 1)
                                inv.add_item(recipe.output_id, recipe.output_count)
                                print("Crafted Planks!")
        
        # Update Systems
        self.ecs.process(dt)
        
        # Check if player is dead
        if self.ecs.try_component(self.player_entity, Dead):
            self._handle_death(dt)
            return
        
        # Update Camera
        player_pos = self.ecs.try_component(self.player_entity, Position)
        if player_pos:
            self.camera.follow(player_pos)
        self.camera.update()
        
        # Render
        self.window.clear()
        self.renderer.render(self.tilemap, self.camera, self.ecs)
        
        # Day/Night overlay
        overlay = pygame.Surface((SETTINGS.window.width, SETTINGS.window.height), pygame.SRCALPHA)
        overlay.fill(self.day_night.get_overlay_color())
        self.window.screen.blit(overlay, (0, 0))
        
        self.renderer.render_hud(self.ecs, self.player_entity)
        
        # Time display
        font = pygame.font.SysFont("arial", 18)
        time_text = font.render(f"Time: {self.day_night.get_time_string()}", True, (255, 255, 255))
        self.window.screen.blit(time_text, (SETTINGS.window.width - 100, 10))
        
        self.window.flip()

    def _handle_death(self, dt):
        self.window.clear()
        font = pygame.font.SysFont("arial", 48)
        text = font.render("YOU DIED", True, (255, 0, 0))
        text_rect = text.get_rect(center=(SETTINGS.window.width // 2, SETTINGS.window.height // 2))
        self.window.screen.blit(text, text_rect)
        
        small_font = pygame.font.SysFont("arial", 24)
        respawn_text = small_font.render("Press R to Respawn", True, (255, 255, 255))
        respawn_rect = respawn_text.get_rect(center=(SETTINGS.window.width // 2, SETTINGS.window.height // 2 + 60))
        self.window.screen.blit(respawn_text, respawn_rect)
        
        self.window.flip()
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:
            self.ecs.remove_component(self.player_entity, Dead)
            health = self.ecs.try_component(self.player_entity, Health)
            if health:
                health.hp = health.max_hp
            pos = self.ecs.try_component(self.player_entity, Position)
            if pos:
                pos.x = 0
                pos.y = 0
            print("Player respawned!")
