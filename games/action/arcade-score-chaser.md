# Arcade score-chaser

> **Also called:** score attack game, high score game, arcade-style game, arcade game, score chaser, old-school arcade game, one more go game
> **You might say:** "a game like Geometry Wars", "like the old arcade machines", "you just keep trying to beat your best score", "simple, quick, and it gets harder until you lose"
> **Games like this:** Pac-Man Championship Edition, Geometry Wars, Downwell
> **Not quite this?** Your character runs forward by itself: *Endless runner*. Tiny, instant games, often one tap: *Hyper-casual*. The point is shooting through set stages: *Shoot 'em up*. Eating dots and escaping chasers in corridors: *Maze game*.

**In one sentence:** short, simple rounds that get harder, where the real prize is beating a score.

**How hard for one person:** 1 out of 5 for one mode with a saved best score. An online score table with cheat protection makes it 3.

## What the player keeps doing

Start a round → act and react → build up points → push your luck for more → lose or run out of time → see the score → go again.

Winning isn't really the point. **Doing better than last time** is.

## What it needs

**Must have**
- One main action that is fun by itself
- A score that is always on screen, and a best score that is saved
- A challenge that keeps rising
- A clear reason each round ends: lives, health or a timer
- A restart in about a second

**Add later**
- A combo or multiplier (points count for more while you keep something going)
- A timed mode, where everyone gets the same few minutes
- Online score tables

**Skip at first**
- A story
- A shop and upgrades
- Many modes

## Making the score interesting

If points only measure how long someone survived, the best plan is often to hide. Pay players for being brave.

| Idea | What it does |
|---|---|
| Chain bonus | Points grow while you keep scoring without a break |
| Close-call bonus | Rewards cutting it fine |
| Bank or risk | Cash in now, or hold on for more and maybe lose it |
| Fixed time limit | Makes every second and every route matter |

**From a real game:** Downwell is about falling down a well. [Beating 8 enemies without touching the ground pays a bonus](https://www.gamedeveloper.com/design/downwell-design-analysis), so players must choose between landing safely and keeping the chain alive.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| A first-time player's round | 30 to 90 seconds |
| Timed mode | 3 to 5 minutes |
| Lives | 3, or 1 for very short rounds |
| Difficulty steps up | Every 20 to 30 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want combos" | A chain timer, a clear counter and new balance | Small to medium |
| "I want a world score table" | A server (a computer that stores the scores), names, and defence against faked scores | Medium to large |
| "I want power-ups" | A few timed boosts. Check they don't make old scores easy to beat | Small |
| "I want levels" | Set stages with their own goals, which is a lot more to design | Medium |
| "I want to play against friends" | Passing one phone round is easy. Live play online is a big job | Small to large |
| "I want to win prizes" | Money or prizes for scores bring legal rules. Check the law where players live, and take great care with children | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the main action feel good?** Fix slow or missed input first.
2. **Does the player know why they lost?** Make dangers clear and hits fair.
3. **Is going again instant?** Cut screens and waiting.
4. **Is there a brave way to score more?** Add one risk that pays.
5. **Does the round build up?** Bring new dangers in one at a time.
6. **Does scoring feel loud and bright?** Add rising sounds, popping numbers and a new-record moment.

## What usually goes wrong

- **The safest plan is the best.** Players circle in one spot for hours.
- **Too slow at the start.** Experts get bored repeating the easy part.
- **Unfair deaths.** Something appears on top of the player.
- **Effects hide danger.** Keep threats brighter than the fireworks.
- **Faked scores.** Online tables attract cheats. The game Megabonk [had to wipe its score tables](https://www.pcgamer.com/games/roguelike/after-cheaters-broke-steams-most-popular-roguelikes-leaderboards-its-dev-issued-a-fix-and-a-warning-cheaters-you-better-watch-your-ass-or-im-clapping-your-cheeks-back-to-the-shadow-realm-where-you-belong) after cheaters took them over. Start with scores saved on the device.

## Art, sound and technical needs

- **Art:** simple shapes with strong contrast can be the whole style.
- **Sound:** points, close calls, losing a life and a new record.
- **Technical:** save the best score. If scores go online, don't simply trust what a player's device sends.

## The smallest version worth making

One screen, one action, one danger that gets faster, a score, a saved best and instant restart.

## Mixes well with

Bullet hell, Maze game, Brick breaker, Pinball, Rhythm game

## Copy and paste this

> Help me make a small arcade score-chaser for [phone/computer/browser]. Plain shapes first. One main action, a danger that keeps growing, a score, a saved best score and a restart in about a second. Then suggest one risky way to earn extra points. Keep the numbers in one place so I can tune them. No online score table yet.

## Sources

- [Wikipedia: Geometry Wars](https://en.wikipedia.org/wiki/Geometry_Wars)
- [Wikipedia: Pac-Man Championship Edition](https://en.wikipedia.org/wiki/Pac-Man_Championship_Edition)
- [Game Developer: how Downwell is designed](https://www.gamedeveloper.com/design/downwell-design-analysis)
- [PC Gamer: cheaters on Megabonk's score tables](https://www.pcgamer.com/games/roguelike/after-cheaters-broke-steams-most-popular-roguelikes-leaderboards-its-dev-issued-a-fix-and-a-warning-cheaters-you-better-watch-your-ass-or-im-clapping-your-cheeks-back-to-the-shadow-realm-where-you-belong)
