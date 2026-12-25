# Digging and mining game

> **Also called:** mining game, digging game, dig and upgrade game, drilling game, mining platformer
> **You might say:** "a game like Motherload", "dig down, sell the gems and buy a better drill", "go deeper and deeper for treasure", "a little miner who gets stronger"
> **Games like this:** Motherload, SteamWorld Dig, Dome Keeper
> **Not quite this?** A cube world you can reshape and build in: *Block / voxel sandbox*. Mainly staying alive and crafting: *Survival crafting*. Mining that happens by itself or by tapping: *Idle / clicker*. Exploring a fixed map with new moves: *Metroidvania*.

**In one sentence:** you dig downwards, haul what you find back up, and buy upgrades that let you go deeper.

**How hard for one person:** 2 out of 5 for a small 2D one seen from the side. Randomly built mines, enemies and puzzles push it to 3.

## What the player keeps doing

Dig down → collect ore → watch your bag and fuel → get back up → sell → upgrade → go deeper.

The fun is **greed against safety:** one more gem, or turn back now?

## What it needs

**Must have**
- Digging that responds at once, with a crack, a sound and flying bits
- Blocks of different hardness and value
- A limit, such as bag space, fuel, health or a timer
- A way back to the surface
- A shop with a few upgrades you can feel
- Saving, including the holes already dug

**Add later**
- New layers with their own dangers
- Lifts, ladders or teleports
- Enemies, puzzles or a base to defend
- A new mine each run

**Skip at first**
- Building with blocks
- An endless world
- Flowing water and falling rock

## Make the trip back interesting

The way down is easy to enjoy. The way back can be boring.

| Problem | What to ask for |
|---|---|
| I get stuck in my own hole | Climbing, a wall jump, ladders or a rescue button |
| Walking back takes ages | Shortcuts that open as you go deeper |
| Why go back at all? | A small bag, and upgrades only sold at the top |
| Running out loses everything | A warning first, then lose only part |

**From a real game:** in the first playtest of SteamWorld Dig, most players dug straight down and did not bring resources back. Its lead designer, Olle Håkansson, describes how [a simple wall jump became the fix](https://gamedeveloper.com/design/game-design-deep-dive-the-digging-mechanic-in-i-steamworld-dig-i-). Players could still get stuck in open caves.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Hits to break soft dirt | 1 |
| Hits to break hard rock | 3 |
| Bag space at the start | 10 pieces |
| One trip down and back | 1 to 3 minutes |
| First upgrade affordable after | 1 or 2 trips |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want better drills" | A few levels of speed and strength, with prices | Small |
| "I want more ores" | Art, value and where each one appears | Small to medium |
| "I want a new mine every time" | The game builds the map by rules, and must never trap the player | Medium to large |
| "I want monsters" | Fighting, health and enemies that cope with a changing map | Large |
| "I want to defend a base" | It's adding *Base building*, with waves to balance | Large |
| "I want to build things down there" | It's moving towards *Block / voxel sandbox* | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does digging feel good?** Add cracks, crumbs, a small shake and a sound for each material.
2. **Is there a real choice to turn back?** Tune bag space and fuel.
3. **Is the climb quick and painless?** Add a shortcut.
4. **Can you feel each upgrade?** Make it clearly faster or stronger.
5. **Does deeper feel different?** New colours, sounds, ores and dangers.
6. **Is there a goal at the bottom?** A relic, a rescue or a mystery.

## What usually goes wrong

- **Digging is just holding a button.** Put rocks, dangers and rich patches in the way, so the route matters.
- **The same trip again and again.** One reviewer found Dome Keeper [became predictable after several runs](https://shacknews.com/article/132448/dome-keeper-review).
- **Upgrades break the balance.** One of Dome Keeper's makers said [balancing strong upgrades was a big challenge](https://gamedeveloper.com/business/how-dome-keeper-focuses-on-systems-that-feed-into-one-another).
- **Holes are forgotten.** Test saving and loading early.

## Art, sound and technical needs

- **Art:** a set of small square tiles. Ores must stand out by shape as well as colour.
- **Sound:** digging, a valuable find, a low-fuel warning and selling.
- **Technical:** store the mine as a grid, and only draw what is on screen.

## The smallest version worth making

One mine of dirt, rock and two ores, a bag limit, a way up, a shop with three upgrades and a treasure at the bottom.

## Mixes well with

2D platformer, Base building, Action roguelite, Metroidvania, Idle / clicker

## Copy and paste this

> Help me make a small 2D digging game for [phone/computer/browser]. I dig down, fill a limited bag, climb back, sell and upgrade. Use plain squares first, save the dug tiles, and make sure I can never be trapped for good. Put prices and hardness in one place so I can change them. Plan first.

## Sources

- [SteamWorld Dig's digging, by its lead designer](https://gamedeveloper.com/design/game-design-deep-dive-the-digging-mechanic-in-i-steamworld-dig-i-)
- [Dome Keeper's makers on its systems](https://gamedeveloper.com/business/how-dome-keeper-focuses-on-systems-that-feed-into-one-another)
- [Dome Keeper review, Shacknews](https://shacknews.com/article/132448/dome-keeper-review)
- [SteamWorld Dig review, Game Informer](https://gameinformer.com/games/steamworld_dig/b/pc/archive/2013/12/06/game-informer-steamworld-dig-review)
- [Super Motherload, Wikipedia](https://en.wikipedia.org/wiki/Super_Motherload)
