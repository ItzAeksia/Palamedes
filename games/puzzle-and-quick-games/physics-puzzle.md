# Physics puzzle

> **Also called:** physics-based puzzle game, physics game, gravity puzzle, bridge-building puzzle, rope-cutting puzzle, demolition puzzle, draw-to-solve game
> **You might say:** "a game like Angry Birds", "knock the tower down with one shot", "build a bridge and see if it holds", "cut or draw things so the ball ends up in the right place"
> **Games like this:** Angry Birds, Cut the Rope, World of Goo
> **Not quite this?** Playing freely with no set goal: *Physics sandbox*. Pushing crates square by square: *Block-pushing puzzle*. Taking turns firing at another player: *Artillery game*. Running and jumping through rooms: *Puzzle platformer*.

**In one sentence:** you set something up or set it off, then weight, bouncing and swinging decide whether you solved the level.

**How hard for one person:** 2 out of 5 in 2D with a ready-made physics engine (code that works out falling and bumping). 3D, soft or breaking things, or your own engine make it 4.

## What the player keeps doing

Study the level → make a plan → cut, place, aim or draw → watch it play out → see why it failed → adjust → succeed.

The fun is **having an idea and watching it work, or fail in a funny way.**

## What it needs

**Must have**
- One main action, such as launching, cutting or building
- Objects that behave the same way each time, as far as possible
- A clear goal
- Instant restart
- Levels that each show one new idea

**Add later**
- New materials and gadgets
- Stars for neater or cheaper solutions
- Replays

**Skip at first**
- 3D
- Your own physics engine
- A level editor
- Online sharing

## Keep it predictable

A puzzle feels unfair if the same move gives different results. Update the physics in fixed time steps (same-sized slices of time), reset every object fully on restart, and test on slow and fast devices. Make goals a bit generous, so a solution that looks right counts.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Levels | 15 |
| Object types | 4 or 5 |
| One attempt | 5 to 30 seconds |
| Restart | Under 1 second |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more levels" | Building, then testing for short cuts and jams | Medium |
| "I want explosions" | A push outwards, effects and new ways to solve old levels | Small to medium |
| "I want ropes" or "water" | Ropes are fiddly. Flowing water is much harder | Medium to large |
| "I want three stars" | Deciding fair limits for every level | Medium |
| "I want to draw shapes" | Turning finger lines into solid objects | Medium to large |
| "I want players to make levels" | An editor, saving, sharing and moderation | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is it consistent?** Stop jitter, sinking and random-looking results.
2. **Is aiming or placing easy?** Show a guide line and let fingers be imprecise.
3. **Is retrying instant?** Keep the last attempt visible to learn from.
4. **Do results feel good?** Add crunches, wobbles, dust and a short slow-motion win.
5. **Does each level have an idea?** Remove ones solved by random tapping.
6. **Are several answers welcome?** Reward clever ones.

## What usually goes wrong

- **Solved by luck.** Players flail until something works. Limit shots or parts, gently.
- **Impossible to repeat.** A nearly right answer should be adjustable, not lost.
- **Levels that break after a tweak.** Change one weight or bounce and old solutions can fail. Settle the feel early, then recheck all levels.
- **Judging it yourself.** Efim Voinov of ZeptoLab said the Cut the Rope team [watched friends play to judge how difficulty rose](https://www.pocketgamer.biz/zeptolab-cto-efim-voinov-on-how-its-million-selling-cut-the-rope-was-inspired-by-a-yo-yo-ninja). Do the same.

**From a real game:** World of Goo grew from Tower of Goo, a prototype (rough test version) that [Kyle Gabler made in four days](https://en.wikipedia.org/wiki/World_of_Goo), for a challenge to make something with springs.

## Art, sound and technical needs

- **Art:** wood, stone and rubber should look as different as they act.
- **Sound:** thuds, creaks and snaps tell players what happened.
- **Technical:** use an existing engine. Keep levels and material settings in editable lists. Match each picture closely to its solid shape.

## The smallest version worth making

One action, three object types, eight levels, restart and saved progress, with plain shapes.

## Mixes well with

Physics sandbox, Puzzle platformer, Cosy game, Educational game, Artillery game

## Copy and paste this

> Help me make a 2D physics puzzle for [phone/computer/browser] using a ready-made physics engine. The main action is [launch/cut/build/draw]. Start with three test levels, instant restart and fixed physics steps. Use plain shapes, keep level data editable and check results match on every attempt. Give me a plan first.

## Sources

- [Cut the Rope's origins, PocketGamer.biz](https://www.pocketgamer.biz/zeptolab-cto-efim-voinov-on-how-its-million-selling-cut-the-rope-was-inspired-by-a-yo-yo-ninja)
- [World of Goo, Wikipedia](https://en.wikipedia.org/wiki/World_of_Goo)
- [Making World of Goo, Game Developer](https://www.gamedeveloper.com/design/making-world-of-goo-an-all-time-indie-darling)
