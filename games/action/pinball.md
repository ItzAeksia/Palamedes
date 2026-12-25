# Pinball

> **Also called:** video pinball, digital pinball, virtual pinball, pinball simulator, flipper (the usual name in many languages)
> **You might say:** "a game like the old Windows Space Cadet pinball", "like Pinball FX", "you flick the ball up with two paddles and it bounces off things for points"
> **Games like this:** 3D Pinball: Space Cadet, Pinball FX, Yoku's Island Express
> **Not quite this?** A bat along the bottom that knocks a ball into blocks: *Brick breaker*. Aiming and launching things to knock stuff over: *Physics puzzle*. Balls you shoot to match colours: *Bubble shooter*.

**In one sentence:** you keep a ball in play on a sloped table with two flippers, hitting targets for points.

**How hard for one person:** 3 out of 5 for one good table. A rough version takes days, but making the flippers feel right takes far longer. Copying real machines needs permission.

## What the player keeps doing

Launch the ball → watch it → flip at the right moment → hit lit targets → build up a bigger reward → lose the ball → launch the next.

The fun is **aiming at something and hitting it**, not just keeping the ball alive.

## What it needs

**Must have**
- A ball that moves believably
- Flippers that react the instant a button is pressed
- A few clear targets, bumpers and at least one ramp
- A drain (the gap at the bottom), a set number of balls and a score
- Lights and sounds that show what to shoot next

**Add later**
- Missions on the table, such as hit three targets to open a ramp
- Multiball (several balls at once)
- Nudging the table, with a tilt penalty for overdoing it
- More tables

**Skip at first**
- A 3D camera
- A table editor
- Real machines and film or brand themes

## Ball, flippers and fairness

| Problem | What to ask for |
|---|---|
| The ball passes through the flipper | Check the ball's path in many small steps, not once per picture drawn |
| Flippers feel weak or mushy | Tune flipper speed and strength, and remove input delay |
| The ball feels floaty | Steeper slope or stronger pull downwards |
| The ball drains straight away | A short "ball save" that gives it back |
| The ball gets stuck or loops | Spot it and give it a small push |

**From a real game:** Yoku's Island Express mixes pinball with exploring. Its makers [dropped scores, combos and limited balls](https://gamedeveloper.com/design/combining-pinball-with-platforming-to-build-the-levels-of-i-yoku-s-island-express-i-) to make room for larger areas and secrets. Level designer Linus Larsson said a challenge's solution could not sit several screens away, because pinball gives players less control.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Balls per game | 3 |
| Ball save after launch | 5 to 10 seconds |
| Bumpers | 3 |
| Physics checks | Several for every picture drawn |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more tables" | A whole new layout, art, sounds and rules to test | Large each |
| "I want multiball" | Several balls that collide, and rules for when it ends | Medium |
| "I want missions" | Lights, rules and clear messages about the next shot | Medium |
| "I want it to look real and 3D" | 3D art and a camera that never hides the ball | Large |
| "I want online scores" | A server to store them and checks against cheating | Medium to large |
| "I want a Star Wars table" | You need the owner's permission. Make your own theme | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do the flippers obey instantly?** Nothing matters more.
2. **Does the ball behave the same way every time you do the same thing?** Fix jumps in speed.
3. **Can players aim?** Make each flipper reach clear targets.
4. **Are drains fair?** Adjust the gap and side lanes, and add ball save.
5. **Do you know what to do next?** Light one goal at a time.
6. **Do hits feel rich?** Add sounds, flashes and a little shake.

## What usually goes wrong

- **The camera.** A tall table on a wide screen is awkward. Designer Ernest Adams [describes this shape problem](https://gamedeveloper.com/design/designer-s-notebook-the-unique-design-challenge-of-pinball-simulations).
- **Strange physics.** Adams also warns that teleporting balls or changing gravity can upset pinball fans.
- **Endless loops.** The ball bounces between two things for ever.
- **Luck only.** The ball drains where no flipper reaches.
- **Too busy.** Lights hide the ball.

## Art, sound and technical needs

- **Art:** one table seen from above, a ball that stands out and lights that are obvious.
- **Sound:** flippers, bumpers, rails, drain and jackpot.
- **Technical:** use a ready-made physics engine (code that handles bouncing), and test fast balls hard. On a phone, tap the left or right half of the screen.

## The smallest version worth making

One table that fits the screen, two flippers, a plunger, three bumpers, three targets, three balls and a score.

## Mixes well with

Metroidvania, Arcade score-chaser, Action roguelite, Brick breaker, 2D platformer

## Copy and paste this

> Help me make a pinball game for [phone/computer/browser] with one table seen from above. First get the ball and flippers feeling right with plain shapes, and make sure a fast ball never passes through them. Put slope, flipper strength and bounce in one place so I can tune them. Then add bumpers, targets and scoring.

## Sources

- [Wikipedia: pinball](https://en.wikipedia.org/wiki/Pinball)
- [Game Developer: the challenge of pinball simulations](https://gamedeveloper.com/design/designer-s-notebook-the-unique-design-challenge-of-pinball-simulations)
- [Game Developer: building Yoku's Island Express](https://gamedeveloper.com/design/combining-pinball-with-platforming-to-build-the-levels-of-i-yoku-s-island-express-i-)
- [Players reporting problems with a Pinball FX table](https://steamcommunity.com/app/2328760/discussions/0/4335355487241317267)
