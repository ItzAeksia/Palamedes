# 2D fighter

> **Also called:** fighting game, 2D fighting game, versus fighting game, one-on-one fighter, traditional fighter
> **You might say:** "a game like Street Fighter", "two characters fight until one health bar is empty", "me against my friend with punches, kicks and fireballs", "choose your fighter and battle one on one"
> **Games like this:** Street Fighter, Mortal Kombat, Guilty Gear, Skullgirls
> **Not quite this?** Fighters move round each other in full 3D: *3D fighter*. Knocking people off a stage: *Platform fighter*. Walking through levels beating gangs: *Beat 'em up*.

**In one sentence:** two fighters, seen from the side, use attacks, blocks and timing to empty each other's health bar.

**How hard for one person:** 4 out of 5 for a small one, because every fighter needs many animations and careful balance. Online play makes it 5.

## What the player keeps doing

Pick a fighter → judge the distance → attack, block or jump → punish a mistake → win the round → play again or pick another.

The heart is **reading the other person**.

## What it needs

**Must have**
- Walking, jumping, crouching and blocking
- A few attacks that are clearly fast, slow, high or low
- A throw, to beat blocking
- Health bars, rounds and a timer
- A computer opponent and two players on one device
- A training room showing hit areas

**Add later**
- Special moves, combos and a power bar
- More fighters and stages
- Tutorials, a story mode and replays

**Skip at first**
- A large cast
- Online play
- Very long combos

## Make it easy to start

| Problem | What to ask for |
|---|---|
| I can't do the special moves | A one-button option, or a more forgiving timing window |
| My button press was ignored | Remember it for a moment |
| I don't know why I lost | Show what hit and how to block it |
| I have no one to play | A computer opponent with levels, and solo modes |

**From a real game:** Street Fighter II's lead designer, Akira Nishitani, [explained](https://gamedeveloper.com/business/-i-street-fighter-ii-i-designer-opens-up-about-the-cancelling-bug-) that a change meant to make special moves easier also let players cut a normal attack short with a special one. The team found it interesting and kept it.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Fighters in the first version | 2 |
| Attacks each | 4 to 6, plus a throw |
| Round length | 60 to 99 seconds |
| Hits to win a round | 8 to 15 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more characters" | A full set of art, moves and balance against everyone | Large |
| "I want combos" | Rules for which moves link, plus limits so they can't go forever | Medium to large |
| "I want to play online" | Netcode (how two devices stay in step) built to hide delay | Large |
| "I want super moves" | A meter, an effect and balance | Medium |
| "I want easier controls" | A simple button layout that stays fair | Medium |
| "I want real fighters" | You usually need permission to use real people or others' characters | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do buttons answer instantly and reliably?** Fix input first.
2. **Do hits feel solid?** Add a tiny freeze, sparks, sound and recoil.
3. **Is there an unbeatable move?** Make it slower or leave it open afterwards.
4. **Can a beginner block and fight back?** Improve teaching and warnings.
5. **Do fighters differ?** Give each a clear strength and weakness.
6. **Is there enough for one player?** Add an arcade ladder or challenges.

## What usually goes wrong

- **Too many fighters too early**, all half-finished.
- **Endless combos** that leave the other player watching.
- **Online added last.** Rollback netcode (guessing the other player's input, then correcting) is [far cheaper if planned early](https://words.infil.net/w02-netcode-p5.html).
- **Beginners get crushed** with no way to learn. A [GamesBeat article](https://gamesbeat.com/making-an-accessible-fighting-game/) suggests an always-available tutorial and solo modes.
- **Art that can't be finished.** Hand-drawn frames add up fast.

## Art, sound and technical needs

- **Art:** idle, walk, crouch, jump, block, hurt, fall and every attack. Readable poses matter more than detail.
- **Sound:** different sounds for hits, blocks and specials, plus an announcer if wanted.
- **Technical:** count time in frames (single screen updates), and keep every move's timing and hit areas in data files.

## The smallest version worth making

Two fighters sharing one body but with different moves, one stage, blocking, a throw, one special each, best of three and local two-player.

## Mixes well with

Platform fighter, Beat 'em up, Boss rush, Action roguelite

## Copy and paste this

> Help me make a small 2D fighting game for [computer/console/phone]. Start with two box-shaped fighters on a flat stage: walk, jump, block, light hit, heavy hit and throw. Show hit areas and frame timing in a test mode. Keep move data in one place. I [do/don't] want online play later, so tell me now what that changes.

## Sources

- [Game Developer: Street Fighter II's cancelling](https://gamedeveloper.com/business/-i-street-fighter-ii-i-designer-opens-up-about-the-cancelling-bug-)
- [Infil: netcode in fighting games](https://words.infil.net/w02-netcode-p5.html)
- [GamesBeat: making an accessible fighting game](https://gamesbeat.com/making-an-accessible-fighting-game/)
- [Wikipedia: fighting game](https://en.wikipedia.org/wiki/Fighting_game)
