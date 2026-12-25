# Brick breaker

> **Also called:** block breaker, Breakout clone, Breakout-style game, Arkanoid-style game, block kuzushi (Japan), bat and ball game, paddle and ball game
> **You might say:** "a game like Breakout", "like Arkanoid", "you slide a bat along the bottom and bounce a ball to smash the blocks"
> **Games like this:** Breakout, Arkanoid, Shatter
> **Not quite this?** Two flippers on a sloped table: *Pinball*. Shooting coloured bubbles to make matches: *Bubble shooter*. Moving your ship to shoot enemies that fight back: *Shoot 'em up*. Falling shapes you stack into lines: *Falling blocks*.

**In one sentence:** you move a paddle (a bat) to keep a ball bouncing until it has knocked out all the blocks.

**How hard for one person:** 1 out of 5. One of the best first games there is. Lots of power-ups, levels and effects make it 2.

## What the player keeps doing

Launch the ball → get the paddle under it → aim the bounce → break blocks → catch a falling power-up → clear the screen → next level.

The fun is **aiming**. Where the ball hits the paddle should decide where it goes.

## What it needs

**Must have**
- A paddle that follows a finger, mouse or keys without lag
- Bounces the player can steer
- Blocks that break with a satisfying pop
- Lives, a score and a win screen for each level

**Add later**
- Tough blocks and unbreakable blocks
- Power-ups, such as a wider paddle or extra balls
- A boss or moving blocks

**Skip at first**
- A level editor
- Story and shops
- Online play

## Ball and paddle

| Problem | What to ask for |
|---|---|
| I can't aim | The paddle's edges send the ball off at a wider angle |
| The ball goes side to side for ever | A smallest allowed up-and-down angle |
| It passes through things when fast | Check the path in small steps |
| The last block takes ages | A nudge towards it, or an extra ball or power after a while |

**From a real game:** Atari asked a young Steve Jobs to build a test version of Breakout, with extra pay for using fewer chips. [Jobs brought in Steve Wozniak](https://en.wikipedia.org/wiki/Breakout_(video_game)) to design it. Jobs is reported to have kept a $5,000 bonus secret from Wozniak.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Lives | 3 |
| Blocks in the first level | 30 to 60 |
| Time to clear a level | 1 to 3 minutes |
| Power-up drops | About 1 block in 8 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want power-ups" | Falling items, timers and rules for when two mix | Medium |
| "I want lots of balls" | Fun, but test that it stays smooth | Small |
| "I want more levels" | Easy if each level is a simple grid you can type out | Small to medium |
| "I want a boss" | A big target with a pattern and safe moments | Medium |
| "I want upgrades between levels" | Saving, choices and fresh balance. It drifts towards an *Action roguelite* | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the paddle obey instantly?**
2. **Can you aim on purpose?** Make the bounce depend on where it lands.
3. **Is the end of a level slow?** Help finish the last few blocks.
4. **Do breaks feel good?** Add pieces flying, rising notes and a little shake.
5. **Does each level differ?** Change the shape and bring in one new block.
6. **Is there a risk worth taking?** Add a power-up that is awkward to catch.

## What usually goes wrong

- **Waiting.** The player only touches the ball now and then. Shatter lets players [push and pull the ball](https://gamedeveloper.com/design/shatter-solved-the-breakout-problem-please-don-t-keep-making-the-same-mistake-), which one writer praised for fixing this.
- **Ball too fast to see.** Set a top speed.
- **Pure luck.** A flat paddle gives no control.
- **Cluttered screen.** Power-ups hide the ball. A [guide to these games](https://www.gamedeveloper.com/design/breaking-down-breakout-system-and-level-design-for-breakout-style-games) says to keep good and bad items easy to tell apart.
- **Finger in the way.** On a phone, leave space under the paddle.

## Art, sound and technical needs

- **Art:** paddle, ball and coloured blocks. Use patterns as well as colour for tough blocks.
- **Sound:** bounce, break, power-up and ball lost.
- **Technical:** simple bounce rules you write yourself are often easier to control than a full physics engine (code that copies real-world movement).

## The smallest version worth making

One paddle, one ball, one screen of blocks, three lives and a restart.

## Mixes well with

Action roguelite, Pinball, Arcade score-chaser, Boss rush, Idle / clicker

## Copy and paste this

> Help me make a brick breaker for [phone/computer/browser]. Plain shapes first. The bounce angle must depend on where the ball hits the paddle, and the ball must never get stuck going sideways or pass through a fast hit. Let me write levels as rows of letters. One level first, then ask me how it feels.

## Sources

- [Wikipedia: Breakout](https://en.wikipedia.org/wiki/Breakout_(video_game))
- [Game Developer: how Shatter solved a Breakout problem](https://gamedeveloper.com/design/shatter-solved-the-breakout-problem-please-don-t-keep-making-the-same-mistake-)
- [Game Developer: designing Breakout-style games](https://www.gamedeveloper.com/design/breaking-down-breakout-system-and-level-design-for-breakout-style-games)
