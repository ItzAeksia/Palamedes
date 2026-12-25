# Golf, pool and bowling

> **Also called:** golf game, pool game, billiards, bowling game, mini golf, crazy golf, putt-putt, snooker, ten-pin bowling, cue sports
> **You might say:** "a game like Golf With Your Friends", "8 Ball Pool but mine", "you pull back, let go and hope the ball goes in", "knock all the pins down"
> **Games like this:** Desert Golfing, Golf Story, 8 Ball Pool, Wii Sports bowling
> **Not quite this?** Puzzles where you fire or drop things to knock stuff over: *Physics puzzle*. Flippers keeping a ball in play: *Pinball*. Shots that fire across the land to damage enemies: *Artillery game*.

**In one sentence:** you line up one careful shot, choose how hard to hit, then watch the ball and take turns until the score is settled.

**How hard for one person:** 2 out of 5 for flat mini golf or simple bowling, and 3 for pool that feels right. Online play adds a lot to any of them.

## What the player keeps doing

Look → aim → choose power → let go → watch the ball → adjust → take the next shot or turn.

## What it needs

**Must have**
- Aiming that is precise and power that is easy to repeat
- Balls that roll, bounce and stop believably
- Turns, scoring and the basic rules
- A quick way to skip or speed up a long roll

**Add later**
- Spin, more holes, tables or lanes
- Computer opponents of different strengths
- Trick shots and new balls

**Skip at first**
- Realistic 3D courses
- Real golfers, courses or brands, which normally need permission
- Betting coins and online play

## Make the shot feel right

The shot is nearly the whole game.

| Choice | Options | Good for |
|---|---|---|
| Power | Pull back and release | Phones |
| Power | Press to start, press to stop on a moving bar | Skill and tension |
| Aim help | A short dotted line | Beginners |

Add a tiny speed limit below which a ball stops, so players aren't left waiting for it to crawl. Check that a very fast ball can't pass through a wall.

**From a real game:** Desert Golfing's maker, Justin Smith, had the computer build every hole and left out restarts and menus. He said he wasn't sure it would work, but most people seemed to like it. ([Game Developer](https://www.gamedeveloper.com/design/7-questions-for-i-desert-golfing-i-creator-justin-smith)) A small, clear idea can be enough.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Mini golf course | 9 holes |
| Shots allowed per hole | Up to 8, then move on |
| Aim line | Shows the path up to the first bounce |
| Bowling match | 10 frames (turns of up to two balls, with an extra ball or two in the last) |
| Time for a ball to settle | Under 6 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want crazy obstacles" | Windmills and jumps. Each one needs testing for stuck balls | Medium |
| "I want spin" | New controls and extra ball behaviour | Medium |
| "I want to beat the computer" | It must find shots, and miss on purpose sometimes | Medium to large |
| "I want to play online" | Turns are easier than action games, but still need a server, matching players and cheat checks | Large |
| "I want to bet coins" | A gambling-like feature. See the caution below | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can you hit exactly as you meant to?** Add fine aiming.
2. **Do bounces look right?** Test the same shot again and again.
3. **Is waiting short?** Stop slow balls sooner and allow fast-forward.
4. **Does a great shot feel great?** Add a sound, a replay or a cheer.
5. **Does each hole or turn differ?** Add one new idea at a time.

## What usually goes wrong

- **It looks like pool but doesn't play like it.** One developer points out that many browser pool games ignore how spin changes a bounce off the cushion (the table's soft edge). ([Cushion physics article](https://billiards.tailuge.workers.dev/blog1.html))
- **Players think it's rigged.** Reviews of 8 Ball Pool include complaints about cheating opponents and losing streaks that players believe are designed to sell coins. These are claims, not proven facts. ([Trustpilot](https://uk.trustpilot.com/review/8ballpool.com))
- **Balls get stuck.** Give a free reset.
- **Aim help does all the work.** Keep the line short.

**A clear caution:** betting coins, especially coins bought with money or that can be cashed out, can count as gambling in some places. Don't build it without checking the law and store rules, and keep children in mind.

## Art, sound and technical needs

- **Art:** clear contrast between ball, ground and walls. Number or mark pool balls, not just colour them.
- **Sound:** the click of balls, the drop into the cup and the crash of pins.
- **Technical:** use a ready-made physics system (code that handles bouncing) if your game tool has one. Online, the server should decide where balls end up.

## The smallest version worth making

Three flat mini golf holes, drag to aim and a shot counter. Or one pool table or lane for two players.

## Mixes well with

Cosy game, Action roguelite, Physics puzzle, Life sim

## Copy and paste this

> Help me make a [mini golf/pool/bowling] game for [phone/computer/browser]. Start with one plain table, hole or lane. Make aiming precise and balls stop cleanly. No betting or real brands. Give me a plan and a way to test the shot.

## Sources

- [Game Developer: questions for the maker of Desert Golfing](https://www.gamedeveloper.com/design/7-questions-for-i-desert-golfing-i-creator-justin-smith)
- [One developer on pool cushion physics](https://billiards.tailuge.workers.dev/blog1.html)
- [Player reviews of 8 Ball Pool](https://uk.trustpilot.com/review/8ballpool.com)
