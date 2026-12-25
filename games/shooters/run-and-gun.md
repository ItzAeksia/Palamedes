# Run and gun

> **Also called:** run 'n' gun, run-and-gun shooter, Contra-like, side-scrolling shooter, platform shooter, shooting platformer
> **You might say:** "a game like Contra", "like Metal Slug", "run to the right and shoot everything", "a jumping game where you have a gun and there are loads of enemies"
> **Games like this:** Contra, Metal Slug, Gunstar Heroes, Blazing Chrome
> **Not quite this?** You fly, and the screen carries you: *Shoot 'em up*. Jumping matters and shooting barely does: *2D platformer*. Punches and kicks, not guns: *Beat 'em up*. Seen from above, aiming any way: *Top-down / twin-stick shooter*.

**In one sentence:** you run and jump through levels on foot, shooting a steady stream of enemies and finishing with a big boss.

**How hard for one person:** 3 out of 5 for a few short levels. The code is manageable, but every level, enemy and boss needs its own art. Online two-player pushes it to 4.

This page is mainly about the side view.

## What the player keeps doing

Run forward → spot a threat → shoot and dodge → grab a better weapon → beat the boss → start the next level.

The fun is **staying on the move while everything tries to stop you**.

## What it needs

**Must have**
- Running and jumping that obey at once
- Shooting that keeps going while the button is held
- A clear rule for which way you can aim
- A few enemy types that attack from different places
- Lives or health, checkpoints and a quick restart
- One level ending in a boss

**Add later**
- Several weapons to pick up
- A dash, a slide or a move that knocks bullets away
- A second player on the same screen

**Skip at first**
- Levelling and shops
- A long story
- Online play

## Aiming without fighting the controls

| Problem | What to ask for |
|---|---|
| I can't hit things above me | Aim up and diagonally (at a slant), including while jumping |
| Aiming makes me walk off ledges | A button that stands still and lets you aim |
| On a phone there are too many buttons | Fire automatically, leaving move, jump and one extra |
| One hit and I'm dead, and I hate it | Offer a health bar as an easier setting |
| I lose my good weapon every time | Drop it nearby so it can be picked up again |

**From a real game:** Metal Slug was first built around tanks. Kazuma Kujo, one of its makers, has said the tanks were hard to control, and after a poor trial in an arcade the makers [switched to soldiers](https://www.timeextension.com/features/the-making-of-metal-slug-i-never-thought-that-it-would-have-sequels). Test your main character early.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Lives | 3, with more on easy |
| Normal enemy | 1 to 3 shots |
| Level length | 3 to 5 minutes |
| Weapons in the first version | 2 or 3 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more guns" | Each needs its own bullets, sound and a reason to pick it | Medium |
| "I want more levels" | New scenery, enemy placing and usually a new boss | Large |
| "I want huge bosses" | Big art, attack patterns, warnings and lots of testing | Large |
| "I want two players" | On one device the camera must handle both. Online is much harder | Medium to large |
| "I want it on a phone" | Automatic fire, big buttons and slower bullets | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the character obey at once?** Fix delay, sliding and aiming.
2. **Can you see enemy bullets?** Make them brighter than anything in the background.
3. **Do deaths feel fair?** Warn before attacks, and never let enemies appear on top of the player.
4. **Does shooting feel great?** Add flashes, knockback, sound and enemies that visibly break.
5. **Does each stretch bring something new?** A new enemy, a moving floor or a chase.
6. **Is retrying quick?** Restart nearby.

## What usually goes wrong

- **Only hard, not fun.** Reviewers of Blazing Chrome, a newer game in the old style, often [mentioned its steep difficulty](https://en.wikipedia.org/wiki/Blazing_Chrome). Offer an easier setting.
- **Stand and wait wins.** If the player can clear everything from the edge of the screen, make enemies arrive from new sides.
- **Far too much art.** Finish one level before drawing a second.

## Art, sound and technical needs

- **Art:** the hero needs running, jumping and aiming poses. Drawing the legs and upper body separately saves work.
- **Sound:** shots heard all the time must not grate. Explosions and pickups should be distinct.
- **Technical:** store where enemies appear in an editable list. Reuse bullets rather than making new ones each shot, which keeps the game smooth.

## The smallest version worth making

One hero, one level, three enemy types, two weapons, one boss and three lives, in plain shapes first.

## Mixes well with

Boss rush, 2D platformer, Metroidvania, Action roguelite, Shoot 'em up

## Copy and paste this

> Help me make a small run and gun for [computer/phone/browser], seen from the side. Start with a flat test level and plain shapes. Get running, jumping and aiming right first, then add three enemy types, one spare weapon and a boss. Keep speeds and health where I can edit them. Tell me how to test each step, and don't copy any existing game's characters or art.

## Sources

- [Time Extension: the making of Metal Slug](https://www.timeextension.com/features/the-making-of-metal-slug-i-never-thought-that-it-would-have-sequels)
- [Wikipedia: Contra](https://en.wikipedia.org/wiki/Contra_(video_game))
- [Wikipedia: Blazing Chrome](https://en.wikipedia.org/wiki/Blazing_Chrome)
- [TV Tropes: run and gun](https://tvtropes.org/pmwiki/pmwiki.php/Main/RunAndGun)
