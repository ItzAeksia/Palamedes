# Turn-based tactics

> **Also called:** TBT, tactics game, squad tactics, turn-based squad game, tactical combat game, XCOM-like, skirmish game, turn-based tactical game
> **You might say:** "a game like XCOM", "my little team takes turns shooting from behind walls", "a puzzle fight on a small board where I plan every move"
> **Games like this:** XCOM, Into the Breach, Jagged Alliance 3, Gears Tactics
> **Not quite this?** Named heroes with classes, levels and a long story: *Tactical RPG*. A whole army or nation: *Turn-based strategy*. Troops that move without waiting: *Real-time tactics*. Large historical battles with realistic rules: *Wargame*.

**In one sentence:** you command a few fighters in one battle at a time, taking turns with the enemy, and win by using your position and moves well.

**How hard for one person:** 3 out of 5 for a small set of battles. A long campaign with a home base is 4. Online play adds more work.

## What the player keeps doing

Look at the map → spot the danger → move each fighter → use an attack or tool → watch the enemy's turn → adjust the plan → finish the mission.

The fun is **escaping a tight spot**.

## What it needs

**Must have**
- A grid or a clear way to show how far each fighter can move
- Three or four fighters who do different jobs
- A clear preview of what each action will do before it is confirmed
- Enemies whose behaviour the player can learn
- A goal for each mission, plus win, lose and retry

**Add later**
- Cover, height, things that explode or break
- A home base where injuries and upgrades carry between missions
- Random maps and new mission goals

**Skip at first**
- A home base, world map or dozens of weapons

## Choose how much luck there is

Ask this early.

| Style | How it works | Risk |
|---|---|---|
| Dice | Attacks have a chance to hit | Misses can feel unfair |
| No dice | Attacks always do what the preview says | Can turn into a puzzle with one answer |
| Enemies show their plans | You see what they will do and stop it | Needs very clear pictures |

**From a real game:** in XCOM 2 the hit chance on screen is not the whole truth on the easier settings. Designer Jake Solomon said a shown [85 percent is often closer to 95](https://www.gamedeveloper.com/design/jake-solomon-explains-the-careful-use-of-randomness-in-i-xcom-2-i-), because missing several likely shots starts to feel like punishment.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Your fighters | 3 or 4 |
| Actions each per turn | 2, such as move then attack |
| Map | About 8 by 8 to 12 by 12 squares |
| Enemies at once | 3 to 6 |
| One mission | 5 to 15 minutes |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want to undo" | Easy for moving. Harder once an attack has revealed something or rolled dice | Small to medium |
| "I want more weapons" | Each needs a real reason to be picked, not only more damage | Medium |
| "I want walls to blow up" | Paths, cover, pictures and enemy thinking all change with the map | Large |
| "I want random maps" | Code that builds maps, plus checks that every one can be won | Large |
| "My soldiers should stay dead" | Saving, replacements and a way to recover after a bad mission | Medium |
| "I want to play against a friend" | Passing one device round is manageable. Online is much harder | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can the player tell what will happen?** Show reach, damage, odds and enemy danger.
2. **Is waiting short?** Speed up enemy turns and let animations be skipped.
3. **Is there more than one good move?** Add pushing, traps or cover that gets destroyed.
4. **Is creeping forward the best plan?** Add a reason to move, such as something to rescue before it is too late.
5. **Do missions differ?** Change the goal, not only the enemy count.
6. **Do actions feel strong?** Add impact, sound and a short camera move.

## What usually goes wrong

- **Slow, safe play wins.** Players inch forward and wait. Give them a reason to take risks, but be gentle with timers.
- **Unreadable screens.** Justin Ma, a maker of Into the Breach, has said the team [cut interesting weapons](https://gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-) that were too hard to get across to testers.
- **One bad turn ends a run.** Allow recovery.

## Art, sound and technical needs

- **Art:** fighters and cover must be readable at a glance. Use shapes as well as colours.
- **Sound:** select, move, hit, miss, danger and end of turn.
- **Technical:** keep the rules separate from the animations, so previews, undo and enemy thinking can all use the same rules.

## The smallest version worth making

One map, three fighters with one special move each, four enemies, one goal and a preview of every attack.

## Mixes well with

Action roguelite, Base building, Puzzle platformer, Stealth, Card battler

## Copy and paste this

> Help me make a turn-based tactics game for [phone/computer/browser] about [idea]. Start with one small grid in plain shapes, three fighters and four enemies. I want [dice rolls/no luck/enemies that show their next move]. Show what every action will do before I confirm it. Keep the rules separate from the animations. Give me a plan first and warn me what would be hard to change later.

## Sources

- [Turn-based tactics, Wikipedia](https://en.wikipedia.org/wiki/Turn-based_tactics)
- [Jake Solomon on randomness in XCOM 2, Game Developer](https://www.gamedeveloper.com/design/jake-solomon-explains-the-careful-use-of-randomness-in-i-xcom-2-i-)
- [Into the Breach and clarity, Game Developer](https://gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-)
