
import sys
import os

# Ensure src is in path if run directly
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../")))

from mc2d.engine.game import Game
from mc2d.core.config import SETTINGS
import argparse

def main():
    parser = argparse.ArgumentParser(description="Pynecraft 2D")
    parser.add_argument("--seed", type=str, help="Seed for world generation", default=None)
    args = parser.parse_args()

    if args.seed:
        # Try to convert to int if possible, else keep string (hashed later)
        try:
            SETTINGS.world.seed = int(args.seed)
        except ValueError:
            SETTINGS.world.seed = args.seed
            
    # Load Recipes
    from mc2d.bootstrap import build_app
    build_app()
            
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
