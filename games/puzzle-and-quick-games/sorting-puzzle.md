# Sorting puzzle

> **Also called:** sort puzzle, colour sort, water sort, ball sort, liquid sort, tube sorting game
> **You might say:** "a game like Water Sort", "pour the colours until each bottle has only one", "move the balls between tubes to group them", "one of those tidying-up colour games from the adverts"
> **Games like this:** Water Sort Puzzle, Ball Sort Puzzle, Magic Sort, Hexa Sort
> **Not quite this?** Lining up three to make them vanish: *Match-3 and tile matching*. Joining two the same into something better: *Merge game*. Placing shapes on a grid to clear lines: *Block-placing puzzle*. Working out one answer from clues: *Logic puzzle*.

**In one sentence:** you move mixed-up things between a few containers, a little at a time, until each kind is together.

**How hard for one person:** 1 out of 5. The basic rules take days. Smooth pouring, many good levels and fair difficulty take it to 2.

## What the player keeps doing

Look at the containers → pick up from the top of one → put it somewhere allowed → free up space → get stuck or solve it → next level.

The fun is **turning a mess into order**, with just enough planning to feel clever.

## What it needs

**Must have**
- Containers that hold a fixed number
- You can only take the top item
- A clear rule for where it may go: usually an empty space or the same colour
- Undo and restart
- Levels that can all be solved

**Add later**
- A hint
- More colours, hidden items or locked containers
- A daily puzzle

**Skip at first**
- Timers and lives
- A shop
- Online competition

## Pick what gets sorted

| Kind | How it differs |
|---|---|
| Water | Same colours that touch pour together |
| Balls | One moves at a time |
| Hexagon tiles | You place stacks on a board and matching tiles move by themselves, as in Hexa Sort |
| Goods, screws or wool | The same idea with a different theme, sometimes with new rules |

Water and balls are closer than they look. Researchers showed that [a layout which can be solved with balls can also be solved with water](https://arxiv.org/abs/2202.09495), and the other way round.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Items each container holds | 4 |
| Colours in the first levels | 2 or 3 |
| Empty containers | 2 |
| Levels in the first version | 30 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want endless levels" | The game must make layouts and check each one can be solved | Medium |
| "I want hints" | The game needs a solver, a part that works out moves | Medium |
| "I want an extra tube button" | An easy way out when stuck. Decide what it costs the player | Small |
| "I want themes" | New pictures and sounds, same rules | Small |
| "Make the pouring look real" | Liquid animation that handles quick taps | Medium |
| "I want to make money with adverts" | Adverts, privacy consent and store rules to check | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is every level possible?** Test each one with a solver.
2. **Do taps respond at once?** Let players choose the next move while the last is still pouring.
3. **Can colours be told apart?** Add symbols or patterns for colour-blind players.
4. **Does difficulty rise gently?** Follow a hard level with easier ones.
5. **Does finishing feel good?** Cap each full container, with a sound and a small cheer.
6. **Is anything new coming?** Introduce one twist every so often.

## What usually goes wrong

- **Unsolvable levels.** Shuffling colours at random can create a dead end from the start.
- **Adverts for help.** Some [reviews of one Water Sort Puzzle app](https://apps.apple.com/us/app/1514542157) object to watching adverts for undos and extra tubes. One asks for a colour-blind or high-contrast option.
- **Sameness.** Hundreds of levels with nothing new feel like one level.
- **Selling the way out.** If levels are made harder so people pay for help, players notice. Take care, especially with children.

**From a real game:** one player of an app called Water Sorting Puzzle got stuck and [wrote a program that tried the possible moves](https://filipre.github.io/posts/level-74-is-impossible/). They concluded that level 74 could not be solved with its 12 flasks, but could with a 13th.

## Art, sound and technical needs

- **Art:** clear containers, strong colours and symbols. Flat shapes are enough.
- **Sound:** a pour or click, a finished-container chime and a win sound.
- **Technical:** store each container as a list, newest item on top. Keep levels in a data file, separate from the program. Make levels on your computer and check them before release.

## The smallest version worth making

Tubes of four, tap to move, undo, restart, 30 solvable levels and saved progress.

## Mixes well with

Merge game, Match-3 and tile matching, Cosy game, Hyper-casual, Idle / clicker

## Copy and paste this

> Help me make a sorting puzzle for [phone/computer/browser]. Start with tubes that hold four coloured balls, tap to move, undo and restart. Add symbols for colour-blind players. Write a solver that checks every level can be finished, then make 30 levels that get harder gently. Give me a plan first.

## Sources

- [Sorting balls and water, a research paper](https://arxiv.org/abs/2202.09495)
- [Level 74 is impossible, a player's investigation](https://filipre.github.io/posts/level-74-is-impossible/)
- [How sort puzzles became a sub-genre, Deconstructor of Fun](https://www.deconstructoroffun.com/blog/2026/2/6/sort-puzzles-how-a-new-subgenre-is-born)
- [Water Sort Puzzle listing and player reviews, App Store](https://apps.apple.com/us/app/1514542157)
