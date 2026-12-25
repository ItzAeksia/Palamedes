# Endless runner

> **Also called:** infinite runner, runner, endless running game, auto-runner, lane runner, running game, one-button runner
> **You might say:** "a game like Subway Surfers", "like Temple Run", "the guy runs by himself and you just dodge things until you crash"
> **Games like this:** Canabalt, Temple Run, Subway Surfers, Jetpack Joyride
> **Not quite this?** Levels with a finish line that you steer yourself: *2D platformer*. Very hard fixed courses: *Precision platformer*. Tiny one-tap games of any kind: *Hyper-casual*. Running to the beat of a song: *Rhythm game*.

**In one sentence:** your character moves forward by itself, and you dodge, jump or swap lanes for as long as you can.

**How hard for one person:** 2 out of 5. One of the easiest places to start. Shops, lots of characters or online score tables push it to 3.

## What the player keeps doing

Run → spot danger → react → collect coins → crash → see the score and rewards → tap to go again.

The pull is "one more go, I can beat that".

## What it needs

**Must have**
- One or two very simple controls
- Obstacles that keep arriving, with a fair gap to react
- Speed that rises slowly
- A score, a saved best score and a restart in about a second

**Add later**
- Missions (small goals such as "jump 20 times")
- Coins, power-ups and new characters
- New scenery as you go further

**Skip at first**
- A shop
- A story
- Online score tables

## Building a track that never ends

Don't place obstacles one at a time at random. Build short **chunks** (ready-made pieces of track), test each one, then join them in a mixed order.

| Kind of chunk | Job |
|---|---|
| Warm-up | A safe start |
| Challenge | Obstacles to get past |
| Rest | A breather with nothing dangerous |
| Reward | Coins to scoop up |

Every chunk must be beatable at every speed it can appear, and every join must work too. Also note which view you want: from the side (the easiest), behind the runner with three lanes (needs 3D or faked depth), from above, or climbing upwards.

## Starting numbers

These are estimates, apart from the warm-up, which follows a [Game Developer study of runners](https://gamedeveloper.com/design/studying-gameplay-progression-on-runners).

| Thing | Start with |
|---|---|
| Warm-up | 7 to 12 seconds |
| Time to see a danger before it arrives | At least 1 second early on |
| Chunks in the first version | 10 |
| A normal early run | 30 to 60 seconds |

**From a real game:** Canabalt quietly helps you. Its maker's numbers [show](https://gamedeveloper.com/design/tuning-canabalt) a hitbox (the area that counts as touching) smaller than the runner, a little extra room for late jumps, and gaps that change with your speed.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want power-ups" | A magnet, shield or boost with a timer | Small to medium |
| "I want skins" (new looks) | Easy if only the look changes, but each needs every animation | Medium |
| "I want a shop" | Coins, saving, prices and balance | Medium |
| "I want a leaderboard" | An online score table, which needs a server and cheat checks | Medium to large |
| "I want to race friends" | Sharing scores is simple. Racing live is much harder | Medium to large |
| "I want to earn money from it" | Adverts or purchases. Check current store rules and children's rules first | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do the controls obey instantly?** Fix slow or missed taps and swipes.
2. **Was every crash fair?** Give more warning and shrink the hitboxes.
3. **Is restarting instant?** One tap, no long screens.
4. **Does a run change as it goes?** Add chunks, rest spots and new scenery.
5. **Is there a reason to go again?** Show the best score and give three small missions.
6. **Does speed feel exciting?** Add moving backgrounds, dust, sound and near-miss effects.

## What usually goes wrong

- **Impossible moments.** Two chunks join into a wall nobody can pass.
- **Same every time.** With too few chunks, players learn them quickly.
- **Speeding up too fast.** New players die before they understand.
- **Dull openings.** A long, slow start before every retry gets tiring.
- **Money before fun.** Constant adverts drive people away. If children may play, avoid pressure to buy and random paid prizes.

## Art, sound and technical needs

- **Art:** run, jump, slide and crash animations. Obstacles must stand out clearly from the background.
- **Sound:** jump, coin, near miss, crash and upbeat music.
- **Technical:** remove pieces of track once they're off screen and reuse them, so the game doesn't slow down. Test on an older phone.

## The smallest version worth making

A square that runs, one jump button, three kinds of obstacle, five chunks, a distance score, a saved best and instant restart.

## Mixes well with

2D platformer, Rhythm game, Idle / clicker, Hyper-casual, Arcade score-chaser

## Copy and paste this

> Help me make an endless runner for [phone/browser]. Use plain shapes first. I want one-button jumping, track built from tested chunks, speed that rises slowly, a saved best score and restart in one tap. Put the speed and gap numbers in one place, and check every chunk can be passed at top speed.

## Sources

- [Game Developer: tuning Canabalt](https://gamedeveloper.com/design/tuning-canabalt)
- [Game Developer: progression in runners](https://gamedeveloper.com/design/studying-gameplay-progression-on-runners)
- [Game Developer: building endless levels in Sure Footing](https://gamedeveloper.com/design/keep-running-procedural-level-generation-in-sure-footing)
- [Wikipedia: endless runner](https://en.wikipedia.org/wiki/Endless_runner)
