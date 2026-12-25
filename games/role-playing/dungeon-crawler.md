# Dungeon crawler

> **Also called:** dungeon crawl, dungeon RPG, DRPG, blobber, first-person party dungeon crawler, grid-based dungeon crawler, step-by-step dungeon game, maze RPG
> **You might say:** "a game like Legend of Grimrock", "explore a maze full of monsters and treasure through my character's eyes", "I move one square at a time and draw the map", "go down floors, fight, grab loot, get out alive"
> **Games like this:** Wizardry, Legend of Grimrock, Etrian Odyssey, Eye of the Beholder
> **Not quite this?** Fast fighting for loot, seen from above: *Action RPG*. Turn by turn, with death ending the whole game: *Traditional roguelike*. Story and talking matter most: *Classic computer RPG*. A short run that restarts when you die: *Action roguelite*.

**In one sentence:** you explore a maze one floor at a time, fight what lives there, take its treasure and try to get back out.

**How hard for one person:** 3 out of 5. Square-by-square movement is simple, but lots of floors, monsters and items take time to make and balance.

## What the player keeps doing

Prepare in town → go down → explore and map → fight and collect loot (treasure and gear) → decide whether to push on or turn back → return, heal and upgrade → go deeper.

The pull between **one more room** and **getting home safely** is the heart of it.

Seen through the eyes, with the whole team moving as one, it is nicknamed a "blobber". Others show one hero from above, fighting in real time. Decide which you mean.

## What it needs

**Must have**
- One floor that is interesting to explore
- A map that fills in, or a way to draw one
- Fights where your choices matter
- Loot that changes how you play
- A safe place to heal and save, and a clear cost for failing

**Add later**
- Traps, locked doors, switches and puzzles
- Shortcuts that open back to the start
- More floors, monsters, classes (jobs such as fighter or healer) and a boss

**Skip at first**
- Random floors built by the computer
- A large team
- A long story with voices

## Starting numbers

These are estimates to test, not rules.

| Thing | Start with |
|---|---|
| Team size | 1 to 4 |
| One floor | About 20 by 20 squares |
| Time to clear a floor | 10 to 20 minutes |
| Monster kinds per floor | 3 |
| Floors in the first version | 3 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want a map" | Fill it in as they walk. Letting them draw and note on it is more work | Small to medium |
| "I want random dungeons" | The computer must build floors that can always be finished | Large |
| "I want more floors" | Each needs a new idea, not just more corridors | Medium to large |
| "I want a team" | Skills, gear, screens and balance for every member | Large |
| "I want traps and puzzles" | A few kinds, reused in new ways, with clues | Medium |
| "Let me play with friends" | Turn order, shared saves and an online server | Large |

**From a real game:** Etrian Odyssey has you draw your own map on the touch screen. Its director, Kazuya Niinou, wrote that he did not like using a stylus himself, so the game lets you [put it away once the map is done](https://www.dampfkraft.com/games/etrian-odyssey-directors-diary.html). Keep your special idea, but make its tiring part optional.

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can you tell where you are?** Add the map, landmarks and different wall styles.
2. **Is there a real choice about going on?** Make healing and bag space limited.
3. **Are fights more than repeating one button?** Give monsters weak spots and tricks.
4. **Does loot feel exciting?** Fewer items that each do something noticeable.
5. **Is walking back dull?** Open a shortcut or add a way to jump home.
6. **Does it feel dark and alive?** Add footsteps, drips, distant growls and torchlight.

## What usually goes wrong

- **Every corridor looks the same.** Give each floor its own trick.
- **Too many fights.** Interruptions every few steps stop people exploring.
- **Puzzles with no clues.** Switches hidden in odd places annoy players.
- **Fights can be cheesed**, meaning beaten by one silly trick, such as circling a slow monster. Test for it.

## Art, sound and technical needs

- **Art:** one set of wall, floor and door pieces builds many rooms.
- **Sound:** footsteps, doors, monster noises and treasure carry much of the mood.
- **Technical:** store each floor as a grid of squares in a file you can edit. Save the map and opened doors. On a phone, use large turn and step buttons.

## The smallest version worth making

One town screen, one hero or a team of two, three floors, six monsters, one locked door with a key, one trap and one boss. Build it with plain walls first.

## Mixes well with

Turn-based RPG, Party-based RPG, Traditional roguelike, Creature collector, Action roguelite

## Copy and paste this

> Help me make a dungeon crawler for [phone/computer/browser], seen [through the eyes/from above], with [turn-based/real-time] fights. Start with one floor on a grid using plain walls, movement, a map that fills in and one monster. Keep floors, monsters and items in files I can edit. Show me a plan first.

## Sources

- [Dungeon crawl, Wikipedia](https://en.wikipedia.org/wiki/Dungeon_crawl)
- [Etrian Odyssey director's diary](https://www.dampfkraft.com/games/etrian-odyssey-directors-diary.html)
- [A grim reminder: an analysis of Legend of Grimrock](https://gamedeveloper.com/design/a-grim-reminder-an-analysis-of-legend-of-grimrock)
- [How Legend of Grimrock's makers rolled the dice](https://www.gamedeveloper.com/business/how-em-legend-of-grimrock-em-s-dev-rolled-the-dice-and-won)
