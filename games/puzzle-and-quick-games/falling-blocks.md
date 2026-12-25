# Falling blocks

> **Also called:** falling block puzzle, Tetris-like, Tetris clone, block stacker, stacking puzzle, falling-piece puzzle, drop puzzle
> **You might say:** "a game like Tetris", "shapes drop down and you fill the lines", "turn the pieces before they land", "it gets faster until you lose"
> **Games like this:** Tetris, Puyo Puyo, Dr. Mario
> **Not quite this?** Swapping pieces already on a board to line up three: *Match-3 and tile matching*. Joining two the same to make a bigger one: *Merge game*. Pushing boxes round a room: *Block-pushing puzzle*. A simple score game with no pieces to fit: *Arcade score-chaser*.

**In one sentence:** pieces drop from the top, and you move and turn them to clear space before the pile reaches the roof.

**How hard for one person:** 1 out of 5 for a basic one, which takes days. Controls that feel great and fresh rules take it to 2. Online battles make it 3 or 4.

## What the player keeps doing

See the falling piece and the next one → move and turn it → land it → clear a group → pile shrinks → speed rises → survive a bit longer.

The fun is **tidying up while the clock gets crueller.**

## What it needs

**Must have**
- A grid, falling pieces, moving, turning and dropping
- A clear rule for what disappears
- A preview of the next piece
- Speed that rises gradually
- Game over, score and one-button restart

**Add later**
- A shadow showing where the piece will land
- Saving a piece for later
- Chain reactions, timed modes or a versus mode

**Skip at first**
- Online battles
- Many modes
- Special pieces and power-ups

## Choose your own rule

| Idea | What clears |
|---|---|
| Full rows | A row with no gaps |
| Colour groups | Enough of one colour touching |
| Targets | Matching pieces around marked blocks |

Please don't just copy Tetris. A United States court found that [one clone copied too much of its expression](https://www.pcgamer.com/court-declares-tetris-clone-a-breach-of-copyright-big-implications-for-derivative-games/), including piece shapes, board size and colours, while the general idea could be used. Make your own shapes and look, avoid the name, and check the law where you release.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Time to fall one square at first | About 1 second |
| Grace time after landing to slide | About 0.5 seconds |
| Next pieces shown | 1 to 3 |
| Speed up | Every few clears |

## Make the controls kind

Holding a direction should move once, pause briefly, then repeat quickly. Let a piece turn near a wall by nudging it sideways. Draw pieces from a shuffled "bag" holding one of each, so nobody waits ages for the one they need. [Modern Tetris games use this idea](https://en.wikipedia.org/wiki/Tetris).

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want power-ups" | Each must be fair and work with clearing | Medium |
| "I want to hold a piece" | A spare slot and one rule to stop endless swapping | Small |
| "I want levels" | Goals such as clearing marked blocks, built and tested | Medium |
| "I want to battle a friend" | Sending junk rows. One screen is easier than online | Medium to large |
| "I want a computer opponent" | A player that judges where to put pieces | Medium |
| "I want it on my phone" | Swipes and taps tested with real thumbs | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do controls obey instantly?** Fix missed or double moves.
2. **Is landing fair?** Add the grace time and a landing shadow.
3. **Does clearing feel great?** Add a flash, a sound and bigger effects for bigger clears.
4. **Is the pace right?** Start calm and rise smoothly.
5. **Can you read the board?** Use shape or pattern as well as colour.
6. **Is there a reason to retry?** Show your best score and a goal to beat.

## What usually goes wrong

- **Mushy controls.** A wrong piece placed by the game, not the player, ends trust.
- **Unfair randomness.** Pure chance can starve a player of one shape.
- **Turning bugs.** Pieces stick in walls or overlap. Test every shape in every corner.
- **Flashing.** Big effects can hurt some people's eyes or trigger seizures. Keep them gentle and offer an off switch.

**From a real game:** Alexey Pajitnov first wrote Tetris on a computer with no graphics, so he [drew the playing field with spaces and brackets](https://en.wikipedia.org/wiki/Tetris).

## Art, sound and technical needs

- **Art:** bold squares on a dark background are enough.
- **Sound:** move, turn, land and clear, plus your own music.
- **Technical:** store the board as a grid. Time falling by the clock, not by screen speed, so fast devices don't play faster.

## The smallest version worth making

One board, a few shapes of your own, moving, turning, clearing, next piece, rising speed, score and restart.

## Mixes well with

Match-3 and tile matching, Roguelike deck-builder, Turn-based RPG, Rhythm game, Battle royale

## Copy and paste this

> Help me make a falling block puzzle for [phone/computer/browser] with my own shapes and look, not a copy of Tetris. Start with a grid, moving, turning, clearing and a next piece. Make controls responsive and draw pieces from a shuffled bag. Keep speed numbers in one place. Give me a plan first.

## Sources

- [Tetris, Wikipedia](https://en.wikipedia.org/wiki/Tetris)
- [PC Gamer on a court ruling about a Tetris clone](https://www.pcgamer.com/court-declares-tetris-clone-a-breach-of-copyright-big-implications-for-derivative-games/)
- [The Tetris design guideline, fan wiki](https://tetris.fandom.com/wiki/Guideline)
