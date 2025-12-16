
from pydantic import BaseModel

class WindowConfig(BaseModel):
    width: int = 1280
    height: int = 720
    title: str = "Pynecraft - Minecraft 2D Top-Down"
    fps: int = 60
    vsync: bool = True
    fullscreen: bool = False

class WorldConfig(BaseModel):
    chunk_size: int = 32
    tile_size: int = 32
    seed: int | str | None = None

class GameConfig(BaseModel):
    window: WindowConfig = WindowConfig()
    world: WorldConfig = WorldConfig()
    debug_mode: bool = True

SETTINGS = GameConfig()
