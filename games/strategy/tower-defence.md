# Tower defence

> **Also called:** tower defense, TD, TD game, base defence, lane defence, maze TD
> **You might say:** "a game like Bloons", "like Plants vs Zombies", "put down turrets to stop the baddies reaching my house", "enemies walk along a path and my guys shoot them"
> **Games like this:** Plants vs. Zombies, Kingdom Rush, Bloons TD 6
> **Not quite this?** Building your own walls and home to survive attacks: *Base building*. Making an army and moving it around: *Real-time strategy*. Picking a team that then fights by itself: *Auto-battler*.

**In one sentence:** enemies try to get from one place to another, and you stop them by placing and upgrading defences that attack on their own.

**How hard for one person:** 2 out of 5. The rules are simple and the art can be small. The slow part is balancing, which means making every tower worth using. Playing against others online makes it a 4.

## What the player keeps doing

See what's coming → spend money on towers → watch the wave (a group of enemies) → earn money → upgrade or move → face a tougher wave.

The fun is **making a plan and then seeing whether it works.**

## What it needs

**Must have**
- A path or lanes, and something to protect with a limited number of lives
- Three or four towers that do clearly different jobs
- Money from beating enemies, so there is always a choice to make
- A preview of the next wave
- Pause, a faster speed and quick restart

**Add later**
- Tower upgrades that branch into two paths
- A hero you move yourself
- A level map with stars to earn
- Harder modes

**Skip at first**
- Dozens of towers
- Mazes the player builds (the game must stop them blocking the way completely)
- Playing against other people
- 3D

## Pick the kind of path

| Kind | What happens | Good to know |
|---|---|---|
| Fixed path | Enemies follow a road, towers go beside it | Easiest to make and balance |
| Lanes | Enemies come down straight rows | Very easy to read on a phone |
| Mazing | Your towers are the walls | Deep, but much harder to get right |

## Starting numbers

| Thing | Start with |
|---|---|
| Waves in a level | 10 |
| Towers in the first version | 3 |
| Lives | 20 |
| Time between waves | A button to start early |

These are only guesses to begin testing from.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more towers" | Each needs a job no other tower does, or it's just noise | Medium |
| "I want upgrades" | New numbers and pictures, then balancing again | Medium |
| "I want a boss" | A tough enemy, ideally with a trick that changes your plan | Medium |
| "I want endless mode" | Waves made by rules that keep getting stronger. Check it can't be won forever | Small to medium |
| "I want to be the attacker" | Called tower offence. The controls, enemy brains and levels all change | Large |
| "I want to play against friends" | Sending enemies at each other online needs a server (a computer that runs the match) | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can you tell what's happening?** Show tower range, enemy health and what is slowed or burning.
2. **Is there a real choice?** If one tower always wins, weaken it or give another a job.
3. **Is waiting boring?** Add fast speed and an early-wave button that pays extra.
4. **Do hits feel good?** Add projectiles, small bursts, sounds and coins popping out.
5. **Does each level ask something new?** Change the path, building spots or enemy mix.
6. **Is losing understandable?** Show which enemies got through, and let them retry fast.

## What usually goes wrong

- **One winning strategy.** Test by building only one tower type. It shouldn't beat everything.
- **Only one tower can beat an enemy.** That tests memory, not planning. Give two or three answers.
- **Too much text at the start.** Let the player place one tower and watch it work.
- **Money snowballs.** Once rich, nothing matters. Keep upgrades worth saving for.
- **Too big for the screen.** If the player must scroll, they miss things. Fit the whole map at first.

**From a real game:** while testing Plants vs. Zombies, some players didn't realise plants belonged on the left. Its maker added [hints that only appear when someone is getting it wrong](https://gamedeveloper.com/design/gdc-2012-10-tutorial-tips-from-i-plants-vs-zombies-i-creator-george-fan), so others aren't interrupted.

## Art, sound and technical needs

- **Art:** enemies must be told apart at a glance, by shape as well as colour.
- **Sound:** many towers firing at once gets loud. Limit how many sounds play together.
- **Technical:** keep towers, enemies and waves in data files (plain lists you can edit). Reuse projectiles rather than making new ones, or a busy screen may stutter.

## The smallest version worth making

One map, one path, three towers, three enemy types, ten waves, lives, money and a win screen. Use coloured shapes until choosing where to build feels interesting.

## Mixes well with

Roguelike deck-builder, Base building, Auto-battler, Action RPG, Merge game

## Copy and paste this

> Help me make a tower defence game for [phone/computer/browser]. Start with one map, a fixed path, three towers with different jobs, three enemy types and ten waves. Keep all tower, enemy and wave numbers in one data file. Use plain shapes. Include pause, double speed and tower range circles. Tell me how to test whether one tower is too strong.

## Sources

- [Tower defence, Wikipedia](https://en.wikipedia.org/wiki/Tower_defense)
- [George Fan on teaching players in Plants vs. Zombies](https://gamedeveloper.com/design/gdc-2012-10-tutorial-tips-from-i-plants-vs-zombies-i-creator-george-fan)
- [The maker of Defender's Quest on designing tower defence](https://gamedeveloper.com/design/optimizing-tower-defense-for-focus-and-thinking---defender-s-quest)
