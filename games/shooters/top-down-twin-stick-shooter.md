# Top-down / twin-stick shooter

> **Also called:** twin-stick shooter, top-down shooter, dual-stick shooter, multidirectional shooter, overhead shooter, dual-joystick shooter
> **You might say:** "a game like Enter the Gungeon", "see it from above, run around and shoot anywhere", "one thumb moves and the other thumb shoots"
> **Games like this:** Robotron: 2084, Geometry Wars, Nuclear Throne, Enter the Gungeon
> **Not quite this?** Weapons fire by themselves: *Survivors-like*. Fly upwards through dense bullet patterns: *Bullet hell*. Run and shoot seen from the side: *Run and gun*. Random runs with growing powers: *Action roguelite*.

**In one sentence:** seen from above, you move in one direction and aim in any other while enemies close in.

**How hard for one person:** 2 out of 5 for single-screen arenas. Many levels push it to 3. Online play pushes it to 4.

"Twin-stick" means one stick moves you and the other aims. On a computer it is usually keys to move and the mouse to aim.

## What the player keeps doing

Enemies appear → move to stay safe → aim and fire → collect drops → clear the room or wave → face a nastier mix.

The thrill is **nearly being trapped, then shooting a way out**.

## What it needs

**Must have**
- Quick movement and aiming that don't fight each other
- Bright, clear shots and hit effects
- Three enemy kinds, each forcing a different response
- Warnings before enemies appear
- Health or lives, a score or goal and instant restart

**Add later**
- New weapons, a dodge roll and bosses
- Pickups and upgrades between waves
- A friend on the same device

**Skip at first**
- A large world
- Random level building
- Online play

## Controls and clear screens

| Problem | What to ask for |
|---|---|
| Touch sticks feel awkward | Let each stick start wherever the thumb lands |
| My thumbs cover the action | Keep the character and buttons clear of each other |
| Aiming on a phone is fiddly | Gentle aim help, or wider shots |
| I lose myself in the mess | A bright outline on the player and quieter backgrounds |
| Enemies appear on top of me | A flashing mark before they arrive |

On-screen sticks [give no feel under the thumb](https://gamedeveloper.com/design/virtual-dual-stick-controls-usability), so test on a real phone early.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Enemy types | 3 |
| Warning before an enemy appears | 0.5 to 1 second |
| One wave | 20 to 40 seconds |
| Hits the player can take | 3 |

**From a real game:** Robotron: 2084 has two joysticks partly because of an accident. Its co-creator Eugene Jarvis [had a hand in a cast](https://en.wikipedia.org/wiki/Robotron:_2084) after a car crash, so couldn't use a stick and button, and tried a second stick for aiming.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more guns" | Each should change how you move or aim | Medium |
| "I want a dash" | A quick burst, perhaps safe from harm for a moment | Small |
| "I want bosses" | Attack patterns, warnings and testing | Medium |
| "I want random dungeons" | Room building and rewards. This nears *Action roguelite* | Large |
| "I want co-op" | Sharing one screen is moderate. Online is hard | Medium to large |
| "I want it to auto-shoot" | Simple to add, but aiming was a main skill. It nears *Survivors-like* | Small |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do moving and aiming obey at once?** Test each control method.
2. **Can you always see yourself and danger?** Fix colours and clutter.
3. **Does shooting feel good?** Add flashes, small shoves, sounds and pops.
4. **Do enemies differ?** Try a chaser, a shooter and a charger.
5. **Is every hit avoidable?** Check where enemies appear and how fast shots travel.
6. **Is there a reason to replay?** Add score, waves or an upgrade choice.

## What usually goes wrong

- **Visual soup.** Sparks and blasts hide the bullets that hurt.
- **Running in circles.** One safe trick beats everything. Add enemies that cut the player off.
- **Unfair corners.** Arenas with traps and no way out frustrate.
- **Extra features before good shooting.** Get one gun and three enemies fun first.
- **Phone as an afterthought.** Controls shape enemy speed and screen layout.

## Art, sound and technical needs

- **Art:** simple shapes can look great. Characters need only a few directions, or one sprite that turns.
- **Sound:** shots, hits, spawn warnings and getting hurt.
- **Technical:** reuse bullets instead of making new ones each time, so it stays smooth.

## The smallest version worth making

One square room, one gun, two enemy types, waves, three lives and a score.

## Mixes well with

Action roguelite, Survivors-like, Boss rush, Bullet hell, Arcade score-chaser

## Copy and paste this

> Help me make a top-down twin-stick shooter for [computer/phone]. One arena, plain shapes, one gun and two enemy types. Make moving and aiming feel great with keys and mouse, a controller or touch. Show a warning before enemies appear, and keep the player easy to see. Add waves and a score only after I say the shooting is fun.

## Sources

- [Wikipedia: Robotron: 2084](https://en.wikipedia.org/wiki/Robotron:_2084)
- [Wikipedia: twin-stick shooter](https://en.wikipedia.org/wiki/Twin-stick_shooter)
- [Game Developer: problems with on-screen sticks](https://gamedeveloper.com/design/virtual-dual-stick-controls-usability)
- [Game Developer: seven twin-stick shooters to study](https://www.gamedeveloper.com/design/7-twin-stick-shooters-that-game-developers-should-study)
