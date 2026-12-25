# Peg and ball-drop game

> **Also called:** peg game, Peggle-like, ball drop game, pachinko-style game, Plinko-style game, peg shooter, pachinko roguelike
> **You might say:** "a game like Peggle", "drop a ball and watch it bounce down through pegs", "aim one shot and hit all the orange ones", "like pachinko but just for fun"
> **Games like this:** Peggle, Peglin, pachinko and Plinko-style toys
> **Not quite this?** Flippers that keep the ball alive: *Pinball*. A bat and a wall of bricks: *Brick breaker*. Levels solved by cutting or building: *Physics puzzle*. Slots, roulette and other betting games: *Casino-style games*.

**In one sentence:** you aim or drop a ball, then watch it bounce through pegs to score or clear targets.

**How hard for one person:** 2 out of 5 with a ready-made physics engine (code that works out falling and bouncing). Lots of special balls and powers can make it 3.

**A caution about money:** this page is only for games where no real money, or anything worth money, can be staked or won. Real-money pachinko and Plinko are gambling and are out of scope. Laws and store rules differ and change, so check them, and take extra care if children may play.

## What the player keeps doing

Look at the pegs → pick an angle or drop point → release → watch the bounces → see what was cleared → plan the next ball.

The fun is **a little skill, a lot of surprise and a big noisy payoff.**

## What it needs

**Must have**
- One easy way to aim or choose where to drop
- Pegs that light up and make a sound when hit
- A limited number of balls
- A clear goal, such as clearing the marked pegs
- Restart, and a way out when a ball gets stuck

**Add later**
- Special pegs and ball powers
- A bucket or catcher that gives a free ball
- More layouts

**Skip at first**
- Daily rewards and shops
- Online scores
- A level editor

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Balls per level | 10 |
| Pegs on screen | 50 to 100 |
| Marked pegs to clear | 10 to 25 |
| One shot | 3 to 10 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more levels" | New peg layouts, each tested to be winnable | Small to medium |
| "I want powers" | Each changes the rules and needs balancing against every layout | Medium to large |
| "I want an aim line" | Working out the path ahead. Show only the first bounce or two | Small to medium |
| "I want moving pegs" | Harder to aim and to test | Medium |
| "I want it to be a battle" | Enemies, health and damage built on the pegs, a much bigger game | Large |
| "I want to win real money" | That is gambling. Don't build it from this page | Out of scope |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does each hit feel good?** Light the peg, raise the note with each hit and pop cleared pegs.
2. **Can I aim on purpose?** Make the same angle give a similar path, and show a short guide.
3. **Is the wait short?** Add fast forward and free trapped balls.
4. **Is the last target exciting?** Slow down and zoom in, then celebrate.
5. **Does each layout need thought?** Use shapes, gaps and a few special pegs.
6. **Is losing fair?** Show how close they came and restart at once.

## What usually goes wrong

- **It's all luck.** Peggle designer Sukhbir Sidhu told [PC Gamer](https://pcgamer.com/the-making-of-peggle) this was the trouble with turning pachinko into a game. Give the player a real choice on every ball. A [review of Peglin](https://rogueliker.com/peglin-review/) warned that its luck may divide players.
- **Fake bounces that show.** Secret nudges can make players distrust the game. If you help them, do it gently and never where money is involved.
- **Balls that stick.** Check for places where a ball can rest or rattle for ever.
- **Endless noise and flashing.** Offer switches for sound, shake and flashes.

**From a real game:** Jason Kapalka, one of Peggle's developers, has said its [bouncing is sometimes adjusted to help the player](https://nautil.us/how-designers-engineer-luck-into-video-games-236363). He said a "Lucky Bounce" is used sparingly, and new players get extra luck in their first levels.

## Art, sound and technical needs

- **Art:** target pegs need a different shape or mark as well as colour.
- **Sound:** pings that climb in pitch, a catch and a win tune. Use music you have the right to use.
- **Technical:** use an existing physics engine with fixed time steps (same-sized slices of time). Keep layouts in an editable list. Watch for fast balls passing through pegs.

## The smallest version worth making

One aimed launcher, one ball type, five layouts, ten balls, marked pegs, sounds, restart and no shop.

## Mixes well with

Physics puzzle, Roguelike deck-builder, Action roguelite, Idle / clicker, Party minigames

## Copy and paste this

> Help me make a small peg game for [phone/computer/browser] with no real money, betting or prizes. I want to [aim a launcher/pick where to drop]. Start with one layout, ten balls, marked pegs, a short aim guide and a restart. Stop balls getting stuck. Use a ready-made physics engine and plain shapes. Give me a plan first.

## Sources

- [The making of Peggle, PC Gamer](https://pcgamer.com/the-making-of-peggle)
- [How designers engineer luck, Nautilus](https://nautil.us/how-designers-engineer-luck-into-video-games-236363)
- [Peggle, Wikipedia](https://en.wikipedia.org/wiki/Peggle)
- [Peglin review, Rogueliker](https://rogueliker.com/peglin-review/)
