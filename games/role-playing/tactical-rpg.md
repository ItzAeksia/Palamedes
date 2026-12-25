# Tactical RPG

> **Also called:** strategy RPG, SRPG, simulation RPG, tactics RPG, grid-based RPG, grid tactics, tactical JRPG, TRPG (in Japan this usually means a tabletop game, so ask)
> **You might say:** "a game like Fire Emblem", "a fantasy battle on squares where my team takes turns", "like chess, but my pieces level up and have names"
> **Games like this:** Fire Emblem, Final Fantasy Tactics, Disgaea, Triangle Strategy
> **Not quite this?** Short battles where little carries over: *Turn-based tactics*. Turns without moving around a map: *Turn-based RPG*. Whole armies and territory: *Turn-based strategy*. Troops that move without waiting for turns: *Real-time tactics*.

**In one sentence:** you move a small team across a grid of squares, take turns with the enemy, and your people grow stronger between battles.

**How hard for one person:** 3 out of 5 for a few good battles. A long story with many classes is 5. Online play adds a lot.

## What the player keeps doing

Choose the team → study the map → move and attack → enemy takes its turn → win the battle → level up and change gear → see more of the story.

The fun is **putting the right person in the right place**.

## What it needs

**Must have**
- A grid, and a clear view of where each character can move and attack
- Three or four kinds of character that play differently
- A preview of damage and the chance to hit before the player commits
- Enemies that act sensibly and quickly
- Levels or gear that last between battles, and saving

**Add later**
- Height, cover and attacking from behind
- Class changes (a new job with new skills)
- Different goals, such as protect someone or reach the exit

**Skip at first**
- Huge maps with dozens of units
- A world map and side quests
- A rotating 3D camera

## Make the grid matter

If everyone just walks forward and attacks, the map is only decoration.

| Idea | What it gives the player |
|---|---|
| High ground and cover | A reason to choose a square |
| Show every square enemies can reach | Fewer "I didn't see that coming" losses |
| A goal besides "defeat everyone" | A reason to move now instead of waiting |

**From a real game:** Fire Emblem is known for characters staying dead. When Awakening offered a Casual Mode, where fallen characters return, its director Genki Yokota said he had at first been [totally against it](https://iwataasks.nintendo.com/interviews/3ds/fire-emblem/0/2). He came round, and staff who tried the game found the choice helpful. Offer both, and let players pick.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Your team | 4 |
| Enemies | 5 or 6 |
| Map | About 10 by 10 squares |
| Movement | 4 or 5 squares |
| One battle | 10 to 20 minutes |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want an undo button" | Undoing a move is simple. Rewinding whole turns means recording every action, so plan it early | Small to medium |
| "Enemy turns take forever" | A speed button and a way to skip animations | Small |
| "I want more classes" | Skills, art and balance for each, checked against all the others | Large |
| "I want characters to stay dead" | A setting, plus story scenes that cope with missing people | Medium |
| "I want smarter enemies" | Enemies that pick weak targets and use terrain. Too clever feels unfair | Medium |
| "I want to fight my friends" | One shared device is manageable. Online is much harder | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can the player see what will happen?** Show reach, damage and hit chance.
2. **Is waiting short?** Speed up movement and enemy turns.
3. **Does position matter?** Add cover, height or narrow paths.
4. **Do characters play differently?** Give each a move that nobody else has.
5. **Do battles differ?** Change the goal and map shape.
6. **Do they care about the team?** Give each a face and a few lines.

## What usually goes wrong

- **Slow battles.** Big maps mean turns spent only walking. Start the two sides close.
- **Misses that feel like cheating.** Show honest odds, or use attacks that always hit.
- **One super character.** Give weaker fighters more experience.

## Art, sound and technical needs

- **Art:** squares must be easy to read, with teams told apart by shape as well as colour. Small standing and attacking poses are enough.
- **Sound:** select, hit, miss, level up and a tune that survives long battles.
- **Technical:** store maps, classes and skills in data files (simple lists separate from the code). Build movement range first, since everything else uses it.

## The smallest version worth making

One map, four characters in three classes, five enemies, one goal, a damage preview and a win or lose screen. Add levelling once that battle is fun.

## Mixes well with

Visual novel, Action roguelite, Creature collector, Base building, Dating sim

## Copy and paste this

> Help me make a tactical RPG for [phone/computer/browser] about [idea]. Start with one 10 by 10 map in plain shapes: my four characters against five enemies, with reachable squares highlighted and damage shown before attacking. Add an undo for moves and a speed button. Give me a plan first, and tell me what would be hard to add later.

## Sources

- [Tactical role-playing game, Wikipedia](https://en.wikipedia.org/wiki/Tactical_role-playing_game)
- [Iwata Asks: Fire Emblem Awakening and Casual Mode](https://iwataasks.nintendo.com/interviews/3ds/fire-emblem/0/2)
- [Into the Breach and clarity, Game Developer](https://gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-)
- [A maker of Tactical Breach Wizards on fixing tactics frustrations, PC Gamer](https://www.pcgamer.com/tactical-breach-wizards-interview)
