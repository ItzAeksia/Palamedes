# Bullet hell

> **Also called:** danmaku (Japanese for "bullet curtain"), manic shooter, curtain fire shooter, barrage shooter
> **You might say:** "a game like Touhou", "the whole screen is full of bullets and you squeeze through the gaps", "dodging loads of pretty bullet patterns", "a tiny ship against a huge boss"
> **Games like this:** Touhou Project, DoDonPachi, Ikaruga, Mushihimesama
> **Not quite this?** Fewer shots, more about blasting waves: *Shoot 'em up*. Your own weapons fill the screen: *Survivors-like*. Move and aim any way you like: *Top-down / twin-stick shooter*. Running and jumping seen from the side: *Run and gun*.

**In one sentence:** enemies fire huge, patterned waves of bullets, and you survive by steering a tiny weak spot through the gaps.

**How hard for one person:** 2 out of 5 for a few boss fights. Designing many fair, fresh patterns pushes it to 3. Online score tables add more work.

## What the player keeps doing

See a pattern → find the gap → slip through while shooting → use a bomb in a panic → beat the boss → try for a better score.

The thrill is **something that looks impossible turning out to be possible**.

## What it needs

**Must have**
- Exact movement with no sliding
- A weak spot far smaller than the picture, and clearly marked
- Bullets that stand out sharply from the background
- Patterns that can be learned
- Instant restart and a practice way to retry bosses

**Add later**
- Bombs, scoring chains and difficulty levels
- Replays and score tables
- More ships and stages

**Skip at first**
- Random bullets everywhere
- A story
- Two players

## Fair, not just full

The "hitbox" is the part that can actually be hit.

| Problem | What to ask for |
|---|---|
| It looks like it missed me | Make the hitbox tiny, at the centre of the ship |
| I can't move finely enough | A hold button for slow, careful movement |
| Bullets blend in | Bright bullets with outlines, dull backgrounds, your shots faded |
| I died with a bomb ready | Let a bomb pressed a split second late still save me |
| Death ruins the run | Clear bullets and give a few safe seconds afterwards |

**From a real game:** Batsugun, a 1993 arcade shooter by Toaplan, is [credited with starting the style](https://en.wikipedia.org/wiki/Bullet_hell). Only a small part of the ship could be hit, which made its crowded screens fairer. That idea became a core rule.

## Starting numbers

| Thing | Start with |
|---|---|
| Hitbox | A few pixels (dots on screen) |
| Slow movement | About two thirds of normal speed, as [one guide suggests](https://shmups.wiki/library/Boghog's_bullet_hell_shmup_101) |
| Lives | 3, with 2 or 3 bombs each |
| Warning before a big attack | About half a second |

The first, third and fourth rows are estimates to test.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more bullets" | Easy to add, but check there's a gap and it stays smooth | Small to medium |
| "I want epic bosses" | Several patterns each, warnings and lots of testing | Medium each |
| "I want easy mode" | Fewer or slower bullets, adjusted pattern by pattern | Medium |
| "I want it on my phone" | Drag to move, with the ship above the finger | Medium |
| "I want online score tables" | A server and ways to reject faked scores | Medium to large |
| "I want to fight on foot and aim" | It moves towards *Top-down / twin-stick shooter* | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can you see every bullet?** Fix colour and clutter first.
2. **Are hits honest?** Show the hitbox and check what really touches it.
3. **Is movement exact?** Remove sliding and delay.
4. **Is there always a way through?** Play each pattern many times.
5. **Is there a rhythm?** Mix calm moments with heavy attacks.
6. **Is practice easy?** Let players restart at any boss.

## What usually goes wrong

- **Noise instead of pattern.** Stray random bullets feel unfair.
- **Only experts can play.** Your own skill rises as you test, so ask newcomers.
- **Slowdown.** Thousands of shots can choke a weak device.
- **Flashing effects.** These can trigger seizures in some people. Warn players, offer a calm setting and check guidance.

## Art, sound and technical needs

- **Art:** a small ship and a few bullet shapes. Readability beats detail.
- **Sound:** quiet shooting, with clear sounds for bombs, hits and new attacks.
- **Technical:** reuse bullets from a ready-made stock (called pooling). The makers of Luna Abyss [used this to allow more bullets and trickier patterns](https://gamedeveloper.com/design/building-the-bullet-hell-systems-of-luna-abyss).

## The smallest version worth making

One ship, one boss, three patterns, a visible hitbox, three lives and instant retry.

## Mixes well with

Shoot 'em up, Boss rush, Action roguelite, Top-down / twin-stick shooter, Rhythm game

## Copy and paste this

> Help me make a small bullet hell for [computer/browser/phone]. Plain shapes first. One ship with a tiny marked hitbox, slow movement on a button, and one boss with three patterns that always leave a gap. Reuse bullets so it stays smooth, and let me change pattern numbers in one place. Add a calm visual setting, and tell me how to test it.

## Sources

- [Wikipedia: bullet hell](https://en.wikipedia.org/wiki/Bullet_hell)
- [Shmups Wiki: Boghog's bullet hell guide](https://shmups.wiki/library/Boghog's_bullet_hell_shmup_101)
- [Game Developer: the bullet systems of Luna Abyss](https://gamedeveloper.com/design/building-the-bullet-hell-systems-of-luna-abyss)
- [Game Developer: the one-pixel collision box](https://gamedeveloper.com/design/the-1-pixel-collision-box)
