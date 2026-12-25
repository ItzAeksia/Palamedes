# Stunt and balance driving

> **Also called:** physics driving game, hill climb game, trials game, bike stunt game, stunt racing game, trials-like
> **You might say:** "a game like Hill Climb Racing", "drive over bumpy hills without tipping over", "do flips on a motorbike", "tilt it so it lands on both wheels"
> **Games like this:** Hill Climb Racing, Trials, Bike Race
> **Not quite this?** Racing others round a track, with easy handling: *Arcade racing*. Running and jumping on foot: *2D platformer*. Built to make you fail and laugh: *Rage game*. Tricks on a board for points: *Skateboarding and extreme sports*.

**In one sentence:** you drive or ride over awkward ground, usually seen from the side, balancing so you don't crash, and often doing flips.

**Physics** here means the rules that make things fall, bounce and tip.

**How hard for one person:** 2 out of 5 for a small 2D one, using a ready-made physics system. 3D, or live online racing, pushes it to 3 or 4.

## What the player keeps doing

Speed up → tip forward or back → clear a bump or jump → land or crash → try again → reach further or finish faster.

The fun is **only just saving it.**

## What it needs

**Must have**
- One vehicle that feels weighty but obeys
- Two to four large controls
- Bumps, slopes and jumps
- A clear crash rule, such as the rider's head hitting the ground
- Instant restart
- A score: distance, time or number of crashes

**Add later**
- Flips that earn points or coins
- Upgrades and new vehicles
- Ghosts (a see-through replay of an earlier run)

**Skip at first**
- Many vehicles
- A track editor
- Live online racing

## Make balancing feel good

| Problem | What to ask for |
|---|---|
| It flips over all the time | A lower centre of weight and gentler power |
| It feels like a balloon | Stronger gravity and less hang time |
| I can't steer in the air | Stronger tipping while airborne |
| Fair landings still crash | A little forgiveness in the landing angle |
| It gets stuck on tiny bumps | Smooth the ground and check the wheels |

Change one number at a time, on one test track with a flat part, a hill and a jump.

**From a real game:** Hill Climb Racing has only [an accelerator and a brake](https://en.wikipedia.org/wiki/Hill_Climb_Racing). In mid-air the same two controls turn the vehicle, so the player can set the landing angle.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| First track | 20 to 40 seconds |
| Restart after a crash | Under 1 second |
| Checkpoints on a hard track | Every 5 to 10 seconds |
| Tracks in the first version | 5 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "More tracks" | Easy to draw, but each needs testing for every vehicle | Medium |
| "New vehicles" | Art, weight, power and balance for each | Medium to large |
| "Upgrades" | Better grip, engine or fuel, with coin prices | Medium |
| "I want to race friends" | Ghosts are far simpler than live racing | Medium to large |
| "Let me build tracks" | An editor, saving, sharing and checking tracks can be finished | Large |
| "Use a real bike" | Real brands and models usually need permission | Varies |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the vehicle respond the way they expect?** Tune weight, power and tipping.
2. **Is restarting instant?** Remove menus between tries.
3. **Can a beginner finish track one?** Make the first tracks gentle.
4. **Are crashes clearly their own fault?** Show the ground ahead and fix snags.
5. **Can you hear and feel it?** Engine pitch, landing thud, dust.
6. **Is there a reason to replay?** Medals, best times and ghosts.

## What usually goes wrong

- **The climb in difficulty is too steep.** Critics [faulted Trials HD for this](https://en.wikipedia.org/wiki/Trials_HD). Put harder tracks on an optional path.
- **Going back to the start every time.** It was one publication's [main complaint about Hill Climb Racing](https://en.wikipedia.org/wiki/Hill_Climb_Racing). Use checkpoints on long tracks.
- **Upgrades replace skill.** If money beats any hill, balancing stops mattering.
- **Physics changes by device.** Update the physics in equal time steps, so a faster screen doesn't change the jumps.
- **Paid fuel or waiting timers.** If you charge real money, check store rules and local law, and take special care with children.

## Art, sound and technical needs

- **Art:** a clear side view, wheels and body drawn separately, ground that stands out from scenery.
- **Sound:** an engine that rises with speed, plus landing, crash and coin sounds.
- **Technical:** use an existing 2D physics engine (ready-made code for weight and collisions). Test touch buttons with real thumbs.

## The smallest version worth making

One bike, gas, brake and tilt, three short tracks, a crash rule, instant restart and a best time.

## Mixes well with

Rage game, Arcade racing, Physics puzzle, Endless runner, Idle / clicker

## Copy and paste this

> Help me make a 2D stunt and balance driving game for [phone/computer/browser]. Start with one plain bike and one test track with a hill and a jump. Add gas, brake and tilt, a crash rule and instant restart. Put weight, power and gravity in one place so I can tune them. No menus or upgrades until the bike feels good.

## Sources

- [Hill Climb Racing, Wikipedia](https://en.wikipedia.org/wiki/Hill_Climb_Racing)
- [Trials HD, Wikipedia](https://en.wikipedia.org/wiki/Trials_HD)
- [RedLynx on the physics of fun, MCV](https://mcvuk.com/business-news/consoles/trials-and-tribulations/)
- [Trials series, TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/Trials)
