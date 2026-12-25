# Real-time strategy

> **Also called:** RTS, real-time strategy game, base-building strategy, army-building strategy, build-and-battle strategy, classic RTS
> **You might say:** "a game like StarCraft", "like Age of Empires", "I collect stuff, build a base, make soldiers and crush the other side, without waiting for turns"
> **Games like this:** StarCraft, Age of Empires, Command & Conquer, Warcraft III
> **Not quite this?** Fighting with the troops you're given, no building: *Real-time tactics*. Taking turns: *Turn-based strategy*. Mostly building defences against waves: *Tower defence*. Controlling one hero in a team: *MOBA*.

**In one sentence:** you gather resources, build a base and command an army, while your opponent does the same at the same time.

**How hard for one person:** 4 out of 5 for a small one against the computer. Online play makes it 5, because every player's game must stay exactly in step.

## What the player keeps doing

Send workers to collect → build → train units → scout the enemy → attack or defend → spread to new resources → win or lose the map.

The fun is **making plans and changing them under pressure**.

## What it needs

**Must have**
- Selecting one or many units, and ordering them to move or attack
- Path finding (units finding their way round things)
- One or two resources, a worker and a few buildings
- Fog of war (parts of the map you can't see yet)
- A computer opponent and a clear way to win

**Add later**
- A story campaign with varied goals
- A second side that plays differently
- Upgrades, hotkeys (keyboard shortcuts) and replays

**Skip at first**
- Three or more sides
- Naval and air units
- Online play

## Make units and controls obey

| Problem | What to ask for |
|---|---|
| Units get stuck on each other | Let them pass or push politely |
| Clicking feels ignored | An instant voice, sound or marker |
| Too much fiddly clicking | Queued orders, group selection and automatic gathering |
| One unit beats everything | Each unit is strong against one thing and weak against another |

**From a real game:** in StarCraft, workers kept jamming as they carried resources, which starved players of income. One of its programmers [explains the fix](https://codeofhonor.com/blog/the-starcraft-path-finding-hack): workers ignore each other while going to collect or carrying back.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Resources | 1 or 2 |
| Unit types | 1 worker and 3 fighters |
| Building types | 4 |
| One match | 10 to 20 minutes |
| First enemy attack | After about 4 minutes on easy |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more units" | Art, orders, sounds and balance against all the others | Medium each |
| "I want another army" | Nearly a second game to design and balance | Large |
| "I want smarter enemies" | Scouting, building and attacking sensibly without cheating | Large |
| "I want to pause and give orders" | Stop the clock but accept commands | Small to medium |
| "I want it on my phone" | New touch controls, fewer units and short matches | Large |
| "I want online battles" | Keeping machines in step, matching players and stopping cheats | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do units go where told?** Fix jams and odd routes before anything else.
2. **Is selecting easy?** Drag a box, double click for all of one kind, save groups.
3. **Do players know they're under attack?** Add an alert and a mark on the minimap (the small overview map).
4. **Is there more than one good plan?** Give rushing, defending and expanding a fair chance.
5. **Is the start slow?** Begin with more workers.
6. **Do battles look clear?** Strong team colours and distinct shapes.

## What usually goes wrong

- **Only experts can play.** Fast clicking swamps everything. Offer easier speeds and automatic chores.
- **Built for online only.** A new game has few people to play against. A survey by King Art, a strategy studio, [found](https://www.pcgamer.com/games/strategy/dawn-of-war-4-developer-king-art-knows-what-you-all-really-want-overwhelmingly-its-singleplayer-content-and-the-campaign) players of its game Iron Harvest overwhelmingly wanted solo content.
- **Turtling** (hiding behind defences all game). If it always works, nobody attacks. Make resources run out, so players must spread.
- **Too many units.** The game slows and nobody can tell what's happening.

## Art, sound and technical needs

- **Art:** units are tiny, so shape and colour matter more than detail.
- **Sound:** unit replies, "under attack", building finished and battle noise.
- **Technical:** keep unit numbers in data files (simple lists outside the code). If online is planned, decide before writing the first unit, as it changes how everything updates.

## The smallest version worth making

One small map, one resource, a worker, two fighters, three buildings and a simple computer opponent.

## Mixes well with

Tower defence, Base building, MOBA, Survival crafting, City builder

## Copy and paste this

> Help me make a small real-time strategy game for [computer/phone/browser] about [idea]. Start with coloured shapes on a flat map: select units, move them round obstacles and collect one resource. Don't add fighting until movement works well. It is [for one player/online], so plan for that. Keep unit numbers in data files and give me a plan first.

## Sources

- [Real-time strategy, Wikipedia](https://en.wikipedia.org/wiki/Real-time_strategy)
- [The StarCraft path finding fix, by one of its programmers](https://codeofhonor.com/blog/the-starcraft-path-finding-hack)
- [King Art on what strategy players want, PC Gamer](https://www.pcgamer.com/games/strategy/dawn-of-war-4-developer-king-art-knows-what-you-all-really-want-overwhelmingly-its-singleplayer-content-and-the-campaign)
- [Stormgate's makers on making RTS easier to start, PC Gamer](https://pcgamer.com/games/rts/stormgate-developers-say-they-want-to-lower-the-rts-skill-floor-not-the-skill-ceiling-its-okay-to-be-a-high-skill-game)
