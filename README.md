# 🎮 Pynecraft

> A 2D top-down survival game inspired by Minecraft Beta 1.3, built entirely in Python

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Pygame](https://img.shields.io/badge/pygame--ce-2.4+-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)

## ✨ Features

- 🌍 **Infinite Procedural Worlds** - Explore endless terrain generated with Simplex noise
- 🎲 **Seed System** - Share your world seeds with friends
- ⛏️ **Mining & Building** - Gather resources and construct anything you imagine
- 🎒 **Inventory System** - 36-slot inventory with visual hotbar
- 🔨 **Crafting** - Transform raw materials into useful items
- ❤️ **Health & Combat** - Survive against hostile mobs
- 🧟 **AI Mobs** - Zombies that hunt you down
- 💾 **Save/Load** - Persistent world with full state saving
- 🎯 **Death & Respawn** - True survival experience

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip package manager

### Installation

```bash
# Clone the repository
git clone <repo-url>
cd Pynecraft

# Install dependencies
pip install pygame-ce pydantic numpy noise

# Run the game
python src/mc2d/main.py
```

### Custom World Seeds

```bash
python src/mc2d/main.py --seed "YourSeedHere"
```

## 🎮 Controls

| Action | Key |
|--------|-----|
| Move | W, A, S, D |
| Mine Block | Left Click |
| Place Block | Right Click |
| Select Slot | 1-9 |
| Craft | E |
| Save Game | F5 |
| Load Game | F9 |
| Respawn | R |
| Quit | ESC |

## 🛠️ Crafting Recipes

| Item | Recipe |
|------|--------|
| **Planks** | 1 Wood → 4 Planks |
| **Crafting Table** | 4 Planks → 1 Table |

*Press E when you have the required materials*

## 📦 Project Structure

```
Pynecraft/
├── assets/          # Game assets (sprites, audio, fonts)
├── data/            # Game data (block registry, recipes)
├── saves/           # Save files
├── src/mc2d/        # Source code
│   ├── core/        # Core systems (config, events)
│   ├── ecs/         # Entity Component System
│   ├── engine/      # Game engine (window, renderer)
│   ├── gameplay/    # Game logic (inventory, crafting)
│   ├── mobs/        # Mob behaviors
│   ├── persistence/ # Save/load systems
│   └── world/       # World generation
└── tools/           # Development tools
```

## 🎯 Gameplay Tips

1. **Start by mining wood** - Essential for crafting
2. **Build walls for protection** - Zombies can't break blocks
3. **Watch your health** - 10 hearts = 20 HP
4. **Save frequently** - Press F5 to save your progress
5. **Use water strategically** - It blocks movement for both you and mobs

## 🔧 Technical Details

- **Engine**: Custom pygame-ce based engine
- **Architecture**: Entity Component System (ECS)
- **World Gen**: Simplex noise with biome generation
- **Rendering**: Chunk-based culling for performance
- **Save Format**: JSON with chunk compression

## 📊 Stats

- **Blocks**: 11 types
- **Mobs**: 1 hostile (Zombie)
- **World**: Infinite (chunk-based)
- **Inventory**: 36 slots
- **Health**: 20 HP (10 hearts)
- **Target FPS**: 60

## 🐛 Known Issues

- Missing textures for Plank and Crafting Table (uses fallbacks)
- No audio system implemented
- Limited mob variety

## 🚧 Roadmap

- [ ] Audio system (SFX + Music)
- [ ] More mobs (Skeleton, Creeper, passive mobs)
- [ ] Day/Night cycle
- [ ] Hunger system
- [ ] Expanded crafting
- [ ] Redstone mechanics

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 📝 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- Inspired by Minecraft Beta 1.3
- Built with pygame-ce
- Uses Simplex noise for terrain generation

---

**Made with ❤️ and Python**
