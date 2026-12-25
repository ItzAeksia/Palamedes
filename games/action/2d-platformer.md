# 2D platformer

> **Also called:** platform game, platformer, side-scrolling platformer, run and jump game, jump and run
> **You might say:** "a game like Mario", "jumping between platforms", "run and jump to the end of the level"
> **Games like this:** Super Mario Bros., Celeste, Rayman Legends
> **Not quite this?** Levelling up, skills and gear, like MapleStory: *Side-scrolling action RPG*. One big connected map: *Metroidvania*. Running that never stops: *Endless runner*. Solving rooms by jumping: *Puzzle platformer*.

**In one sentence:** you run and jump through levels seen from the side, trying to reach the end without falling or being hit.

**How hard for one person:** 2 out of 5. The rules are simple, but making the jump feel good takes patience.

## What the player keeps doing

See a gap or danger → judge the jump → land it or fall → try again → reach the end → face something harder.

## What it needs

**Must have**
- A jump that feels good before any levels are made
- Clear ground, danger and goal, so nobody has to guess what is safe
- Checkpoints, and a restart in about a second
- A few levels that each add one new idea

**Add later**
- Collectables, secrets and time trials
- New moves, such as a dash or wall jump
- Enemies with different jobs, then a boss

**Skip at first**
- Combat with lots of moves
- A level editor
- Online play

## Make moving and jumping feel good

Players press buttons slightly early or late, then blame the game. These fixes are nearly invisible, but they make it feel fair:

| Problem | Proper name | What to ask for |
|---|---|---|
| I pressed jump just after the edge | Coyote time | Still allow the jump for about 0.1 seconds |
| I pressed jump just before landing | Jump buffering | Remember it and jump on landing |
| I want small and big jumps | Variable jump height | Cut the jump short when the button is released |
| It feels floaty | Fall gravity | Fall 1.5 to 2.2 times faster than you rise |
| Moving feels stiff or robotic | Acceleration | Speed up and slow down over a moment, not instantly |
| I bumped a corner and lost my jump | Corner correction | Nudge the character around it |

**From a real game:** Celeste is known for being hard, yet its maker has shown how the game quietly helps the player with late jumps, early jumps and clipped corners. ([Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/))

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more levels" | Easy if each level is built from tiles. Check the ones you have are fun first | Medium |
| "I want a boss" | One enemy with a pattern to learn and safe moments to hit it | Medium |
| "I want power-ups" | A few pickups that change how you move | Small |
| "I want to level up and get gear" | It's turning into a *Side-scrolling action RPG* | Large |
| "I want to play with friends" | Two players on one device is manageable. Online is a big job | Medium to large |
| "I want players to make levels" | An editor, saving, sharing and checking levels can be finished | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do moving and jumping feel right?** Go through the table above.
2. **Is it clear where to go?** Use light, coins or arrows to lead the way.
3. **Is trying again quick?** Restart in about a second, close to where they failed.
4. **Does each level do something new?** Change one idea at a time.
5. **Can you hear it?** Add sounds for jumping, landing, collecting and getting hurt.
6. **Does it feel alive?** Add dust on landing, small squashes and moving backgrounds.

## What usually goes wrong

- **Levels are built too early.** Change the jump height later and every gap is wrong. Finish the jump first.
- **Leaps of faith.** The player jumps without seeing where they will land. Move the camera ahead or show the landing.
- **Unfair hits.** Make danger areas slightly smaller than they look.
- **Everything at once.** Teach a new idea somewhere safe, then make it risky.

## Art, sound and technical needs

- **Art:** the character needs standing, running, jumping, falling and hurt. Keep the background duller than the platforms.
- **Sound:** jump, land, collect, hurt and finish matter most.
- **Technical:** build levels from tiles. On a phone, two direction buttons and one large jump button are enough.

## The smallest version worth making

One character, one jump, three short levels, one kind of danger and a finish line. If that isn't fun with plain coloured blocks, better art won't fix it.

## Mixes well with

Metroidvania, Action roguelite, Puzzle platformer, Boss rush, Rhythm game

## Copy and paste this

> Help me make a 2D platformer for [phone/computer/browser]. Start with one plain test room and no art. Make the jump feel great first, with coyote time, jump buffering, variable height and faster falling. Put those numbers in one place so I can change them. Tell me how to test it, and don't build levels until I say the jump feels right.

## Sources

- [Celeste and forgiveness, by its maker](https://maddymakesgames.com/articles/celeste_and_forgiveness/)
- [GameSpot on how Celeste feels](https://www.gamespot.com/articles/celeste-dev-explains-how-they-made-their-game-feel/1100-6474775/)
- [Defining the platformer genre](https://kelleherbros.squarespace.com/blog/2024/3/4/defining-the-platformer-genre)
