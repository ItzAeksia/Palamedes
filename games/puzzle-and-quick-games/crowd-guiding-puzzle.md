# Crowd-guiding puzzle

> **Also called:** Lemmings-like, Pikmin-like, save-them-all puzzle, crowd control puzzle, crowd puzzle, indirect control puzzle, swarm puzzle
> **You might say:** "a game like Lemmings", "get all the little guys safely to the exit", "lots of tiny helpers who follow me and carry things", "they walk on their own and I make the path safe"
> **Games like this:** Lemmings, Pikmin, Pikmin 4
> **Not quite this?** Armies and bases, fighting an opponent: *Real-time strategy*. Settlers with needs who run a home over time: *Colony sim*. One hero cutting through huge numbers of enemies: *Crowd battler*. Changing the land and weather to sway your people: *God game*.

**In one sentence:** you guide a crowd of small followers, who cannot manage alone, to safety or through a set of jobs.

**How hard for one person:** 3 out of 5 for a small 2D set of levels. Getting many followers to move sensibly takes work. A 3D world with several follower types is 4.

## What the player keeps doing

Look over the level → spot the dangers → give a few orders → watch the crowd act → fix what goes wrong → bring enough of them home.

The fun is **making a clever plan and watching many little lives follow it.**

## What it needs

**Must have**
- Followers who behave the same simple way every time
- A few clear orders
- Easy picking of one follower or a group, even in a crush
- A goal such as "save 8 of 10"
- Pause and quick restart

**Add later**
- New follower types or skills
- Fast forward and rewind
- Bonus goals for saving everyone

**Skip at first**
- Hundreds of followers
- 3D
- A level editor
- Fighting with many moves

## Pick how you give orders

| Kind | How it plays | Harder part |
|---|---|---|
| Hand out jobs | Followers walk by themselves and you give one a skill, as in Lemmings | Levels with fair solutions |
| Lead the group | You walk around, call followers and throw them at tasks, as in Pikmin | Followers finding their way |

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Followers in a level | 10 to 20 |
| Orders or skills | 3 |
| Levels | 10 |
| Needed to pass an early level | About half |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more skills" | Art and rules for each, then rechecking old levels | Medium to large |
| "I want different types of followers" | Each needs a clear look, a strength and a reason to exist | Large |
| "I want hundreds of them" | Speed and path-finding (working out routes) get much harder | Large |
| "I want fast forward" | Small if the game already runs in fixed steps | Small |
| "I want rewind" | Saving the state of every follower many times | Medium to large |
| "I want to fight monsters" | Health, attacks and risk for your followers | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do followers do what I expect?** Fix getting stuck, lagging behind and wandering into danger.
2. **Can I pick the right one?** Enlarge the touch area, highlight it and let the game pause.
3. **Can I see the danger?** Show hazards, drops and the exit clearly.
4. **Is failing cheap?** Restart at once, and allow losing a few.
5. **Does each level teach one trick?** Add one idea, then combine it with old ones.
6. **Do I care about them?** Give them small movements, voices and a cheer when they are safe.

## What usually goes wrong

- **Fiddly controls.** A [review of Lemmings Touch](https://www.psu.com/reviews/lemmings-touch-review-not-for-control-freaks/) said giving skills could feel unresponsive, especially when many were needed quickly.
- **Time limits.** One Pikmin 4 developer, Hino, said [the first game's 30-day limit](https://www.nintendo.com/en-gb/News/2023/July/Ask-the-Developer-Vol-10-Pikmin-4-Chapter-1-2416028.html) meant restarting if you missed it, which some found too long.
- **No pressure at all.** An [A.V. Club reviewer](https://www.avclub.com/pikmin-4-loses-a-bit-of-its-magic-by-trying-to-appeal-to-a-larger-audience) missed that pressure in Pikmin 4. Consider a relaxed mode and a timed one.
- **Slow replays.** Waiting for a crowd to walk again is dull. Add fast forward.

**From a real game:** Lemmings began when Mike Dailly, working on another game, [made a tiny animation of figures endlessly on the move](https://en.wikipedia.org/wiki/Lemmings_(video_game)). Russell Kay saw it and said there was a game in that.

## Art, sound and technical needs

- **Art:** tiny figures need strong outlines and obvious actions. You should see each one's job at a glance.
- **Sound:** orders heard, danger, loss and safe arrival. Many followers at once must not become noise.
- **Technical:** update in same-sized time steps so levels play alike every time. Keep levels and skills in editable lists. In 3D, test path-finding early.

## The smallest version worth making

Ten followers who walk and turn at walls, two skills (block and build), five levels, an exit, a saved count, pause and restart.

## Mixes well with

Physics puzzle, Real-time strategy, Tower defence, Puzzle platformer, Colony sim

## Copy and paste this

> Help me make a small crowd-guiding puzzle for [phone/computer/browser]. Followers walk by themselves and I give them jobs. Start with one test level, ten plain figures, a block skill, a build skill, an exit, pause and restart. Make sure the same orders always give the same result. Make picking a figure easy with a finger. Give me a plan first.

## Sources

- [Lemmings, Wikipedia](https://en.wikipedia.org/wiki/Lemmings_(video_game))
- [Ask the Developer, Pikmin 4, Nintendo](https://www.nintendo.com/en-gb/News/2023/July/Ask-the-Developer-Vol-10-Pikmin-4-Chapter-1-2416028.html)
- [Pikmin 4 review, A.V. Club](https://www.avclub.com/pikmin-4-loses-a-bit-of-its-magic-by-trying-to-appeal-to-a-larger-audience)
- [Lemmings Touch review, PSU](https://www.psu.com/reviews/lemmings-touch-review-not-for-control-freaks/)
