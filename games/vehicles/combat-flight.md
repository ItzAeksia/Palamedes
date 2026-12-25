# Combat flight

> **Also called:** air combat game, combat flight sim, dogfighting game, fighter jet game, flight combat game, flight shooter
> **You might say:** "a game like Ace Combat", "I want to fly a fighter jet and shoot things down", "old war planes chasing each other", "plane battles in the sky"
> **Games like this:** Ace Combat, IL-2 Sturmovik, War Thunder, Project Wingman
> **Not quite this?** Flying with no fighting: *Flight sim*. A small plane dodging waves of enemies on a flat screen: *Shoot 'em up*. Fighting in spaceships: *Space sim*. Battles in cars, tanks or robots: *Vehicle and mech combat*.

**In one sentence:** you pilot a fighting aircraft in 3D and win by getting into a good position and striking before your enemy does.

A **dogfight** is a close fight between aircraft, each trying to get behind the other.

**How hard for one person:** 3 out of 5 for a forgiving jet game with simple enemies. Detailed aircraft make it 4 or 5, and online battles make it 5.

## What the player keeps doing

Take a mission → find the enemy → turn into position → fire → dodge → finish the goal → get home or unlock a new plane.

The fun is **the chase, and feeling like an ace**.

## What it needs

**Must have**
- Turning, climbing and speeding up that feel good
- A way to keep track of enemies off screen
- A gun and one homing missile (one that steers itself)
- A way to escape enemy missiles
- Computer pilots that make mistakes

**Add later**
- Targets on the ground and sea
- More planes with clear strengths
- Wingmates (friendly pilots), radio chatter and a story

**Skip at first**
- A working cockpit
- Carrier landings
- Online battles

## Make dogfights readable

| Problem | What to ask for |
|---|---|
| I've lost the enemy | A marker, an edge-of-screen arrow and a look-at-target button |
| We just circle for ever | Reward climbing, diving and speed changes. Add clouds or hills |
| I can't hit anything | A lead marker (where to aim ahead of a moving target) |
| I died and don't know why | A missile warning with direction |
| It doesn't feel fast | Clouds, hills, streaks and engine noise that changes |

**From a real game:** for Ace Combat 7, producer Kazutoki Kono has described speaking with Japanese military pilots about clouds, and how [clouds can leave pilots flying blind](https://www.unrealengine.com/developer-interviews/ace-combat-7-soars-high-with-ue4-to-become-franchise-s-best-installment). He also says the team put fun ahead of extreme realism.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Player planes | 1 |
| Enemies at once | 3 or 4 |
| One mission | 5 to 8 minutes |
| Missile lock time | 1 to 2 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more planes" | A model, handling, weapons and balance each | Medium to large each |
| "I want more missions" | New goals, not only more enemies | Medium each |
| "I want real jets" | Makers may need to give permission for names and shapes. Invent yours | Small if invented |
| "I want to take off and land on a ship" | Precise handling, a moving deck and guides | Large |
| "I want it realistic" | Real radar and systems. This becomes a different, much bigger game | Large |
| "I want to fight my friends" | Servers, delay between players and fair hits | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is steering comfortable?** Offer simple and advanced controls, and flipped up and down.
2. **Can you follow the fight?** Improve markers, camera and warnings.
3. **Do hits feel good?** Add smoke, pieces, a flash and a radio cheer.
4. **Do enemies behave differently?** Give some a reason to run, chase or guard.
5. **Do missions vary?** Escort, defend, strike or race through a canyon.
6. **Is there a reason to care?** Named rivals, wingmates and a short story.

## What usually goes wrong

- **Empty blue sky.** Without ground or clouds, speed and direction are hard to feel.
- **Realism by accident.** Every added system is another thing to teach.
- **Missiles decide it.** In War Thunder, one player on the official forum [complained of missile spam and stale team battles](https://forum.warthunder.com/t/air-game-modes-are-horrible/79402).
- **Real wars and people.** Treat recent conflicts with care, and check age ratings.

## Art, sound and technical needs

- **Art:** planes that are recognisable as small shapes, with trails to show their path.
- **Sound:** lock tone, warnings, gunfire, engine and radio voices.
- **Technical:** keep handling and weapon numbers in one place. Keep the map small, and turn players back gently at the edge.

## The smallest version worth making

One jet, one sky over an island, a gun, a missile, a dodge move, three enemies and one mission.

## Mixes well with

Flight sim, Space sim, Arcade score-chaser, Action roguelite, Vehicle and mech combat

## Copy and paste this

> Help me make a small, forgiving air combat game for [phone/computer/browser] with invented planes. Start with a simple shape flying over flat ground and make turning feel good. Then add an enemy, markers, a gun, one missile and a way to dodge it. Keep handling numbers where I can change them. Give me a plan first.

## Sources

- [Ace Combat 7 interview, Unreal Engine](https://www.unrealengine.com/developer-interviews/ace-combat-7-soars-high-with-ue4-to-become-franchise-s-best-installment)
- [Combat flight simulation game, Wikipedia](https://en.wikipedia.org/wiki/Combat_flight_simulation_game)
- [War Thunder forum thread on air modes](https://forum.warthunder.com/t/air-game-modes-are-horrible/79402)
- [Ace Combat developers interviewed, VGC](https://www.videogameschronicle.com/features/ace-combat-8-developers-explain-why-no-other-flight-shooter-can-match-30-years-of-storytelling-depth/)
