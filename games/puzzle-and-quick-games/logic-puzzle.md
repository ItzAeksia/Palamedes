# Logic puzzle

> **Also called:** logic game, deduction puzzle, deduction game, brain teaser, logic grid puzzle, pencil puzzle, thinky game, brain game
> **You might say:** "a game like Minesweeper", "work it out from clues", "a detective puzzle where you figure out who did it", "something that makes you think, no rushing"
> **Games like this:** Minesweeper, Return of the Obra Dinn, The Case of the Golden Idol
> **Not quite this?** Number grids and picture grids with well-known rules: *Jigsaw, sudoku and nonogram*. Following a crime story by talking and searching: *Detective / mystery*. Pushing crates round a room: *Block-pushing puzzle*. Locked room with objects to use: *Escape room*.

**In one sentence:** you are given rules and clues, and you work out the one right answer by thinking, not by luck or speed.

**How hard for one person:** 2 out of 5 for a grid puzzle with hand-made levels. Making a computer create fair new puzzles is 3. A mystery with art and story is 3 or 4.

## What the player keeps doing

Read the clues → spot one certain thing → mark it → see what that rules out → get stuck → notice something new → solve it.

The fun is **the moment it suddenly makes sense.**

## What it needs

**Must have**
- A few clear rules, shown with examples
- Every puzzle solvable without guessing, with one answer
- A way to mark "yes", "no" and "not sure"
- Undo and restart
- Puzzles that start easy and add one idea at a time

**Add later**
- Hints in small steps
- A daily puzzle
- New rules that change how the old ones work

**Skip at first**
- Timers and limited lives
- An automatic puzzle maker
- A long story

## Choose where the clues live

| Kind | What the player does |
|---|---|
| Grid | Marks squares from number or symbol clues |
| Logic grid | Matches people, places and things from written clues |
| Mystery scene | Studies pictures and fills in who did what |
| Truth and lies | Works out who is telling the truth |

Ask which they mean. A grid needs rules. A mystery needs lots of writing and drawing.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| New rules | 2 or 3 |
| Hand-made puzzles | 15 |
| One easy puzzle | 1 to 3 minutes |
| Hint steps | 3: where to look, which rule, the answer |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more levels" | Each needs building and testing by someone new | Medium |
| "Endless puzzles" | A maker that checks each one has one answer and needs no guessing | Large |
| "I want hints" | Written hints are small. Hints that read the player's marks are not | Small to large |
| "I want a detective story" | Clues, pictures and writing that all agree | Large |
| "I want a timer" | Easy, but make it optional | Small |
| "Daily puzzle and scores" | Making or storing puzzles, dates and a server for scores | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is every puzzle fair?** Solve each one using only the clues. Fix any guess.
2. **Are the rules clear?** Teach by a tiny puzzle, not a wall of text.
3. **Is marking easy?** Make taps reliable and let players note doubts.
4. **Do puzzles teach something new?** Remove near-copies and reorder sharp jumps.
5. **Can a stuck player move on?** Add gentle hints and offer a choice of puzzles.
6. **Does solving feel rewarding?** Show the finished picture or story and a small sound.

## What usually goes wrong

- **Hidden guessing.** Two answers fit, or nothing can be proved. Players feel cheated.
- **Side doors.** A clue lets players skip the thinking. One Golden Idol designer, Andrejs Klavins, said the team [removed clues that let testers bypass many steps](https://www.gamedeveloper.com/road-to-igf-2023/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving).
- **Stuck on a small detail.** He also called it bad when players grasp the main mystery quickly, then stall for half an hour on a technicality.
- **The maker can't judge difficulty.** You know the answer. Watch new people and don't help.

**From a real game:** Return of the Obra Dinn asks you to work out what happened to a ship's people. It confirms answers only in small batches, usually three, [to deter guesswork](https://en.wikipedia.org/wiki/Return_of_the_Obra_Dinn).

## Art, sound and technical needs

- **Art:** symbols must differ by shape, not only colour. Text and squares must be big enough for a phone.
- **Sound:** soft taps and a satisfying solved chime.
- **Technical:** store puzzles as data (a list you can edit). Write a solver (code that tries the rules) to check every puzzle has one answer. It may still not tell you whether a person could reason it out.

## The smallest version worth making

One rule set, fifteen hand-made puzzles from easy to medium, marking, undo, restart and saving.

## Mixes well with

Detective / mystery, Escape room, Visual novel, Point-and-click adventure, Educational game

## Copy and paste this

> Help me make a logic puzzle game for [phone/computer/browser]. Start with one small grid and simple rules, marking, undo and restart. Every puzzle must have one answer and need no guessing, so write a checker for this. Keep puzzles in an editable list. Give me a plan and one example puzzle first.

## Sources

- [Logic puzzle, Wikipedia](https://en.wikipedia.org/wiki/Logic_puzzle)
- [The Case of the Golden Idol, Game Developer](https://www.gamedeveloper.com/road-to-igf-2023/-the-case-of-the-golden-idol-i-used-frequent-testing-to-improve-its-mystery-solving)
- [Return of the Obra Dinn, Wikipedia](https://en.wikipedia.org/wiki/Return_of_the_Obra_Dinn)
