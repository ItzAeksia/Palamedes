# Match-3 and tile matching

> **Also called:** match-three, match 3, tile-matching puzzle, swap puzzle, gem matching game, tap-to-blast or collapse game, triple tile game
> **You might say:** "a game like Candy Crush", "swap the sweets to get three in a row", "clear the board by matching things"
> **Games like this:** Candy Crush Saga, Bejeweled, Royal Match
> **Not quite this?** Combining two items into a better one: *Merge game*. Pieces dropping that you must fit in: *Falling blocks*. Pairing up mahjong tiles: *Mahjong*. Firing bubbles into groups: *Bubble shooter*. Pushing blocks to solve a room: *Block-pushing puzzle*.

**In one sentence:** you find and clear groups of matching things on a board, often to meet a goal before your moves run out.

**How hard for one person:** 2 out of 5. A basic board takes days. Good special pieces, smooth animation and many fair levels take weeks or months.

## What the player keeps doing

Look at the board → spot a move → match → watch pieces clear and fall → enjoy any chain reaction → work towards the goal → next level.

The fun is **a small clever choice followed by a big satisfying mess.**

## What it needs

**Must have**
- A board that reliably finds matches, clears them and refills
- Moves that can be made quickly by touch or mouse
- A clear goal, such as clearing all the jelly in 20 moves
- A shuffle when no moves are left
- Ten or so levels that each feel a bit different

**Add later**
- Special pieces from matching four or five
- Blockers (things in the way, such as ice or crates)
- A level map and a light story or room to decorate

**Skip at first**
- Lives that make people wait
- Purchases and adverts
- Hundreds of levels

## Pick the kind of matching

| Kind | How it plays |
|---|---|
| Swap | Swap two neighbours to make a line of three |
| Tap to blast | Tap a group of the same colour |
| Draw a line | Drag through matching neighbours |
| Tray | Pick tiles into a few slots until three match |

Choose one. Each needs different rules and levels.

## Starting numbers

| Thing | Start with |
|---|---|
| Board | 8 by 8 squares |
| Piece colours | 5 |
| Moves in a level | 20 to 30 |
| A swap and clear | Well under half a second each |

These are guesses to test. Fewer colours make matches easier.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want power-ups" | Special pieces and rules for what happens when two combine | Medium |
| "I want more levels" | Each needs building, testing and tuning | Medium to large |
| "I want new obstacles" | A new rule that must work with every special piece | Medium |
| "I want battles" | Matches power attacks, as in Puzzle Quest | Large |
| "I want lives" | Timers and saving, plus annoyed players. Ask why | Small |
| "I want a house to decorate" | A second game's worth of art and story | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is it quick and responsive?** Let players act without waiting for every animation.
2. **Do matches feel juicy?** Add pops, sparkles, rising sounds and a small shake.
3. **Is the goal obvious?** Show what's left to clear and the moves remaining.
4. **Are levels different?** Change the board shape, goal or blocker.
5. **Is it fair?** Test each level many times and fix the ones that rely on luck.
6. **Is there a rest after a hard level?** Follow it with an easier one.

## What usually goes wrong

- **Bugs in chain reactions.** Pieces vanish or freeze. Test falling, refilling and combining very carefully.
- **Too much luck.** A player who played well still loses.
- **Obstacles that only block.** King, who make Candy Crush, [prefer blockers that create interesting choices](https://www.pocketgamer.biz/crafting-candy-crushs-difficulty-blockers-level-design-ai-and-the-complexity-staircase).
- **Difficulty that sells.** Sudden hard levels, waiting for lives and constant adverts put people off. If you add money, don't make levels unfair to push purchases, take care with children and check current rules, especially for random rewards.

**From a real game:** Bejeweled was [first set to run against a timer](https://en.wikipedia.org/wiki/Bejeweled_(video_game)). An untimed mode added late, to teach the game, proved so popular that it became the main one.

## Art, sound and technical needs

- **Art:** pieces must differ by shape as well as colour, for people who see colour differently.
- **Sound:** each step of a chain should sound a little higher.
- **Technical:** keep the board rules separate from the animation, so you can test rules on their own. Store levels as data.

## The smallest version worth making

One 8 by 8 board, five shapes, swapping, chains, one special piece, a move limit and five levels.

## Mixes well with

Hero collector, Turn-based RPG, Merge game, Visual novel, Life sim

## Copy and paste this

> Help me make a match-3 game for [phone/computer/browser]. Start with an 8 by 8 board, five piece types with different shapes, swapping, chain reactions and a shuffle when stuck. Keep board rules separate from animation and levels in a data file. Use simple shapes. Write tests for matching and refilling before adding special pieces.

## Sources

- [Tile-matching video game, Wikipedia](https://en.wikipedia.org/wiki/Match_3)
- [Bejeweled, Wikipedia](https://en.wikipedia.org/wiki/Bejeweled_(video_game))
- [King on difficulty and blockers, PocketGamer.biz](https://www.pocketgamer.biz/crafting-candy-crushs-difficulty-blockers-level-design-ai-and-the-complexity-staircase)
