# Physics sandbox

> **Also called:** sandbox physics game, physics playground, physics toy, ragdoll sandbox, falling sand game, powder game, particle sandbox, destruction sandbox
> **You might say:** "a game like Garry's Mod", "throw stuff around and watch it break", "drop sand, water and fire and see what happens", "a ragdoll I can mess about with"
> **Games like this:** Garry's Mod, People Playground, The Powder Toy, Noita (its sand-like world, though it is also an adventure)
> **Not quite this?** Solving set puzzles with weight and motion: *Physics puzzle*. Building with blocks in a world: *Block / voxel sandbox*. Making things to look at and share, without physics at the centre: *Creative / building sandbox*. Staying alive matters most: *Survival crafting*.

**In one sentence:** you place things in a world with gravity and other rules, then play with what happens, usually with no fixed goal.

**How hard for one person:** 2 out of 5 for a flat one using a ready-made physics engine (the part that works out falling and bumping). 3D, large worlds or online play make it 4 or 5.

## What the player keeps doing

Pick a thing → place it → set it going → watch the result → laugh or wonder → change one thing → try again.

The fun is **"what happens if I...?"**

## What it needs

**Must have**
- A few things that act clearly differently
- Placing, grabbing, throwing and deleting
- Pause, slow motion and clear all
- Results that look and sound good
- A limit on how much can be on screen

**Add later**
- Joints (ropes, hinges, wheels)
- Fire, water, electricity or explosions
- Saving scenes, challenges and sharing

**Skip at first**
- 3D
- Online play
- Player-made mods
- Writing your own physics engine

## The fun is in pairs

One object is dull. Make things react to each other: fire burns wood, water puts out fire, balloons lift crates. Each new thing should do something with several old ones.

Noita's makers describe [simple rules combining into surprises](https://80.lv/articles/noita-a-game-based-on-falling-sand-simulation/), such as fire spreading through oil and water turning fire into steam.

**From a real game:** PC Gamer quotes Garry Newman, maker of Garry's Mod, on how [using the wrong values](https://www.pcgamer.com/garrys-mod-interview/) locked one bone of a ragdoll (a floppy figure) in place. It made a quick way to pose it, and he saw at once how much fun people would have with that.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Things to place | 6 to 8 |
| Loose objects at once | 100 |
| Time to first fun | Under 30 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more objects" | Small if it only has a new shape, more if it reacts in new ways | Small to medium |
| "I want water" | Flowing liquid is its own system and can be slow | Large |
| "I want everything to break" | Cutting things into pieces, then keeping the game fast | Large |
| "I want to save my creations" | Store every object, joint and setting | Medium |
| "I want to share them" | A server, checks on uploads and a way to report them | Large |
| "I want to play with friends" | Keeping the same crash matched on every screen is very hard | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does it stay smooth?** Put a cap on objects and remove ones that fall away.
2. **Is it easy to grab and place?** Fix this for both mouse and finger.
3. **Do things jitter or fly off?** Calm the physics and limit top speed.
4. **Do crashes feel good?** Add dust, sparks, screen shake and sounds.
5. **Do things react to each other?** Add one reaction before one more object.
6. **Is there a spark for ideas?** Offer example scenes and optional challenges.

## What usually goes wrong

- **Nothing to do.** Without goals, players may not know what to try. Offer small dares, such as "build the tallest tower".
- **Real physics is not always fun.** Petri Purho, one of Noita's developers, said that when they tried collapsing buildings, they [very often got just a pile of rubble](https://www.gamedeveloper.com/disciplines/road-to-the-igf-nolla-games-i-noita-i-). Keep what plays well.
- **Slowdown.** Lots of moving things can make a cheap phone crawl. Test on the real device early.
- **Violence and copying.** Ragdoll games can get gory. Decide how far to go, check age ratings, and moderate shared scenes. Characters and brands from elsewhere usually need permission.

## Art, sound and technical needs

- **Art:** simple shapes with clear materials, so wood, metal and rubber look different.
- **Sound:** thuds, clanks and splashes that change with speed.
- **Technical:** use an existing physics engine. Keep each material's weight and bounce in one list. A falling sand game works differently: a grid of tiny squares, each following rules.

## The smallest version worth making

One flat room, a box, ball, plank, rope and balloon, grab and throw, slow motion and clear all. If they want to blow things up, include one explosion that pushes things outwards.

## Mixes well with

Physics puzzle, Creative / building sandbox, Block / voxel sandbox, Vehicle and mech combat, Educational game

## Copy and paste this

> Help me make a small 2D physics sandbox for [phone/computer/browser] using a ready-made physics engine. Start with a box, ball, plank and rope that I can place, grab and throw, plus pause and clear all. Cap the number of objects and show the frame rate (pictures drawn each second) while testing. Give me a plan first.

## Sources

- [Garry's Mod interview, PC Gamer](https://www.pcgamer.com/garrys-mod-interview/)
- [Noita and falling sand, 80 Level](https://80.lv/articles/noita-a-game-based-on-falling-sand-simulation/)
- [Road to the IGF: Noita, Game Developer](https://www.gamedeveloper.com/disciplines/road-to-the-igf-nolla-games-i-noita-i-)
- [Falling-sand game, Wikipedia](https://en.wikipedia.org/wiki/Falling-sand_game)
