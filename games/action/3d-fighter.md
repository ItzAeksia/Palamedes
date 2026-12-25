# 3D fighter

> **Also called:** 3D fighting game, 3D versus fighter, arena fighter (the free-roaming kind), anime arena fighter
> **You might say:** "a game like Tekken", "two fighters who can walk round each other", "me against my friend in 3D with kicks and throws", "an anime battle where we fly round a big arena"
> **Games like this:** Tekken, Virtua Fighter, Soulcalibur, Power Stone
> **Not quite this?** Flat, seen from the side: *2D fighter*. Knocking people off a floating stage: *Platform fighter*. Fighting crowds through levels: *Beat 'em up*. One hero against huge armies: *Crowd battler*.

**In one sentence:** two or a few fighters battle in a 3D space, where stepping aside matters as much as hitting.

**How hard for one person:** 4 out of 5 for a small one, because every move needs 3D animation that lines up. Online play makes it 5.

## Two quite different kinds

Ask which they mean before building.

- **Ring fighters**, like Tekken: the camera watches from the side, fighters face each other and can step round.
- **Arena fighters**, common with anime: the camera follows behind your fighter, who runs or flies anywhere.

## What the player keeps doing

Pick a fighter → judge the distance → strike, block, step or throw → punish a mistake → win the round → rematch.

## What it needs

**Must have**
- Walking, stepping aside and blocking
- High, middle and low attacks, plus a throw
- A camera that always shows both fighters clearly
- Health bars, rounds and a computer opponent
- A practice mode that shows where hits reach

**Add later**
- Combos, juggles (hitting someone while they're in the air) and special moves
- Walls, ring edges and more fighters
- Replays and a story mode

**Skip at first**
- Huge move lists
- A big cast
- Online play

## Making 3D hits fair

| Problem | What to ask for |
|---|---|
| My punch went through them | Check each attack's reach at every point of its animation |
| Stepping aside does nothing | Some attacks should miss a sidestep, and some should follow it |
| I can't tell high from low | Very different wind-up poses and sounds |
| The camera swings and confuses me | A slower camera that rarely changes sides |
| Beginners can't do anything | Simple button presses that already give useful moves |

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Fighters in the first version | 2 |
| Moves each | 8 to 12 |
| Rounds to win a match | 2 |
| Round length | 60 seconds |

**From a real game:** Tekken's director, Katsuhiro Harada, has noted that [some people call it too easy for beginners to win by hammering buttons](https://gamedeveloper.com/design/-i-tekken-i-director-button-mashing-accessibility-not-such-a-bad-thing-). Harada did not see that as so bad if it drew more people into the series.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more characters" | A model, many animations and balance against everyone | Large |
| "I want to destroy the stage" | Breaking scenery, and rules for where fighters end up | Medium to large |
| "I want transformations" | A second set of looks and often moves | Large |
| "I want to fly" | New movement, camera and air attacks | Large |
| "I want to play online" | Netcode (keeping two devices in step) that copes with delay | Large |
| "I want famous anime characters" | You need permission from whoever owns them | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do buttons answer at once?** Trim slow starts and remember early presses.
2. **Do hits and misses look right?** Line up hit areas with the animation.
3. **Can you always see both fighters?** Fix the camera.
4. **Is there one best move?** Make it slower or unsafe if blocked.
5. **Is there a reason to move around?** Make sidesteps, walls and distance matter.
6. **Do fighters feel different?** Change reach, speed and favourite range.

## What usually goes wrong

- **The camera.** It's harder than in 2D, and worse when fighters are far apart or behind scenery.
- **All style, no depth.** One [writer on arena fighters](https://toptier.gg/why-anime-arena-fighting-games-dont-seem-to-get-any-respect) says many lack the depth for serious competition, partly blaming the camera.
- **Too many fighters** who play the same way.
- **Nothing for one player.** Many people never fight online.

## Art, sound and technical needs

- **Art:** this is the big cost. Ready-made animations help, if their licence allows use in a game.
- **Sound:** clear, different sounds for hit, block, throw and a low health warning.
- **Technical:** use a ready-made 3D engine (the software that runs a game). Keep each move's timing and damage in one place.

## The smallest version worth making

Two fighters with one shared body, one flat arena, six moves and a throw, blocking, sidestepping and two players on one device.

## Mixes well with

2D fighter, Platform fighter, Boss rush, Beat 'em up, Hero collector

## Copy and paste this

> Help me make a small 3D fighting game for [computer/console/phone]. It should be [a ring fighter seen from the side/an arena fighter seen from behind]. Start with two box-shaped fighters: walk, sidestep, block, light hit, heavy hit and throw. Show hit areas in a test mode, keep move numbers together and tell me early what online play would change.

## Sources

- [Game Developer: Tekken's director on button mashing](https://gamedeveloper.com/design/-i-tekken-i-director-button-mashing-accessibility-not-such-a-bad-thing-)
- [GamesRadar: the making of Tekken](https://gamesradar.com/making-tekken)
- [GamesRadar: 3D fighters against 2D fighters](https://gamesradar.com/3d-fighters-vs-2d-fighters-great-debate)
- [Giant Bomb: arena fighter](https://giantbomb.com/wiki/Concepts/Arena_Fighter)
- [TopTier: why anime arena fighters get little respect](https://toptier.gg/why-anime-arena-fighting-games-dont-seem-to-get-any-respect)
