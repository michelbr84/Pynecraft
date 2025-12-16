
import pygame
from mc2d.core.config import SETTINGS

class Window:
    def __init__(self):
        pygame.init()
        self.config = SETTINGS.window
        flags = pygame.SCALED
        if self.config.fullscreen:
            flags |= pygame.FULLSCREEN
        
        self.screen = pygame.display.set_mode(
            (self.config.width, self.config.height),
            flags,
            vsync=1 if self.config.vsync else 0
        )
        pygame.display.set_caption(self.config.title)
        self.clock = pygame.time.Clock()
        self.running = True

    @property
    def dt(self):
        return self.clock.get_time() / 1000.0

    def clear(self):
        self.screen.fill((0, 0, 0))

    def flip(self):
        pygame.display.flip()
        self.clock.tick(self.config.fps)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            # We will dispatch events to other systems here later
            yield event
