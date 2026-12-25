# Shoot 'em up

> **Also called:** shmup, scrolling shooter, space shooter, STG, shooting game, vertical shooter, horizontal shooter
> **You might say:** "a game like Space Invaders", "fly a ship and blast waves of enemies", "the screen keeps scrolling and you just shoot", "an old arcade plane game"
> **Games like this:** Space Invaders, Galaga, Gradius, R-Type, Sky Force
> **Not quite this?** Screens full of bullet patterns to weave through: *Bullet hell*. On foot, running and jumping from the side: *Run and gun*. Move and aim separately in an arena: *Top-down / twin-stick shooter*. The game steers and you only aim: *On-rails shooter*.

**In one sentence:** you control a small ship or character that shoots endless waves of enemies, usually while the screen scrolls by.

**How hard for one person:** 2 out of 5. A classic first project. Many stages and fine art push it to 3.

## What the player keeps doing

Enemies arrive → move and shoot → collect power-ups → survive the wave → fight a boss → chase a better score.

The fun is **quick reactions and learning the enemy's routine**.

## What it needs

**Must have**
- Instant movement and a steady stream of fire
- Automatic firing while a button or finger is held
- Enemies that arrive in planned groups, with their own paths
- Lives or health, a score and instant restart
- One stage ending in a boss

**Add later**
- Weapon upgrades, bombs and extra ships
- More stages and difficulty levels
- Score tables and a second player

**Skip at first**
- A story with cutscenes
- A shop between stages
- Online play

## Dying without despair

| Problem | What to ask for |
|---|---|
| I lose all my upgrades and can't recover | Keep some, or drop them nearby to collect |
| Restarting the level is tedious | Checkpoints, or return straight away with a safe moment |
| The ship is too slow or too wild | Fixed, tested speed, with no sliding |
| The scenery kills me without warning | Make solid things look solid |
| Bosses take forever | Less health, more interesting attacks |

**From a real game:** in Space Invaders, the aliens speed up as you shoot them. This began as a limit of the machine, which moved them faster when there were fewer to draw. Its creator Tomohiro Nishikado [chose to keep it](https://en.wikipedia.org/wiki/Space_Invader) because it made the game more interesting.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Lives | 3 |
| Enemies in a wave | 4 to 8 |
| Stage length | 2 to 4 minutes |
| Boss fight | 30 to 60 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more weapons" | Each needs its own shape, sound and use | Medium |
| "I want more levels" | New art, enemy waves and a boss each | Large |
| "I want endless mode" | Random waves and a fair rising difficulty | Small to medium |
| "I want bosses" | Attack patterns, warnings and testing | Medium |
| "I want two players" | Easy on one device with two controllers. Online is far harder | Medium to large |
| "I want to buy upgrades" | Coins, shop and saving. Check the rules before any real money, and take care with children | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the ship obey at once?** Fix speed and delay.
2. **Can you tell enemy shots from everything else?** Contrast and calm backgrounds.
3. **Does destroying things feel great?** Add flashes, pops, sound and a small shake, with a switch to turn shake off.
4. **Do waves surprise?** Come from new sides in new shapes.
5. **Are there quiet and busy moments?** Give breathing space before a boss.
6. **Is there a reason to replay?** Score bonuses, medals or a second route.

## What usually goes wrong

- **Too hard, too soon.** You have practised for weeks; newcomers have not.
- **One weapon is best.** The rest become traps.
- **Nothing happens.** Long empty scrolling is dull.
- **Cheap surprises.** Enemies entering from behind without warning feel unfair.

## Art, sound and technical needs

- **Art:** a ship, a few enemies, a boss and layered backgrounds that scroll at different speeds.
- **Sound:** shots that do not grate, big explosions and music you may legally use.
- **Technical:** store waves as a list of what appears and when. Reuse bullets and enemies to stay smooth. On phones, let the ship follow a dragging finger.

## The smallest version worth making

One ship, three enemy types, one two-minute stage, one boss, three lives and a score.

## Mixes well with

Bullet hell, Boss rush, Action roguelite, Arcade score-chaser, Spelling and typing

## Copy and paste this

> Help me make a small shoot 'em up for [computer/phone/browser]. Plain shapes first. One ship that fires automatically, three kinds of enemy, one short stage and one boss. Make movement exact and hits satisfying before adding levels. Put the enemy waves in a list I can edit. Tell me how to test it.

## Sources

- [Wikipedia: shoot 'em up](https://en.wikipedia.org/wiki/Shoot_%27em_up)
- [Wikipedia: Space Invaders](https://en.wikipedia.org/wiki/Space_Invader)
- [IEEE Spectrum: the secrets of Space Invaders](https://spectrum.ieee.org/space-invaders/particle-3)
- [Nomad's Reviews: pet peeves in shoot 'em ups](https://nomadsreviews.co.uk/post/design-sins-and-pet-peeves-in-shoot-em-ups)
