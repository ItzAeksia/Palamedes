# Skateboarding and extreme sports

> **Also called:** skateboarding game, skating game, skate game, snowboarding game, extreme sports game, action sports game, trick game, BMX game, surfing game, skiing game
> **You might say:** "a game like Tony Hawk", "do flips and grinds to get points", "slide down a mountain doing tricks", "that little skater you play from the side"
> **Games like this:** Tony Hawk's Pro Skater, Skate, OlliOlli, Alto's Adventure
> **Not quite this?** Running forever with no tricks to control: *Endless runner*. Jumping through levels to reach the end: *2D platformer*. Racing to finish first: *Arcade racing*.

**In one sentence:** you ride a board, bike or skis and chain tricks together for points, without falling off.

**How hard for one person:** 2 out of 5 for a side-view trick game. 4 out of 5 for a 3D skate park, because movement, camera and animation are all hard. Online adds more.

## What the player keeps doing

Build speed → jump → do a trick → land cleanly → link it to the next → bank the score → try for a higher one.

A grind means sliding along a rail or ledge. A combo is several tricks in a row without stopping.

## What it needs

**Must have**
- Movement that is fun with no goals at all
- A jump, two or three tricks and a clear landing
- Rails and ramps placed so tricks can link up
- A score that rewards variety and risk
- An instant restart

**Add later**
- Goals for each level, such as scores or hidden items
- More tricks, levels and clothes
- A level builder or shared scores

**Skip at first**
- A huge open city
- Hundreds of tricks
- Real athletes, brands and music, which normally need permission
- Online play

## Make tricks and landings feel good

| Problem | What to ask for |
|---|---|
| I just miss the rail | Pull the board gently onto rails that are very close |
| I pressed the trick slightly early | Remember the press for a moment |
| Falling feels cruel | Lose some points for a messy landing, crash only for a bad one |
| Tricks are hard to do on a phone | Use swipes, with only a few directions |

**From a real game:** the makers of OlliOlli first asked players to press the landing button perfectly. After a playtest showed people struggling, they made a poor landing cost most of the trick's points instead. They kept the strict rule as a special mode, and the team said perhaps only 10 to 20 people ever finished it. ([MCV](https://mcvuk.com/?p=23924))

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Tricks in the first version | 3 |
| Timed run | 2 minutes |
| Restart after a crash | Under 1 second |
| Combo bonus | Multiply by the number of tricks, less for repeats |
| Goals per level | 3 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more tricks" | An input, an animation and a score for each | Small each |
| "I want to walk around a city" | Far more places to build and fill | Large |
| "I want my own skater" | Colours are small. Clothes that move properly are more work | Small to large |
| "I want to build parks" | An editor, saving and checking that pieces fit | Large |
| "I want snow instead" | New feel, art and sounds, not just a new colour | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is just moving fun?** Fix speed, turning and jumping first.
2. **Can you see whether you'll land?** Show the board angle and the ground clearly.
3. **Can tricks link up?** Move rails and ramps so lines flow.
4. **Does the camera look ahead?** Show what's coming, without sudden swings.
5. **Does it sound right?** Add wheel, grind, jump and landing sounds.
6. **Is there something to chase?** Add small goals.

## What usually goes wrong

- **Animating before testing controls.** The Skate team first tried their flick controls in a text-only test, rating each movement of the stick, before wiring them to animation. ([Game Developer](https://gamedeveloper.com/console/ea-s-blackwood-text-based-prototype-perfected-i-skate-i-s-control-scheme))
- **The level shape is wrong.** Programmer Mick West said Tony Hawk moved from one long downhill run to levels you skate around. ([CoRecursive](https://corecursive.com/game-programming-with-mick-west/))
- **Getting stuck.** After Skate's early access launch (an unfinished version players can already use), its makers acknowledged bugs that blocked progress, and a grindy season pass (timed rewards that take lots of play). ([Push Square](https://www.pushsquare.com/news/2025/11/we-all-want-skate-to-be-great-skate-dev-pledges-improvements-after-early-access-launch-issues))
- **One trick wins.** Score repeats lower each time.

## Art, sound and technical needs

- **Art:** ride, jump, each trick, grind, land and fall. Side view is far easier than 3D.
- **Sound:** wheels, grinds and landings. Only use music you're allowed to.
- **Technical:** read presses often and precisely. Keep trick names and points in one list.
- **Care:** show that tricks are risky in real life, especially if children play.

## The smallest version worth making

One rider seen from the side, one short street, three tricks, rails, a combo score and a restart button.

## Mixes well with

Endless runner, 2D platformer, Arcade score-chaser, Open-world action

## Copy and paste this

> Help me make a skateboarding game for [phone/computer/browser]. Start side-on with one plain test area. Make moving and landing fun first, then add three tricks and a rail. Forgive near misses and use no real brands or people. Give me a plan and a way to test it.

## Sources

- [MCV on making OlliOlli more forgiving](https://mcvuk.com/?p=23924)
- [Game Developer on Skate's control prototype](https://gamedeveloper.com/console/ea-s-blackwood-text-based-prototype-perfected-i-skate-i-s-control-scheme)
- [CoRecursive interview with Mick West](https://corecursive.com/game-programming-with-mick-west/)
- [Push Square on Skate's early access problems](https://www.pushsquare.com/news/2025/11/we-all-want-skate-to-be-great-skate-dev-pledges-improvements-after-early-access-launch-issues)
