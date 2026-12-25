# Block-placing puzzle

> **Also called:** block puzzle, block fitting puzzle, grid block puzzle, wood block puzzle, 1010-style puzzle
> **You might say:** "a game like Block Blast", "drag the shapes onto the board and fill lines", "like Tetris but nothing falls and there's no rush", "fit the pieces in until there's no room left"
> **Games like this:** Block Blast, 1010!, Woodoku
> **Not quite this?** Pieces drop from the top and you steer them as they fall: *Falling blocks*. Swapping pieces to line up three: *Match-3 and tile matching*. Joining two the same into something better: *Merge game*. Picture and number grids with one right answer: *Jigsaw, sudoku and nonogram*.

**In one sentence:** you are given a few shapes, you place them anywhere they fit on a grid, and filling a line clears it to make more room.

**How hard for one person:** 1 out of 5. A basic one takes days. Great feel, levels and fair piece choice take it to 2.

## What the player keeps doing

Look at the shapes on offer → choose one → drag it onto a free spot → clear lines → get new shapes → run out of room → try to beat the score.

Nothing moves until you move it. The fun is **planning space**, with no clock.

## What it needs

**Must have**
- A square grid and a set of shapes
- Drag and drop, with a shadow showing where the shape will go
- Full rows and columns clear
- A check for whether any remaining shape still fits
- Score, saved best score and one-tap restart

**Add later**
- Bonuses for clearing several lines at once, or turn after turn
- Levels with goals
- One undo

**Skip at first**
- Timers
- Online battles
- A shop

## Choose your rules

| Choice | Options |
|---|---|
| Board | [1010! uses 10 by 10](https://apps.apple.com/us/app/id911793120). [Woodoku uses 9 by 9](https://apps.apple.com/app/woodoku-block-puzzle-game/id1496354836) |
| What clears | Rows and columns. Woodoku also clears small squares |
| Turning shapes | Fixed is harder. Allowing turns is kinder |
| Goal | Endless high score, or levels |

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Board | 8 by 8 |
| Shapes offered at once | 3 |
| Different shapes | 12 to 20 |
| Largest shape | A 3 by 3 square, and rare |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "Let me turn the pieces" | A button or tap, and the game gets much easier | Small |
| "I want an undo" | Remember the last move. Decide how often it's allowed | Small |
| "I want levels" | Starting layouts and goals, each tested | Medium |
| "I want daily challenges" | The same shapes for everyone that day | Medium |
| "I want it to feel juicier" | More sound, movement and effects when lines clear | Medium |
| "I want to play against friends" | Scores sent online, or live matches, which are far harder | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is dragging comfortable?** Lift the shape above the finger so it isn't hidden.
2. **Is the landing spot clear?** Show a shadow and light up lines about to clear.
3. **Does clearing feel great?** Add a sweep, a sound and bigger praise for bigger clears.
4. **Are the shapes fair?** Avoid handing out three that cannot fit.
5. **Is there a target?** Show the best score and how close they are.
6. **Is it easy on the eyes?** Calm colours, clear gaps and no clutter.

## What usually goes wrong

- **Shapes that feel stacked against you.** Some [Woodoku reviewers suspect the pieces work against them](https://apps.apple.com/app/woodoku-block-puzzle-game/id1496354836). For Block Blast, a developer's [unproven claim of rigging drew millions of views](https://www.thestar.com.my/tech/tech-news/2026/10/28/is-block-blast-rigged-a-developer-decompiled-the-viral-game-to-find-out). Choose shapes honestly and say how.
- **Adverts in the way.** The same Woodoku reviews object to adverts interrupting and covering the board.
- **Misplaced pieces.** A shape that lands one square off ruins a long game.
- **Nothing to aim for.** An endless board needs a best score or goals.

**From a real game:** 1010! began as an idea pitched at its studio's weekly day for trying new things. PocketGamer.biz reported that it was [built, tested and released in just under a month](https://www.pocketgamer.biz/interview/62262/mehmet-ecevit-gram-games-1010/), with no limit on time or lives.

## Art, sound and technical needs

- **Art:** flat or wooden squares and a plain board are enough. Make your own look and name.
- **Sound:** pick up, drop, clear and game over. A rising note for repeated clears helps.
- **Technical:** store the board and each shape as grids. After every move, try each remaining shape in every spot to see if the game is over.

## The smallest version worth making

One 8 by 8 board, a dozen shapes, three on offer, drag and drop, line clearing, score, best score and restart.

## Mixes well with

Merge game, Match-3 and tile matching, Roguelike deck-builder, Cosy game, Hyper-casual

## Copy and paste this

> Help me make a block-placing puzzle for [phone/computer/browser] with my own look and name. Nothing falls: I drag three shapes onto an 8 by 8 grid and full rows and columns clear. Show a shadow where the shape will land, keep it above my finger, detect game over and save my best score. Give me a plan first.

## Sources

- [Gram Games on 1010!, PocketGamer.biz](https://www.pocketgamer.biz/interview/62262/mehmet-ecevit-gram-games-1010/)
- [1010! listing, App Store](https://apps.apple.com/us/app/id911793120)
- [Woodoku listing and reviews, App Store](https://apps.apple.com/app/woodoku-block-puzzle-game/id1496354836)
- [Why block puzzles keep earning, Deconstructor of Fun](https://deconstructoroffun.com/blog/2026/1/19/from-tetris-to-block-blast-why-block-puzzles-never-stop-printing)
- [The Block Blast rigging claim, The Star](https://www.thestar.com.my/tech/tech-news/2026/10/28/is-block-blast-rigged-a-developer-decompiled-the-viral-game-to-find-out)
