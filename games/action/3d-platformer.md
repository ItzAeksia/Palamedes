# 3D platformer

> **Also called:** 3D platform game, 3D jumping game, mascot platformer, 3D jump and run, obby (the Roblox obstacle-course kind)
> **You might say:** "a game like Super Mario Odyssey", "a cartoon animal jumping round a 3D world", "run and jump in any direction and collect things", "an obstacle course I can run through from behind"
> **Games like this:** Super Mario Odyssey, Super Mario 3D World, A Hat in Time, Crash Bandicoot
> **Not quite this?** Flat, seen from the side: *2D platformer*. The main goal is gathering heaps of items in open areas: *Collect-a-thon*. Very hard jumps with instant retries: *Precision platformer*. Fighting and puzzle tools matter more than jumping: *Action-adventure*.

**In one sentence:** you run and jump around 3D places, crossing gaps and obstacles to reach a goal or collect things.

**How hard for one person:** 3 out of 5 for a few simple courses. Large open worlds and lots of animation make it 4, and online play makes it 4 or 5.

## What the player keeps doing

Look ahead → pick a route → run and jump → land or fall → collect or reach the goal → try something trickier.

Moving should be fun **even in an empty room**.

## What it needs

**Must have**
- Running and jumping that respond at once
- A camera that follows well and can be turned
- A shadow or marker under the character, to judge where they will land
- Ground that looks clearly safe or dangerous
- Checkpoints, quick retries and a clear goal

**Add later**
- A dive, double jump or wall jump
- Moving platforms, enemies and a boss
- Secrets, collectables and a central area linking levels

**Skip at first**
- A huge open world
- Combat with many moves
- Film-like scenes

## Make 3D jumping forgiving

Judging distance on a flat screen is hard.

| Problem | What to ask for |
|---|---|
| I can't tell where I'll land | A dark round shadow directly below |
| I just missed the edge | Grab or nudge the character onto it |
| I pressed just too late | Allow a jump for a split second after leaving the edge |
| The camera shows a wall | Move it in or make the wall see-through |
| Controls turn when the camera does | Keep a held direction steady while the view changes |

**From a real game:** Shigeru Miyamoto [explained](https://gamedeveloper.com/design/how-nintendo-devs-grappled-with-making-the-first-3d-i-mario-i-game) that jumping in 3D was very difficult when making Super Mario 64. The team designed levels so a jump that was close enough would still make it.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Platform width | At least 3 times the character's width |
| Jump grace after an edge | 0.1 to 0.2 seconds |
| Gap length | Well under the longest possible jump |
| Level length | 3 to 8 minutes |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more levels" | Quick with reusable pieces, slow if each is hand-shaped | Medium to large |
| "I want new moves" | New animations, and old levels may become too easy | Medium |
| "I want an open world" | More land, goals, landmarks and speed work | Large |
| "I want enemies" | Bouncing on a simple one is modest. Real fighting is not | Medium |
| "I want to choose my character" | Same moves and size is easier. Different moves mean testing every level again | Medium to large |
| "I want to race my friends" | Online needs positions kept in step and cheat checks | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can the player see and aim the camera comfortably?** Fix this first.
2. **Does the jump land where they expect?** Add the shadow and edge help.
3. **Is running itself fun?** Tune speed, turning and stopping.
4. **Is the route clear?** Use trails of collectables and tall landmarks.
5. **Are retries quick?** Restart near the fall.
6. **Does each level surprise?** Add one new idea at a time.

## What usually goes wrong

- **A bad camera.** The makers of Yooka-Laylee [promised camera changes in an update](https://gamespot.com/articles/yooka-laylees-first-update-addresses-the-games-cam/1100-6449725/) after release, among other things players had asked for.
- **Art before movement.** The [Yooka-Laylee team advises](https://gamedeveloper.com/design/6-musts-for-a-perfect-platformer-from-the-i-yooka-laylee-i-team) making control fun with a basic test shape.
- **Big empty spaces** with long walks between anything interesting.
- **Motion sickness.** Offer camera speed and reversed controls, and avoid sudden swings.
- **Phones.** Running, turning the camera and jumping is a lot for two thumbs. Let the camera steer itself.

## Art, sound and technical needs

- **Art:** bold shapes and colours that separate platforms from scenery. 3D characters need run, jump, fall and land animations.
- **Sound:** footsteps, jumps, landings and a cheerful pickup sound.
- **Technical:** use a ready-made 3D engine (the software that runs a game). Keep movement numbers in one place.

## The smallest version worth making

One character, one jump, one small course of platforms, one moving platform, ten things to collect and a finish.

## Mixes well with

Collect-a-thon, Action-adventure, Puzzle platformer, Precision platformer, User-made games platform

## Copy and paste this

> Help me make a 3D platformer for [computer/phone/console]. Start with one grey test area, one character, a following camera, a shadow underneath and a jump with a little forgiveness. Put movement numbers in one place. Don't build levels until I say moving, jumping and the camera feel good. Tell me how to test them.

## Sources

- [Game Developer: making the first 3D Mario](https://gamedeveloper.com/design/how-nintendo-devs-grappled-with-making-the-first-3d-i-mario-i-game)
- [Game Developer: tips from the Yooka-Laylee team](https://gamedeveloper.com/design/6-musts-for-a-perfect-platformer-from-the-i-yooka-laylee-i-team)
- [GameSpot: Yooka-Laylee camera update](https://gamespot.com/articles/yooka-laylees-first-update-addresses-the-games-cam/1100-6449725/)
- [Wireframe: the rise, fall and rise of the 3D platformer](https://wireframe.raspberrypi.com/articles/the-rise-fall-and-rise-of-the-3d-platformer)
