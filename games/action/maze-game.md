# Maze game

> **Also called:** maze chase game, maze video game, labyrinth game, Pac-Man-like, dot-eating game (Japan), maze shooter
> **You might say:** "a game like Pac-Man", "you eat the dots while things chase you", "find your way out of the maze", "running round corridors and not getting caught"
> **Games like this:** Pac-Man, Berzerk, 3D Monster Maze
> **Not quite this?** Exploring dungeons with monsters, loot and levels: *Dungeon crawler*. Sneaking past guards who watch and listen: *Stealth*. Hiding from a hunter in a frightening place: *Hide-and-escape horror*. Building a maze of towers to stop enemies: *Tower defence*.

**In one sentence:** you move through a maze of walls to collect things, escape chasers or find the way out.

**How hard for one person:** 1 out of 5 for one maze with simple chasers. 2 out of 5 with many levels and clever enemies. Online chasing games push it to 3.

## What the player keeps doing

Look at the paths → pick a turn → collect or explore → avoid or trick the chasers → clear the maze → get a harder one.

First ask which they mean: a **chase** maze, where the whole map is visible and danger hunts you, or a **finding** maze, where getting lost is the point.

## What it needs

**Must have**
- Turning that feels forgiving: a press just before a corner should still count
- Walls that are clear to see
- A clear goal, such as eating every dot or reaching an exit
- For chase mazes, chasers that behave differently from each other
- A quick restart

**Add later**
- A power item that turns the tables for a short while
- More mazes, moving doors and shortcuts
- Randomly built mazes

**Skip at first**
- Huge mazes
- A maze editor
- Online play

## Mazes and chasers

| Problem | What to ask for |
|---|---|
| Dead ends get me caught unfairly | Loops, so there is nearly always a way round |
| All the chasers follow in a line | Give each a different aim: one follows, one heads you off, one wanders |
| I never get a breather | Have chasers back off now and then |
| Every corridor looks the same | Colours, landmarks and a map that fills in |

**From a real game:** Pac-Man's designer Toru Iwatani recalled that the head of the company suggested making all the ghosts red, to avoid confusion. Iwatani [surveyed 50 early players](https://gamedeveloper.com/game-platforms/gdc-2011-i-pac-man-i-creator-iwatani-discusses-female-friendly-design-lessons), who all favoured different colours, and the colours stayed.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Chasers | 3 or 4 |
| Chaser speed | A little slower than the player at first |
| Time to clear one maze | 1 to 3 minutes |
| Power item time | 6 to 8 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want random mazes" | A maze builder that always leaves a way through, plus fair starting places | Medium |
| "I want smarter enemies" | Route finding (working out a path round walls) and different habits | Medium |
| "I want it in 3D, from inside the maze" | Much harder to find your way, and needs a map | Large |
| "I want power-ups" | Timed boosts, such as speed or walking through a wall | Small to medium |
| "I want to chase my friends" | One device is manageable. Online is a big job | Medium to large |
| "I want to make Pac-Man" | You can make your own maze chase, but the name and characters belong to their owner | Small |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does turning work first time?** Remember an early press and use it at the corner.
2. **Were deaths fair?** Show where chasers appear and warn before they change.
3. **Do chasers feel different?** Give each its own habit.
4. **Is there tension and then relief?** Iwatani advised [easing the difficulty now and then](https://gamedeveloper.com/game-platforms/gdc-2011-i-pac-man-i-creator-iwatani-discusses-female-friendly-design-lessons).
5. **Do mazes differ?** Change shape, colour and one rule.
6. **Is there a reason to replay?** Score, time or hidden items.

## What usually goes wrong

- **Lost and bored.** One designer told PC Gamer they nearly gave up on a game whose [maze of drains reused the same few pictures](https://www.pcgamer.com/au/unravelling-the-curious-history-of-videogame-mazes-and-labyrinths/).
- **Impossible mazes.** A random maze seals off a dot or the exit. Test every one.
- **One safe loop.** Players find a path that never fails.
- **Sticky corners.** The character stops against a wall instead of turning.
- **Too big for a phone.** Walls and dots become too small to see.

## Art, sound and technical needs

- **Art:** a few wall tiles, clear characters, and a different shape as well as colour for each chaser.
- **Sound:** collecting, danger close by, power time ending and being caught.
- **Technical:** build the maze on a grid of squares. It makes walls, turning and route finding far easier.

## The smallest version worth making

One maze on screen, dots, two chasers with different habits, three lives and a win message.

## Mixes well with

Arcade score-chaser, Stealth, Hide-and-escape horror, Logic puzzle, Dungeon crawler

## Copy and paste this

> Help me make a maze game for [phone/computer/browser]. Plain squares first, on a grid. One maze with loops, dots to collect and two chasers that behave differently. Make turning forgiving. Let me edit the maze as simple rows of text. Add more only after the chase feels fair.

## Sources

- [Wikipedia: maze game](https://en.wikipedia.org/wiki/Maze_game)
- [Game Developer: Iwatani on designing Pac-Man](https://gamedeveloper.com/game-platforms/gdc-2011-i-pac-man-i-creator-iwatani-discusses-female-friendly-design-lessons)
- [PC Gamer: the history of game mazes](https://www.pcgamer.com/au/unravelling-the-curious-history-of-videogame-mazes-and-labyrinths/)
