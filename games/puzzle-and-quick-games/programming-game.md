# Programming game

> **Also called:** coding game, programming puzzle game, Zachlike, automation puzzle, learn to code game, code battle game, bot programming game
> **You might say:** "a game like Human Resource Machine", "give a robot instructions and watch it go", "a puzzle where you write code", "teach coding without it feeling like school"
> **Games like this:** Human Resource Machine, SpaceChem, TIS-100
> **Not quite this?** Building machines that make goods on a big map: *Factory / automation*. Puzzles with no instructions to write: *Logic puzzle*. Teaching any school subject: *Educational game*. Choosing units that then fight by themselves: *Auto-battler*.

**In one sentence:** instead of controlling the character yourself, you write instructions, run them and see whether they do the job.

**How hard for one person:** 3 out of 5. A robot following simple commands takes weeks. A good editor, clear errors and many levels take months. Player contests online add more.

## What the player keeps doing

Read the task → build a list of instructions → press run → watch → spot where it goes wrong → change it → solve it → try to make it shorter or faster.

The fun is **watching your own plan finally work.**

## What it needs

**Must have**
- A small set of commands, such as move, turn, pick up and repeat
- Run, stop, slow down and step (one instruction at a time)
- The current instruction lit up while it runs
- Errors in plain words
- Levels that add one idea at a time

**Add later**
- Decisions ("if") and reusable groups of commands
- Scores for shortest and fastest answers
- Sharing solutions

**Skip at first**
- A real programming language
- A level editor
- Online contests

## Blocks or typing?

| Way | Good for | Harder part |
|---|---|---|
| Drag command blocks | Beginners and phones | Long programs get crowded |
| Type a tiny made-up language | A puzzle feel | Reading what was typed and reporting mistakes |
| Type a real language | People learning to code | Running it safely |

The makers of Human Resource Machine [used drag and drop and an office setting](https://gamedeveloper.com/design/why-a-i-world-of-goo-i-dev-made-a-puzzle-game-about-programming-humans), and wanted it to suit people who find programming scary.

## Starting numbers

| Thing | Start with |
|---|---|
| Commands in level one | 2 or 3 |
| Commands in the first version | 6 to 8 |
| Levels | 12 |
| Stop a runaway program after | 1,000 steps |

These are guesses to test.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more levels" | Each needs designing, testing with several inputs and checking it can be solved | Medium |
| "I want loops and ifs" | New commands, a clearer editor and new levels to teach them | Medium |
| "I want real code" | Running strangers' or beginners' code safely | Large |
| "I want to compare scores" | Small for personal bests. Online needs a server and cheat checks | Small to large |
| "I want robot battles" | Fair turns, replays and a way to send in programs | Large |
| "I want it for kids" | Picture blocks, little reading and care with accounts and data | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can players see why it failed?** Light up the failing step and show what it held.
2. **Is editing easy?** Add drag to reorder, undo, copy and saving.
3. **Is the start gentle?** Introduce one command in each early level.
4. **Is watching pleasant?** Add speed controls, smooth movement and sounds.
5. **Is there more than one good answer?** Give room to be clever.
6. **Why solve it again?** Show how short and fast their answer was.

## What usually goes wrong

- **A tutorial that explains too much.** Let players try each idea straight away.
- **A steep climb.** Keep optional hard puzzles off the main path.
- **Answers that only fit the example.** Test each program on several inputs.
- **Dangerous code.** `eval` (running typed text as real code) can reach your game's page, and an [endless loop can freeze the tab or server](https://dev.to/playfulprogramming/running-untrusted-javascript-code-3mi3). Running your own small command list is safer.

**From a real game:** SpaceChem's lead designer, Zach Barth, wrote that [only 2 percent of players reached the end](https://gamedeveloper.com/design/postmortem-zachtronics-industries-i-spacechem-i-). He also said they had failed to make the game start simply enough.

## Art, sound and technical needs

- **Art:** clear icons for commands, a readable board and space for the program beside it.
- **Sound:** a step, a mistake and a success. Keep them quiet at high speed.
- **Technical:** keep the program as a list, and the board rules separate from the pictures. Then you can test every level without watching it.

## The smallest version worth making

One robot on a small grid, four commands, run and step buttons, a step limit and five levels.

## Mixes well with

Factory / automation, Logic puzzle, Educational game, Tower defence, Auto-battler

## Copy and paste this

> Help me make a programming puzzle game for [who it's for] on [computer/phone/browser]. One robot on a grid, drag-and-drop commands, run, stop and step, a step limit and five levels that each add one idea. Don't run typed text as real code. Keep levels in a data file and test that each can be solved.

## Sources

- [Programming game, Wikipedia](https://en.wikipedia.org/wiki/Programming_game)
- [SpaceChem postmortem by Zach Barth, Game Developer](https://gamedeveloper.com/design/postmortem-zachtronics-industries-i-spacechem-i-)
- [Designing Human Resource Machine, Game Developer](https://gamedeveloper.com/design/why-a-i-world-of-goo-i-dev-made-a-puzzle-game-about-programming-humans)
- [Running untrusted JavaScript, DEV Community](https://dev.to/playfulprogramming/running-untrusted-javascript-code-3mi3)
