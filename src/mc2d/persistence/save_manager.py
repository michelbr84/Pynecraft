
import json
import os
from mc2d.world.tilemap import Tilemap, CHUNK_SIZE
from mc2d.ecs.components import Position
from mc2d.ecs.mini_esper import World
from mc2d.core.config import SETTINGS
import numpy as np

class SaveManager:
    def __init__(self, save_dir: str = "saves/default"):
        self.save_dir = save_dir
        os.makedirs(save_dir, exist_ok=True)
        
    def save_game(self, tilemap: Tilemap, world: World, player_entity: int):
        print("Saving game...")
        # 1. Save Player
        player_pos = world.try_component(player_entity, Position)
        player_data = {"x": player_pos.x, "y": player_pos.y} if player_pos else {"x": 0, "y": 0}
        
        # Save Inventory
        from mc2d.gameplay.inventory import Inventory
        inv = world.try_component(player_entity, Inventory)
        inv_data = []
        if inv:
            for slot in inv.slots:
                if slot:
                    # Convert numpy types to native Python int
                    inv_data.append({"id": int(slot.item_id), "count": int(slot.count)})
                else:
                    inv_data.append(None)
        player_data["inventory"] = inv_data
        
        with open(os.path.join(self.save_dir, "player.json"), "w") as f:
            json.dump(player_data, f)
            
        # 2. Save Chunks (Only modified ones? For now all in memory)
        # We iterate loaded chunks
        chunks_data = []
        for (cx, cy), chunk in tilemap.chunks.items():
            # Convert arrays to list
            c_data = {
                "cx": cx, 
                "cy": cy,
                "layer0": chunk.layers[0].tolist(),
                "layer1": chunk.layers[1].tolist()
            }
            chunks_data.append(c_data)
        
        # Split into files or one big file? One big file for simplicity now.
        world_data = {
             "seed": SETTINGS.world.seed,
             "chunks": chunks_data
        }
        
        with open(os.path.join(self.save_dir, "world.json"), "w") as f:
            json.dump(world_data, f)
        print("Game saved.")

    def load_game(self, tilemap: Tilemap, world: World, player_entity: int):
        print("Loading game...")
        # 1. Load Player
        p_path = os.path.join(self.save_dir, "player.json")
        if os.path.exists(p_path):
            with open(p_path, "r") as f:
                data = json.load(f)
                pos = world.try_component(player_entity, Position)
                if pos:
                    pos.x = data["x"]
                    pos.y = data["y"]
                
                # Load Inventory
                if "inventory" in data:
                    from mc2d.gameplay.inventory import Inventory, ItemStack
                    inv = world.try_component(player_entity, Inventory)
                    if inv:
                        inv_data = data["inventory"]
                        for i, slot_data in enumerate(inv_data):
                            if i < len(inv.slots):
                                if slot_data:
                                    inv.slots[i] = ItemStack(slot_data["id"], slot_data["count"])
                                else:
                                    inv.slots[i] = None
        
        # 2. Load Chunks
        w_path = os.path.join(self.save_dir, "world.json")
        if os.path.exists(w_path):
            with open(w_path, "r") as f:
                world_data = json.load(f)
                
            # Handle legacy format check if needed (but we just wrote it)
            if "seed" in world_data:
                SETTINGS.world.seed = world_data["seed"]
                chunks_data = world_data["chunks"]
            else:
                 # Legacy fallback if user has old save (unlikely in minutes)
                 chunks_data = world_data
            
            tilemap.chunks.clear()
            for c_data in chunks_data:
                cx = c_data["cx"]
                cy = c_data["cy"]
                chunk = tilemap.get_chunk(cx, cy)
                chunk.layers[0] = np.array(c_data["layer0"], dtype=np.uint16)
                chunk.layers[1] = np.array(c_data["layer1"], dtype=np.uint16)
        print("Game loaded.")
