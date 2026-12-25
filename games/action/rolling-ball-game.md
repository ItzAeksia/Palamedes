# Rolling ball game

> **Also called:** marble game, ball rolling game, marble roller, marble platformer, marble maze, tilt maze, labyrinth game, roll-up game, Katamari-like
> **You might say:** "a game like Super Monkey Ball", "roll a ball along a narrow track without falling off", "tip the floor so the marble reaches the hole", "roll over things and get bigger"
> **Games like this:** Super Monkey Ball, Marble Madness, Katamari Damacy
> **Not quite this?** A character who runs and jumps: *3D platformer*. Flippers that keep a ball in play: *Pinball*. Running that never ends: *Endless runner*. Setting something off and watching it solve the level: *Physics puzzle*.

**In one sentence:** you steer something round, which keeps its own weight and speed, to a goal or until it has gathered enough.

**How hard for one person:** 2 out of 5 with a ready-made physics engine (code that works out rolling and bumping) and simple tracks. A large rolling-up world is 4. Online races add more.

## What the player keeps doing

Look ahead → nudge the ball → slow for the tricky part → reach the goal or fall → try again.

The fun is **taming a slippery, heavy thing.**

## What it needs

**Must have**
- A ball that feels the same every time
- A camera that shows what is coming
- Slopes, edges and a clear goal
- A restart in a second or two
- A handful of short levels

**Add later**
- A timer, best times and medals
- Jumps, moving floors and boosts
- New ball looks to unlock

**Skip at first**
- Online races
- A level editor
- Huge open worlds

## Pick the kind

| Kind | How it plays | Harder part |
|---|---|---|
| Steer the ball | A stick, swipe or keys push it, as in Marble It Up | Camera and grip |
| Tip the floor | The level tilts and the ball rolls, as in Super Monkey Ball | Making tilting feel clear |
| Roll and grow | Pick up things to get bigger, as in Katamari Damacy | Objects at many sizes |
| Track run | A narrow path full of hazards, as in Going Balls | Many tracks |

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Levels | 10 |
| One level | 20 to 60 seconds |
| Narrowest early path | 3 balls wide |
| Restart | Under 2 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more levels" | Building tracks and testing that each can be finished | Medium |
| "I want to tilt my phone" | Reading the motion sensor, plus a way to set "level". Offer touch too | Small to medium |
| "I want to jump" | Easy to add, but it can let players skip parts of levels | Small to medium |
| "I want it to grow" | Items at many sizes, rules for what sticks and a camera that pulls back | Large |
| "I want to race friends" | Sharing one screen is manageable. Keeping balls in step online is hard | Medium to large |
| "I want players to make levels" | An editor, saving, sharing and checking what people upload | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the ball do what I meant?** Adjust push, grip and braking until it feels heavy but obedient.
2. **Can I see where I'm going?** Make the camera turn and pull back gently, without jerking.
3. **Is falling fair?** Widen early paths and mark drops clearly.
4. **Is trying again quick?** Restart at once, with checkpoints in long levels.
5. **Can you hear the speed?** Add a rolling sound that rises, and bumps that match the surface.
6. **Is there a reason to replay?** Show best times, shortcuts or a ghost (a replay of your last run).

## What usually goes wrong

- **The camera fights the player.** A reviewer quoted on [Wikipedia](https://en.wikipedia.org/wiki/Super_Monkey_Ball_(video_game)) said Super Monkey Ball's camera could get out of place in tight spots.
- **Too hard too soon.** Some reviewers found its later levels very tough. Put easy, wide tracks first.
- **Results that change.** Update the physics in same-sized time steps, or best times mean little.
- **Adverts between tries.** Some people reviewing [Going Balls](https://apps.apple.com/gb/app/going-balls/id1499081620) mention very frequent adverts. If you add any, keep them off quick retries.

**From a real game:** Katamari Damacy's director, Keita Takahashi, wrote that [long things such as pencils stick out of the ball](https://gamedeveloper.com/design/postmortem-the-singular-design-of-namco-s-katamari-damacy-2004-) once picked up. This made it roll awkwardly, and he felt it had not been handled well. Test odd shapes early.

## Art, sound and technical needs

- **Art:** give the ball a pattern so you can see it spin. Floors, edges and hazards need strong contrast.
- **Sound:** rolling, landing, falling and finishing matter most.
- **Technical:** use an existing engine. Check joins between pieces, where a fast ball can snag. On phones, test with real thumbs.

## The smallest version worth making

One ball, one control method, five short tracks, falling and restarting, a finish line and a timer, all in plain shapes.

## Mixes well with

3D platformer, Physics puzzle, Arcade racing, Collect-a-thon, Party minigames

## Copy and paste this

> Help me make a small rolling ball game for [phone/computer/browser] using a ready-made physics engine. The player will [steer the ball/tilt the floor/roll things up]. Start with one test room with a slope, a narrow path and a restart. Put push, grip and camera numbers in one place. Don't build levels until I say the rolling feels right.

## Sources

- [Super Monkey Ball, Wikipedia](https://en.wikipedia.org/wiki/Super_Monkey_Ball_(video_game))
- [Katamari Damacy postmortem, Game Developer](https://gamedeveloper.com/design/postmortem-the-singular-design-of-namco-s-katamari-damacy-2004-)
- [Marble It Up, PC Gamer](https://www.pcgamer.com/remember-marbles-theyre-back-in-a-genuinely-good-pc-game)
- [Going Balls on the App Store](https://apps.apple.com/gb/app/going-balls/id1499081620)
