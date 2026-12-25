# Block / voxel sandbox

> **Also called:** voxel sandbox, block building game, Minecraft-like, Minecraft clone, mining and building game, voxel game, 2D block sandbox
> **You might say:** "a game like Minecraft", "everything is made of cubes and you can dig anywhere", "break blocks and build whatever you want"
> **Games like this:** Minecraft, Terraria, Vintage Story, VoxeLibre
> **Not quite this?** Staying alive and crafting matter more than blocks: *Survival crafting*. Building with pieces, no digging the land: *Creative / building sandbox*. Players make and share whole games: *User-made games platform*.

**In one sentence:** the world is made of blocks that you can break, collect and place, so you can reshape almost anything.

A **voxel** is a small block in a 3D grid. A **sandbox** is a game where you set your own goals.

**How hard for one person:** 4 out of 5 in 3D from scratch. A 2D version, or one built on a ready-made voxel system, is 3. Online play is 5.

## What the player keeps doing

Look around → dig and collect → craft → build something → explore further → find a new material or idea → build something bigger.

The pull is **"I made that"**.

## What it needs

**Must have**
- Breaking and placing blocks that feels exact
- A highlight showing which block you're aiming at
- A way to collect and choose blocks
- A world that saves every change
- Smooth speed on the weakest device you care about

**Add later**
- Random landscapes, caves and regions
- Crafting, animals, monsters, day and night
- Water, light and machines

**Skip at first**
- An endless world
- Flowing liquids
- Online play

## Why blocks can be slow

Drawing every side of every cube soon overwhelms a phone or computer. The usual fixes:

| Fix | Meaning |
|---|---|
| Hide buried faces | Draw only sides that can be seen |
| Chunks | Split the world into small sections and redraw only the changed one |
| Merge faces | Join flat areas of the same block into bigger shapes |
| Load nearby only | Leave far land out of memory |

A [clear explanation of the first and third](https://0fps.net/2012/06/30/meshing-in-a-minecraft-game/) is free online. You can also skip building this yourself: [Luanti](https://docs.luanti.org/about/faq/), formerly Minetest, is a free system for making block games. Check its licence.

**From a real game:** Minecraft's creeper began as a mistake. Its maker swapped the length and height while making the pig, kept the odd shape and turned it into a monster. ([Wikipedia](https://en.wikipedia.org/wiki/Creeper_(Minecraft)))

## Starting numbers

These are estimates to test, not rules.

| Thing | Start with |
|---|---|
| Kinds of block | 8 to 12 |
| Chunk size | 16 blocks each way |
| Reach | 4 to 5 blocks |
| Time to break a soft block | Under 1 second |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want an endless world" | Making and loading land as you walk | Large |
| "I want more blocks" | A picture and a few settings each | Small |
| "I want water" | Flowing rules can cause bugs and slowness | Large |
| "I want stairs and slopes" | New shapes, collisions and face hiding | Medium |
| "I want to build without monsters" | A creative mode with every block and flying | Small to medium |
| "I want to play with friends" | A server that shares every change and stops griefing (wrecking others' work) | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does it stutter?** Measure, then fix drawing and loading before adding anything.
2. **Is building precise?** Show the target block and where the new one will go.
3. **Does breaking feel good?** Add cracks, pieces and a sound for each material.
4. **Is moving comfortable?** Step up ledges, and offer camera settings to reduce sickness.
5. **Is the land interesting?** Add hills, caves and landmarks.
6. **Is there something to aim for?** Offer optional goals.

## What usually goes wrong

- **Lost worlds.** Save safely and keep a backup copy.
- **Endless before fun.** A small island is enough to prove building feels good.
- **Just a copy.** The maker of Vintage Story, called a Minecraft clone by some, [chose good ideas over difference for its own sake](https://www.vintagestory.at/forums/topic/845-the-minecraft-clone-problem/). Give yours one idea of its own, and never use another game's name or art.
- **Children online.** Shared building and chat need limits, reporting and very little personal data. Check the laws.

## Art, sound and technical needs

- **Art:** small square textures (pictures on surfaces) in one style.
- **Sound:** dig, place and step for each material.
- **Technical:** block types in data files. Save the world's seed (its starting number) plus your changes.

## The smallest version worth making

A small flat world, five blocks, break and place, a block picker and saving.

## Mixes well with

Survival crafting, Creative / building sandbox, Factory / automation, Colony sim, User-made games platform

## Copy and paste this

> Help me make a small block building game for [phone/computer/browser]. Should we use a ready-made voxel system? Explain the choice simply. Start with a flat world of chunks, breaking, placing and saving, and draw only visible faces. Test the speed on my device before adding terrain. Give me a plan first.

## Sources

- [Meshing in a Minecraft-style game, 0 FPS](https://0fps.net/2012/06/30/meshing-in-a-minecraft-game/)
- [Luanti questions and answers](https://docs.luanti.org/about/faq/)
- [How the creeper came about](https://en.wikipedia.org/wiki/Creeper_(Minecraft))
- [Vintage Story forum on the clone label](https://www.vintagestory.at/forums/topic/845-the-minecraft-clone-problem/)
