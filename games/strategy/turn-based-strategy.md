# Turn-based strategy

> **Also called:** TBS, turn-based strategy game, turn-based war game, army strategy game, take-turns strategy
> **You might say:** "a game like Advance Wars", "take turns moving armies and capturing towns", "like chess but with tanks and factories", "I want to think as long as I like, then end my turn"
> **Games like this:** Advance Wars, Heroes of Might and Magic, The Battle for Wesnoth, Wargroove
> **Not quite this?** A small squad in one fight: *Turn-based tactics*. Building a civilisation through exploring and research: *4X*. Running a whole country's politics and war in deep detail: *Grand strategy*. No waiting for turns: *Real-time strategy*.

**In one sentence:** players take turns moving armies and managing land or money, aiming to outplan the other side.

**How hard for one person:** 4 out of 5, mostly because of the computer opponent. A two-player game on one device is nearer 3. Online adds accounts and a server.

## What the player keeps doing

Look at the map → collect income → build or recruit → move and attack → end turn → see the enemy's reply → change plan.

## What it needs

**Must have**
- A map split into squares or hexagons
- A few units that each beat some and lose to others
- Something to capture that brings money or troops
- A clear end turn button and a way to win
- An opponent, either a friend or the computer

**Add later**
- Fog of war (parts of the map you can't see)
- Leaders with powers, weather and more maps
- A campaign, meaning a chain of missions

**Skip at first**
- Diplomacy (making deals)
- Huge maps with hundreds of units
- A map editor

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Unit types | 4 |
| Map size | About 15 by 10 squares |
| Units per side | Under 10 |
| One battle | 15 to 30 minutes |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more units" | Art, and balance against every other unit | Medium |
| "I want a smarter computer" | Teaching it each rule. New rules make this harder | Large |
| "I want to undo" | Easy for a move, but it must not reveal hidden things or reroll luck | Small to medium |
| "I want it to be random" | Chance to hit or damage. Show the odds first | Small |
| "I want a campaign" | Many designed maps and a story between them | Large |
| "Play by message with friends" | Saved turns on a server, plus notices | Large |

**From a real game:** David White, creator of The Battle for Wesnoth, wrote that he added a feature only if he [knew at once how to build it](https://wiki.wesnoth.org/WesnothPhilosophy), and wanted rules the computer player could work with. He noted that it was not using some team-boosting abilities well. Check the computer can use each new rule.

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can you predict an attack?** Show move range, danger squares and likely damage.
2. **Is the computer's turn slow?** Add a fast-forward or skip.
3. **Does the computer make silly moves?** Teach it to protect weak units and take towns.
4. **Is one unit always best?** Give it a real weakness.
5. **Does the end drag?** Let a clearly beaten side surrender, or add other ways to win.
6. **Is it flat to watch?** Add movement, hit effects and sound.

## What usually goes wrong

- **The slow finish.** The winner is obvious but there are many turns left.
- **First turn advantage.** Test by swapping sides, and give the second player a small boost if needed.
- **Too much fiddling.** Designer Soren Johnson has said players will repeat a dull chore if it pays. Don't reward it.
- **Luck that feels unfair.** Missing twice in a row angers players, even when the odds were honest.
- **A computer that secretly cheats.** If it gets bonuses on hard, say so.

## Art, sound and technical needs

- **Art:** each unit and side must be clear at a glance, using shape as well as colour.
- **Sound:** selecting, marching, hitting, capturing and your turn starting.
- **Technical:** keep the rules apart from the drawing so the computer can try moves. Keep units in files you can edit. Save every turn.

Real armies and vehicle brands may need permission, and real conflicts deserve care.

## The smallest version worth making

One small map, four units, two towns to capture, two players passing one device, then a simple computer opponent.

## Mixes well with

4X, Wargame, Tactical RPG, City builder, Roguelike deck-builder

## Copy and paste this

> Help me make a turn-based strategy game for [phone/computer/browser]. Start with one grid map, three units, capturing towns and two players on one device. Show movement range and expected damage. Keep rules separate from drawing so we can add a computer opponent later. Plan first, in plain words.

## Sources

- [Turn-based strategy, Wikipedia](https://en.wikipedia.org/wiki/Turn-based_strategy)
- [Wesnoth's design thinking, by its creator](https://wiki.wesnoth.org/WesnothPhilosophy)
- [Advance Wars, Wikipedia](https://en.wikipedia.org/wiki/Advance_Wars)
- [Soren Johnson on a mistake in Civilization III](https://pcgamer.com/soren-johnson-says-civ-3s-bargaining-table-was-a-big-mistake)
