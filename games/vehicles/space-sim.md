# Space sim

> **Also called:** space simulator, space simulation, space flight sim, space flight simulator, spaceflight game, rocket building game, rocket game, space program game, astronaut sim, orbital flight sim
> **You might say:** "a game like Kerbal Space Program", "build a rocket and see if it reaches the moon", "fly in space where it floats and keeps going like the real thing", "be an astronaut and dock with a space station"
> **Games like this:** Kerbal Space Program, Orbiter, SpaceEngine, Spaceflight Simulator
> **Not quite this?** Flying from star to star, buying, selling and fighting pirates: *Space trading and combat*. Aeroplanes in the air: *Flight sim*. Arcade-style waves of enemy ships: *Shoot 'em up*. Running a base full of people: *Colony sim*.

**In one sentence:** you build or fly a spacecraft where gravity and motion matter, and getting there is the challenge.

**How hard for one person:** 3 out of 5 for flying around one planet and its moon in 2D. A 3D rocket builder with parts that break is a 4 or 5.

## What the player keeps doing

Pick a goal → build or check the craft → launch → steer and time the engine burns → succeed, crash or drift off → change the design → try somewhere farther.

The fun is **working out how to get there, then managing it**.

## What it needs

**Must have**
- One planet with gravity and one craft you can steer
- A line showing where you're heading
- Pause and time warp (speeding up time on long coasts)
- Fuel that runs out
- Clear goals, such as height, orbit, landing
- Quick restart and saving

**Add later**
- A rocket builder using parts
- Moons and other planets
- Docking (joining two craft)
- Missions that earn money or new parts

**Skip at first**
- A whole solar system
- Online play

## Choose how real it is

| Level | What it means |
|---|---|
| Film-style | Ships stop when you let go. Easy, but closer to an arcade game |
| Drift | Ships keep moving until you push the other way |
| Orbit | Gravity bends your path, and you plan burns (timed engine pushes) |
| Full | Checklists, instruments and real procedures |

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| First good launch | Within 10 minutes |
| Parts in the first builder | 6 to 10 |
| Planet size | Far smaller than real, so trips are short |
| Restart after a crash | Under 3 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want to build my own rocket" | Parts that join, have weight and fuel, and behave when combined | Large |
| "I want more planets" | A new body is small. Making each worth visiting is not | Medium each |
| "I want to land on the moon" | A second gravity source, landing legs and a safe landing speed | Medium |
| "I want an autopilot" | Holding one direction is modest. Flying a whole trip is far harder | Medium to large |
| "I want to explore with friends" | Everyone's craft and time speed must stay matched over the internet | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can they tell why they failed?** Show speed, height, fuel and the predicted path.
2. **Is there an early win?** Reward a first hop before asking for orbit.
3. **Is the craft easy to control?** Add a button that holds it steady.
4. **Is the waiting dull?** Time warp, and stop it before anything important.
5. **Is there a reason to go further?** Add missions, discoveries and unlocks.
6. **Is failure fun?** Make crashes worth watching and retrying quick.

## What usually goes wrong

- **The first hour is a wall.** Players don't know what orbit means. Teach one idea per mission.
- **Too much hidden help, or too little.** Kerbal creator Felipe Falanghe [was torn about one fuel planning readout](https://www.pcgamer.com/uk/kerbal-space-program-dev-on-random-solar-systems-the-joy-of-failure-and-the-cult-of-steam), saying it might remove some of the magic.
- **Huge distances upset the maths.** Positions far from the centre can lose accuracy and make craft shake. Test this early.
- **Autopilot replaces the game.** Some players [worry it could make flying optional](https://forum.kerbalspaceprogram.com/topic/214597-grand-unified-wishlist).

**From a real game:** in Kerbal Space Program 2, planets and moons don't all pull on each other. Its creative director, Nate Simpson, [told Edge magazine](https://www.pcgamesn.com/kerbal-space-program-2/n-body-physics) that doing so made the solar system come apart and fire moons at planets.

## Art, sound and technical needs

- **Art:** planets, a few chunky parts, engine flames and a readable map screen.
- **Sound:** engine rumble, parts separating, warning beeps and near silence in space.
- **Technical:** use simple gravity from one body at a time, and predict the path by calculation. Keep part and planet numbers in one data file (a list you can edit).

## The smallest version worth making

A flat 2D view: one planet, one rocket, thrust and turning, fuel, a predicted path and one goal, which is to circle the planet.

## Mixes well with

Space trading and combat, Colony sim, Physics sandbox, Educational game

## Copy and paste this

> Help me make a small 2D space sim for [phone/computer/browser]. Start with one planet, gravity and one ship I can turn and thrust, with fuel and a line showing my path. Use plain shapes. Choose simple physics, explain it in everyday words, and add time warp. Give me a plan first, and warn me before adding a rocket builder.

## Sources

- [Wikipedia: space flight simulation game](https://en.wikipedia.org/wiki/Space_flight_simulation_game)
- [PC Gamer: a Kerbal Space Program developer interview](https://www.pcgamer.com/uk/kerbal-space-program-dev-on-random-solar-systems-the-joy-of-failure-and-the-cult-of-steam)
- [PCGamesN: why Kerbal left out many-body gravity](https://www.pcgamesn.com/kerbal-space-program-2/n-body-physics)
- [Kerbal forum: a players' wishlist](https://forum.kerbalspaceprogram.com/topic/214597-grand-unified-wishlist)
