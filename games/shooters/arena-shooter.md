# Arena shooter

> **Also called:** arena FPS, AFPS, deathmatch shooter, arena first-person shooter, twitch shooter, Quake-like
> **You might say:** "a game like Quake III Arena", "everyone runs round one map shooting each other and the most kills wins", "fast shooting with jump pads and weapons lying on the floor"
> **Games like this:** Quake III Arena, Unreal Tournament, Splitgate
> **Not quite this?** A story or levels to get through: *First-person shooter*. A single-player game in the style of early 3D shooters: *Retro shooter*. Characters with their own special powers: *Hero shooter*. Slow rounds where you buy guns and have one life: *Tactical shooter*.

**In one sentence:** quick matches in a small map where everyone starts equal, grabs what is lying around and fights to score the most.

**How hard for one person:** 3 out of 5 for one map against bots (computer players). 5 out of 5 as an online game people stick with.

## What the player keeps doing

Spawn (appear on the map) → grab a weapon → hunt and fight → take health and armour before others do → get knocked out → return at once → reach the score limit → play again.

The fun is **speed, aim and knowing the map**.

## What it needs

**Must have**
- Fast movement that is a joy on its own
- Three or four weapons with very different uses
- One map with loops, heights and no traps to get stuck in
- Health, armour and weapons that reappear on a timer
- Instant return after being knocked out, and bots

**Add later**
- Online matches with friends
- Team modes, such as capture the flag
- More maps

**Skip at first**
- Levelling up and unlockable gear
- Ranked play
- Big teams and huge maps

## Movement and map control

| Idea | What it means | What to ask for |
|---|---|---|
| Jump pads and teleports | Quick routes across the map | A few, clearly marked |
| Rocket jumping | Using your own blast to fly higher | A push from explosions, costing some health |
| Item timers | Strong things return at set times, so players plan around them | Show or sound when they're back |
| Loops | Routes that circle round | No dead ends |

A guide to these maps advises [at least three ways into any spot that is easy to defend](https://www.gamedeveloper.com/design/deathmatch-map-design-the-architecture-of-flow).

**From a real game:** Splitgate, an arena shooter with portals (doorways you place yourself), [began as a school project](https://en.wikipedia.org/wiki/Splitgate) by two students, Ian Proulx and Nicholas Bagamian. When its 2021 test version suddenly surged, the servers struggled and a waiting queue was added.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Players | You and 3 bots |
| Match length | 5 to 10 minutes |
| Weapons | 4 |
| Strong item returns after | 30 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want to play online" | Servers, hiding internet delay, and stopping cheats | Large |
| "I want more maps" | Each needs much testing to flow well | Medium each |
| "I want capture the flag" | New rules, team maps and bots that understand them | Medium |
| "I want smarter bots" | Finding routes, using items and missing like a person | Medium to large |
| "I want to unlock guns" | It breaks the equal start. Unlock looks instead | Medium |
| "I want portals or grappling hooks" | A new way to move changes every map | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is moving around fun with no enemies?** Tune speed, jumps and air control.
2. **Does each weapon have a moment?** Give each a best range.
3. **Do you know you hit?** Add a hit sound, a marker and a reaction.
4. **Does the map keep people meeting?** Shrink it or add routes.
5. **Can a losing player recover?** Fairer spawn points and weaker hoarding.
6. **Does it run smoothly?** A steady, high frame rate (pictures per second) matters.

## What usually goes wrong

- **Too few players.** An online-only game feels dead. Ship bots.
- **Newcomers get crushed.** Offer easy bots and a practice mode.
- **Spawn killing.** Players are shot the moment they appear. Choose spots away from enemies.
- **One best weapon or spot.** Move items so fights travel.
- **Motion sickness.** Offer view width and shake settings.
- **Young players and chat.** Include mute, block and report, and check age rating rules.

## Art, sound and technical needs

- **Art:** clear rooms with landmarks, and players that stand out sharply.
- **Sound:** footsteps, pickups and weapons should tell you where others are.
- **Technical:** use an existing 3D engine (a ready-made toolkit). If online is the goal, plan it from the first day.

## The smallest version worth making

One small map, three weapons, one health pickup, three bots and a first-to-20 match.

## Mixes well with

Retro shooter, Hero shooter, First-person shooter, 3D platformer, Third-person shooter

## Copy and paste this

> Help me make a small offline arena shooter for [computer] using an existing engine. Plain blocks first. Make movement fun in an empty test map, then add three weapons, item pickups that return on timers, and three bots. Keep speeds and timers in one place. Tell me what online play would need before we try it.

## Sources

- [Wikipedia: arena shooter](https://en.wikipedia.org/wiki/Arena_shooter)
- [Wikipedia: Splitgate](https://en.wikipedia.org/wiki/Splitgate)
- [Game Developer: deathmatch map design](https://www.gamedeveloper.com/design/deathmatch-map-design-the-architecture-of-flow)
- [TheSixthAxis: what happened to arena shooters](https://www.thesixthaxis.com/2022/01/09/what-happened-to-arena-shooters/)
