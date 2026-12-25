# Sim racing

> **Also called:** racing sim, racing simulator, simulation racing, sim racer, motorsport sim, rally sim (the off-road, timed kind), realistic car racing
> **You might say:** "a game like Gran Turismo", "realistic car racing", "I want it to drive like a real car", "something I can use a steering wheel with"
> **Games like this:** Assetto Corsa, iRacing, Gran Turismo, Richard Burns Rally
> **Not quite this?** Fast, forgiving cars built for thrills: *Arcade racing*. Cute karts and items: *Kart racing*. Driving lorries or doing road jobs, not racing: *Truck and driving sim*. Running a team rather than driving: *Sports manager*.

**In one sentence:** you race cars that behave much like real ones, and get faster by learning to control them well.

**How hard for one person:** 4 out of 5 for one car and one track with believable handling. Many cars, accurate tracks or online racing make it 5.

## What the player keeps doing

Practise a track → learn where to brake and turn → set a lap time → adjust the car → race → spot where time was lost → try again.

The fun is **getting a little better each lap**.

## What it needs

**Must have**
- A tyre that grips, slides and recovers believably
- Weight that moves when you brake, turn and speed up
- One car and one track, with accurate lap timing
- Good wheel, pedal and gamepad support
- Driving helps that can be switched on or off

**Add later**
- Computer drivers, or a ghost (a see-through replay) first
- Car setup, such as tyres, brakes and gearing
- Tyre wear, fuel, pit stops, weather and damage

**Skip at first**
- Dozens of cars
- Online racing
- Writing your own physics from nothing, if a ready-made vehicle system will do

## Make it learnable

Real is not the same as impossible. Offer helps and let players remove them:

| Problem | What to ask for |
|---|---|
| I spin as soon as I accelerate | Traction control (cuts power when wheels spin) |
| My wheels lock and I slide straight on | Anti-lock brakes |
| I don't know when to brake | A driving line on the road that changes colour |
| Changing gear is too much | Automatic gears |
| I can't feel the grip | Tyre sounds, and force feedback (the wheel pushes back) |

**From a real game:** Grand Prix Legends, a 1998 sim by Dave Kaemmer's studio, was very ambitious, but [Motor Sport magazine reports](https://www.motorsportmagazine.com/archive/article/october-2021/106/the-man-who-made-iracing-dave-kaemmers-smash-hit) it was hard to play and sold poorly. Decide early who your game is for.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Cars | 1, with modest power |
| Tracks | 1, about 1 to 2 minutes a lap |
| Motion checks | At least 100 each second |
| Computer drivers | 0 to 5 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want real cars and tracks" | Names, shapes and logos usually need permission, and accuracy needs data | Large |
| "I want more cars" | Each needs its own handling and sound, not just a new look | Large each |
| "I want damage" | Looks are one job. Changing how the car drives is another | Medium to large |
| "I want to tune my car" | Settings that truly change handling, explained simply | Medium |
| "I want rain" | Grip changes, spray, lights and computer drivers that cope | Large |
| "I want to race people online" | Servers, rules for crashes, cheat checks and delay between players | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the car respond at once and predictably?** Check controls before physics.
2. **Can the driver sense the limit?** Improve tyre sound, camera and wheel feel.
3. **Is it fine on a gamepad?** Smooth the steering, or most players will give up.
4. **Can a beginner finish a lap?** Add helps and a short lesson.
5. **Can they see where they lost time?** Show split times (times for parts of a lap).
6. **Is racing others fair?** Make computer drivers brake sensibly and leave room.

## What usually goes wrong

- **Tyres are very hard.** Kaemmer has written that [tyre behaviour depends on many changing things](https://www.iracing.com/the-sticking-points-in-modeling-tires/) and is hard to measure near the limit. Aim for believable, then test.
- **Difficulty mistaken for realism.** A car that spins for no visible reason feels broken.
- **Trying to match big studios.** The team behind Assetto Corsa has said [a small team couldn't do everything](https://www.unrealengine.com/developer-interviews/assetto-corsa-competizione-leans-into-realism-to-create-the-ultimate-racing-sim). Pick one thing to do well.

## Art, sound and technical needs

- **Art:** a clear road, braking markers and a readable dashboard.
- **Sound:** engine pitch and tyre noise carry information, not just mood.
- **Technical:** run physics at a fixed rate, separate from drawing. Keep car numbers in one place.

## The smallest version worth making

One invented car, one track, gamepad and keyboard steering, two helps, lap times and a ghost.

## Mixes well with

Arcade racing, Sports manager, Truck and driving sim

## Copy and paste this

> Help me make a small realistic racing game for [computer/phone], with [gamepad/wheel] controls. Use a ready-made vehicle system if one fits, and explain the choice simply. Start with one invented car on one track, lap timing and switchable driving helps. Put handling numbers where I can change them. Give me a plan first.

## Sources

- [Motor Sport on Dave Kaemmer and iRacing](https://www.motorsportmagazine.com/archive/article/october-2021/106/the-man-who-made-iracing-dave-kaemmers-smash-hit)
- [Dave Kaemmer on modelling tyres, iRacing](https://www.iracing.com/the-sticking-points-in-modeling-tires/)
- [Assetto Corsa Competizione interview, Unreal Engine](https://www.unrealengine.com/developer-interviews/assetto-corsa-competizione-leans-into-realism-to-create-the-ultimate-racing-sim)
- [Sim racing, Wikipedia](https://en.wikipedia.org/wiki/Sim_racing)
