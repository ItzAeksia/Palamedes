# Block-pushing puzzle

> **Also called:** Sokoban, Sokoban-like, box-pushing puzzle, crate-pushing puzzle, push puzzle, warehouse puzzle
> **You might say:** "a game like Sokoban", "push the boxes onto the marked spots", "move blocks to open the way", "one where you can get yourself stuck if you push wrong"
> **Games like this:** Sokoban, Baba Is You, A Monster's Expedition
> **Not quite this?** Weight, gravity and bouncing solve it: *Physics puzzle*. Jumping is needed as well: *Puzzle platformer*. Finding a way out past chasing enemies: *Maze game*. Working out answers from clues: *Logic puzzle*.

**In one sentence:** you move about a grid and push things into the right places, planning ahead so you don't trap yourself.

**How hard for one person:** 1 out of 5 to build the rules, 2 with a small set of good levels. Designing many clever ones is the slow part. A level editor with online sharing makes it 3 or 4.

## What the player keeps doing

Study the room → try a push → see what changes → notice you're stuck → undo → find the trick → solve it → next room.

The fun is **finding that the obvious way is wrong and a sneaky way works.**

## What it needs

**Must have**
- Movement one square at a time
- Clear rules for pushing: in the classic game, one box, never pulling
- Walls, boxes and target spots that look different
- Unlimited undo and a restart button
- Saving which rooms are solved

**Add later**
- One new object at a time, such as ice or a switch
- A level map with more than one path
- A level editor

**Skip at first**
- Timers and move limits
- Enemies and fighting
- Hundreds of rooms
- Automatically made levels

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Room size | 6 by 6 to 9 by 9 |
| Boxes in early rooms | 1 to 3 |
| Rooms in the first version | 15 |
| One step on screen | About 0.1 to 0.2 seconds |

## Keep rooms small and sharp

A small room with one surprising idea beats a big one full of walking. After building a room, remove every wall or box that does nothing. Then try to break it: look for short cuts you didn't mean.

Alan Hazelden, a designer of A Monster's Expedition, described [building a level and then playing it to find unwanted solutions](https://www.gamedeveloper.com/game-platforms/the-relaxing-open-world-puzzle-design-of-i-a-monster-s-expedition-i-), which he compared to a game of whack-a-mole.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more levels" | Designing is quick to start and slow to do well | Medium to large |
| "I want ice and switches" | Each new rule must be checked with every old one | Medium each |
| "Let me pull boxes too" | It changes what gets stuck, so old rooms need testing again | Medium |
| "I want a level editor" | Small on your own device, large with sharing | Medium to large |
| "I want a story" | A character and short scenes between rooms | Medium |
| "I want it in 3D" | New art and camera. Keep the grid rules the same | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is undo instant?** It should step back as far as they like.
2. **Can you read the room at a glance?** Make targets visible even under a box.
3. **Do controls feel exact?** One press or swipe, one step.
4. **Does each room have an idea?** Cut rooms that are only long.
5. **Can a stuck player go elsewhere?** Offer two or three open rooms.
6. **Is solving rewarded?** Add a sound, a small change on the map and a new area.

## What usually goes wrong

- **Silent dead ends.** A box in a corner that isn't a target can't be got out. Make undo easy to find.
- **Unplanned short cuts.** Arvi Teikari, who made Baba Is You, said [unintended solutions were easy to overlook](https://www.gamedeveloper.com/disciplines/road-to-the-igf-hempuli-oy-s-i-baba-is-you-i-) and that testers helped.
- **Too hard too soon.** Your own rooms always feel easy to you. Watch someone new.
- **Too much walking.** Repeating a long, solved part is tiring. Shrink the room.

**From a real game:** Hiroyuki Imabayashi [made the original Sokoban as a hobby](https://en.wikipedia.org/wiki/Sokoban), with plain text for graphics and only five levels.

## Art, sound and technical needs

- **Art:** top-down squares are enough. A box on a target must look clearly different.
- **Sound:** a step, a heavy push and a happy note when a box lands.
- **Technical:** store each room as rows of letters you can edit. Keep a history of moves for undo. Copying another game's levels needs permission, so make your own.

## The smallest version worth making

Ten rooms, walls, boxes, targets, undo, restart and saved progress, drawn with plain squares.

## Mixes well with

Puzzle platformer, Action-adventure, Logic puzzle, Programming game, Cosy game

## Copy and paste this

> Help me make a block-pushing puzzle for [phone/computer/browser]. Grid movement, one box pushed at a time, targets, unlimited undo and restart. Keep levels as text I can edit. Give me three tiny levels that each teach one thing, and test that each can be solved. Give me a plan first.

## Sources

- [Sokoban, Wikipedia](https://en.wikipedia.org/wiki/Sokoban)
- [The design of A Monster's Expedition, Game Developer](https://www.gamedeveloper.com/game-platforms/the-relaxing-open-world-puzzle-design-of-i-a-monster-s-expedition-i-)
- [The maker of Baba Is You, Game Developer](https://www.gamedeveloper.com/disciplines/road-to-the-igf-hempuli-oy-s-i-baba-is-you-i-)
