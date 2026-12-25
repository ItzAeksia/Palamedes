# Precision platformer

> **Also called:** precision platform game, hardcore platformer, masocore platformer, rage platformer, kaizo (very hard fan-made style), platform hell
> **You might say:** "a game like Super Meat Boy", "really hard jumping where you die loads and restart straight away", "tiny levels packed with spikes and saws", "a platformer that makes you want to throw your phone"
> **Games like this:** Super Meat Boy, Celeste, N++, I Wanna Be the Guy
> **Not quite this?** Gentler running and jumping: *2D platformer*. Thinking matters more than timing: *Puzzle platformer*. One big connected map with new moves: *Metroidvania*. Only the big fights: *Boss rush*.

**In one sentence:** short, very hard jumping challenges where you die often, restart at once and slowly get it right.

**How hard for one person:** 3 out of 5. Controls must be exact and levels need much testing. Online leaderboards or level sharing make it 4.

## What the player keeps doing

Look at the room → try it → die → restart at once → change one small thing → get a bit further → finish → face a harder room.

Every death should feel like the player's own mistake.

## What it needs

**Must have**
- Controls that do exactly the same thing every time
- Restart in well under a second, with no lives to run out
- Short rooms where the goal is easy to see
- Dangers whose edges are clear and fair
- A small, steady climb in difficulty

**Add later**
- Harder versions of levels for experts
- Timers, medals and collectables in risky places
- Replays or a ghost of an earlier run
- Help settings, such as slower speed or extra checkpoints

**Skip at first**
- A long story
- A level editor or online rankings

## Keeping hard fair

| Problem | What to ask for |
|---|---|
| I pressed jump and nothing happened | Still allow a press that's a split second early or late |
| That spike didn't touch me | Make the danger area a bit smaller than the picture |
| I didn't know it was there | Show the whole challenge before it can hurt |
| I keep redoing the easy part | Shorter rooms or a checkpoint before the hard part |
| I'm stuck for good | A way to skip, or help settings |

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Time to restart | Under half a second |
| One room, played without mistakes | 5 to 20 seconds |
| New ideas per room | 1 |
| Rooms in the first version | 15 to 20 |

**From a real game:** in Super Meat Boy, finishing a level plays back your attempts all at once, including every failed one. The makers say [this made dying feel rewarding](https://gamedeveloper.com/audio/postmortem-team-meat-s-i-super-meat-boy-i-), because players could see they were improving.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more levels" | Small rooms are quick to build but slow to test | Medium |
| "Make it harder" | Better made challenges, ideally optional ones | Medium |
| "Add an easy mode" | Slower speed or extra jumps. Levels stay the same | Small to medium |
| "I want a new move" | Old levels may break or become too easy | Medium to large |
| "I want to race my friend's ghost" | Recording and replaying runs. Sharing them online needs a server | Medium to large |
| "I want players to make levels" | An editor, saving, sharing, and checking a level can be beaten | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do the controls obey every time?** Fix missed or late button presses.
2. **Is restarting instant?** Cut death animations and loading.
3. **Can the player see why they died?** Make dangers and their edges clearer.
4. **Is there a sudden wall?** Find where people give up and add an easier step.
5. **Does each room ask something new?** Cut rooms that repeat.
6. **Is success rewarded?** Add a time, a medal or a replay.

## What usually goes wrong

- **Slow punishment.** Super Meat Boy's co-maker Edmund McMillen [argues that heavy penalties cause frustration](https://gamedeveloper.com/pc/-i-super-meat-boy-i-s-mcmillen-explains-why-so-hard-), so the game uses tiny levels and near-instant restarts.
- **No learning curve.** One writer on kaizo games says [newcomers are shut out](https://www.gamedeveloper.com/design/an-examination-into-kaizo-design), partly when needed tricks are never taught.
- **Hidden traps** that can only be learned by dying.
- **The maker is too good.** Watch a new person play.

## Art, sound and technical needs

- **Art:** simple and very clear. Danger should look like danger at a glance.
- **Sound:** short jump, death and finish sounds. Keep the music playing through restarts.
- **Technical:** movement must not change when the game runs faster or slower. Keep timing numbers together. Test with a keyboard or controller. Touch screens make exact jumps much harder.

## The smallest version worth making

One character, a jump and a wall jump, spikes, instant restart and ten short rooms.

## Mixes well with

2D platformer, 3D platformer, Metroidvania, Boss rush, Action roguelite

## Copy and paste this

> Help me make a precision platformer for [computer/console/phone]. Start with one test room using plain shapes: a tight jump, a wall jump, spikes and an instant restart. Forgive slightly early or late presses, and make movement behave the same at any frame rate (how many pictures show each second). Don't build levels until I say the controls feel right.

## Sources

- [Game Developer: McMillen on why Super Meat Boy is hard](https://gamedeveloper.com/pc/-i-super-meat-boy-i-s-mcmillen-explains-why-so-hard-)
- [Game Developer: Super Meat Boy postmortem](https://gamedeveloper.com/audio/postmortem-team-meat-s-i-super-meat-boy-i-)
- [Game Developer: looking into kaizo design](https://www.gamedeveloper.com/design/an-examination-into-kaizo-design)
- [Wikipedia: masocore](https://en.wikipedia.org/wiki/Masocore)
- [TV Tropes: platform hell](https://tvtropes.org/pmwiki/pmwiki.php/Main/PlatformHell)
