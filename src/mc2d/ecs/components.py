
from dataclasses import dataclass
import pygame

@dataclass
class Position:
    x: float
    y: float

@dataclass
class Velocity:
    x: float = 0.0
    y: float = 0.0

@dataclass
class Sprite:
    image: pygame.Surface
    offset_x: int = 0
    offset_y: int = 0
    layer: int = 1

@dataclass
class Player:
    selected_slot: int = 0 # 0-8 (Hotbar)

@dataclass
class Collider:
    width: float
    height: float
    is_trigger: bool = False

@dataclass
class Health:
    hp: float
    max_hp: float
    invulnerable_timer: float = 0.0  # Seconds of invulnerability after hit

@dataclass
class Dead:
    pass  # Tag component
