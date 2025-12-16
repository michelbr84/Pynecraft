
import pygame
from mc2d.core.config import SETTINGS

class MainMenu:
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font_large = pygame.font.SysFont("arial", 64)
        self.font_medium = pygame.font.SysFont("arial", 32)
        self.font_small = pygame.font.SysFont("arial", 24)
        self.selected = 0
        self.options = ["Play", "Options", "Quit"]
        self.seed_input = ""
        self.typing_seed = False
        
    def handle_event(self, event) -> str | None:
        """Returns 'play', 'options', 'quit', or None"""
        if event.type == pygame.KEYDOWN:
            if self.typing_seed:
                if event.key == pygame.K_RETURN:
                    self.typing_seed = False
                elif event.key == pygame.K_BACKSPACE:
                    self.seed_input = self.seed_input[:-1]
                elif event.key == pygame.K_ESCAPE:
                    self.typing_seed = False
                    self.seed_input = ""
                else:
                    if len(self.seed_input) < 20 and event.unicode.isprintable():
                        self.seed_input += event.unicode
            else:
                if event.key == pygame.K_UP:
                    self.selected = (self.selected - 1) % len(self.options)
                elif event.key == pygame.K_DOWN:
                    self.selected = (self.selected + 1) % len(self.options)
                elif event.key == pygame.K_RETURN:
                    return self.options[self.selected].lower()
                elif event.key == pygame.K_s:
                    self.typing_seed = True
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if not self.typing_seed:
                mx, my = event.pos
                w, h = self.screen.get_size()
                for i, option in enumerate(self.options):
                    y = h // 2 + i * 50
                    if h // 2 + i * 50 - 20 < my < h // 2 + i * 50 + 30:
                        return option.lower()
        
        return None

    def render(self):
        w, h = self.screen.get_size()
        
        # Background gradient
        for y in range(h):
            color = (30, 50 + int(y / h * 30), 80 + int(y / h * 40))
            pygame.draw.line(self.screen, color, (0, y), (w, y))
        
        # Title
        title = self.font_large.render("PYNECRAFT", True, (255, 255, 255))
        title_rect = title.get_rect(center=(w // 2, h // 4))
        self.screen.blit(title, title_rect)
        
        # Subtitle
        subtitle = self.font_small.render("2D Top-Down Survival", True, (200, 200, 200))
        subtitle_rect = subtitle.get_rect(center=(w // 2, h // 4 + 50))
        self.screen.blit(subtitle, subtitle_rect)
        
        # Menu options
        for i, option in enumerate(self.options):
            color = (255, 255, 0) if i == self.selected else (255, 255, 255)
            text = self.font_medium.render(option, True, color)
            text_rect = text.get_rect(center=(w // 2, h // 2 + i * 50))
            self.screen.blit(text, text_rect)
            
            if i == self.selected:
                # Draw selection indicator
                pygame.draw.rect(self.screen, color, (text_rect.left - 20, text_rect.centery - 5, 10, 10))
        
        # Seed input
        seed_text = f"Seed: {self.seed_input if self.seed_input else '(Random)'}"
        if self.typing_seed:
            seed_text += "_"
        seed_surface = self.font_small.render(seed_text, True, (150, 255, 150) if self.typing_seed else (150, 150, 150))
        seed_rect = seed_surface.get_rect(center=(w // 2, h // 2 + 180))
        self.screen.blit(seed_surface, seed_rect)
        
        # Instructions
        instr = self.font_small.render("Press S to set seed | Arrow keys to navigate | Enter to select", True, (100, 100, 100))
        instr_rect = instr.get_rect(center=(w // 2, h - 50))
        self.screen.blit(instr, instr_rect)


class PauseMenu:
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.font_large = pygame.font.SysFont("arial", 48)
        self.font_medium = pygame.font.SysFont("arial", 28)
        self.selected = 0
        self.options = ["Resume", "Save Game", "Main Menu", "Quit"]
    
    def handle_event(self, event) -> str | None:
        """Returns action or None"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected = (self.selected - 1) % len(self.options)
            elif event.key == pygame.K_DOWN:
                self.selected = (self.selected + 1) % len(self.options)
            elif event.key == pygame.K_RETURN:
                return self.options[self.selected].lower().replace(" ", "_")
            elif event.key == pygame.K_ESCAPE:
                return "resume"
        return None

    def render(self):
        w, h = self.screen.get_size()
        
        # Semi-transparent overlay
        overlay = pygame.Surface((w, h), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        # Title
        title = self.font_large.render("PAUSED", True, (255, 255, 255))
        title_rect = title.get_rect(center=(w // 2, h // 3))
        self.screen.blit(title, title_rect)
        
        # Options
        for i, option in enumerate(self.options):
            color = (255, 255, 0) if i == self.selected else (255, 255, 255)
            text = self.font_medium.render(option, True, color)
            text_rect = text.get_rect(center=(w // 2, h // 2 + i * 40))
            self.screen.blit(text, text_rect)
