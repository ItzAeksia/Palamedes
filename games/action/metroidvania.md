# Metroidvania

> **Also called:** search action, exploration platformer, platform adventure, Metroid-like, Castleroid, Castletroid, exploraction
> **You might say:** "a game like Hollow Knight", "one big map where new moves open new areas", "a side-scroller where you go back and unlock stuff"
> **Games like this:** Super Metroid, Castlevania: Symphony of the Night, Hollow Knight, Ori and the Blind Forest
> **Not quite this?** Separate levels in a row: *2D platformer*. Levels, gear and grinding: *Side-scrolling action RPG*. A new random map after each death: *Action roguelite*. Story and puzzles seen from above or behind: *Action-adventure*.

**In one sentence:** you explore one big connected world, and each new power you find opens places you couldn't reach before.

**How hard for one person:** 4 out of 5. Map, moves and art depend on each other. A tiny version is nearer 3.

## What the player keeps doing

Explore → find a blocked path → remember it → find a new power → go back → open a new area → beat a boss.

## What it needs

**Must have**
- Movement and jumping that feel good, because players cross the same rooms many times (see *2D platformer*)
- One connected map split into areas that look different
- Three or so new moves, each opening new paths
- An on-screen map that fills in as you explore
- Save points, and a game that remembers what has been opened

**Add later**
- Shortcuts, quick travel and secret rooms
- Optional upgrades, such as more health
- More bosses, characters and side tasks

**Skip at first**
- A huge world, random maps or piles of gear

## Locks and keys

A "lock" stops you and a "key" gets you past. This is called **ability gating**.

| Lock | Key |
|---|---|
| A ledge too high | Double jump |
| A gap too wide | Dash (a quick burst sideways) |
| A tall narrow shaft | Wall climb |
| A cracked floor | A downward slam |

Make each key useful in fights or movement too. Show the lock **before** the player has the key.

## Starting numbers

These are estimates.

| Thing | Start with |
|---|---|
| Areas | 3 |
| New moves | 3 |
| Rooms | 30 to 40 |
| Time between save points | About 5 minutes |
| First new move | Within 15 minutes |

**From a real game:** Hollow Knight's makers [told PC Gamer](https://pcgamer.com/how-to-design-a-great-metroidvania-map) that they removed a lot of the strict locks, so many powers became optional. They also cut a large planned area, partly because the game was getting too big.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want a map" | A map that records visited rooms, shows where you are and lets you place markers | Medium |
| "I want fast travel" | Stations to jump between. Simple to build, but placing them changes how the world feels | Medium |
| "I want a new power" | Animations, new locks in old areas, and checks that nothing can be skipped or broken | Large |
| "I want secrets" | A few hidden walls with small rewards | Small |
| "I want random maps" | The locks and keys must still work every time, which is hard. It moves towards *Action roguelite* | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does moving feel good?** Fix jumping, landing and attacking before the map.
2. **Do players know where they could go?** Mark blocked paths on the map and make each lock look distinct.
3. **Is going back dull?** Add shortcuts, a faster move or changes in old rooms.
4. **Does dying waste time?** Put a save point near each boss.
5. **Does each new power feel exciting?** Give it a safe room to try it, then several places to use it.
6. **Can they tell areas apart?** Give each its own colours, music, shapes and landmark.

## What usually goes wrong

- **Getting stuck for good.** A player drops into a place they lack the move to leave. Test every one-way drop.
- **Totally lost.** Some mystery is fun. Endless wandering isn't. Give hints through light, sound, characters or markers.
- **Long walks back.** Repeating the same route after every boss death annoys many players.
- **Map built before moves.** Change the jump height and ledges stop working.
- **Powers that are only keys.** They soon feel like door passes.
- **Too big to finish.** Every area needs art and testing.

## Art, sound and technical needs

- **Art:** one character with many moves, plus a set of tiles (small repeating blocks) for each area.
- **Sound:** a different mood for each area helps players know where they are. Make finding a power feel special.
- **Technical:** store the map in rooms. Save which doors, items and bosses are done. Draw the whole map on paper first, and mark which move each path needs.

## The smallest version worth making

Ten to fifteen rooms, one new move such as a double jump, three places that need it, one save point and one boss. If going back with the new move feels good, grow it.

## Mixes well with

2D platformer, Soulslike, Action roguelite

## Copy and paste this

> Help me make a small Metroidvania for [phone/computer/browser]. First make moving and jumping feel good in one plain test room. Then plan a map of about 12 rooms on paper, with one new move and three places that need it. Show me the plan and check I can never get stuck for good. Add saving and a simple map before any art.

## Sources

- [PC Gamer: how Hollow Knight's map was designed](https://pcgamer.com/how-to-design-a-great-metroidvania-map)
- [Wikiwand: Metroidvania](https://wikiwand.com/en/Metroidvania)
- [TV Tropes on the many names](https://www.tvtropes.org/pmwiki/pmwiki.php/Main/Castletroid)
- [Giant Bomb on "search action"](https://giantbomb.com/wiki/Concepts/Search_Action)
