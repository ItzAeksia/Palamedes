# Third-person shooter

> **Also called:** TPS, third-person shooting game, TPP shooter, over-the-shoulder shooter, behind-view shooter
> **You might say:** "a game like Gears of War", "shooting where you can see your character's back", "hide behind a wall, pop out and shoot", "the camera sits over the shoulder"
> **Games like this:** Gears of War, Max Payne, Splatoon, Warframe
> **Not quite this?** You see through the character's eyes: *First-person shooter*. Shooting is only one part, with lots of climbing and puzzles: *Action-adventure*. Shooting to collect ever better gear: *Looter shooter*. Seen from high above: *Top-down / twin-stick shooter*.

**In one sentence:** the camera follows behind your character while you move, take shelter and shoot.

**How hard for one person:** 3 out of 5 for a few short levels with free or bought characters. 5 out of 5 for a big online one.

## What the player keeps doing

Enter an area → find a safe spot → aim and shoot → move as enemies close in → clear the fight → collect ammunition → push on.

The fun is **choosing when to stay hidden and when to move**.

## What it needs

**Must have**
- Running, turning and a camera that feel smooth
- One gun whose shots land where the crosshair (aiming mark) says
- Character animations: run, aim, fire, hurt and fall
- Enemies that warn before attacking
- Cover you can trust, health and quick restarts

**Add later**
- A snap-to-cover button, a roll and a shoulder swap
- More guns and enemy types
- A companion or co-op

**Skip at first**
- Open worlds
- Climbing and vehicles
- Public online matches

## The camera and the gun

Your eyes are behind the character, but the gun is in their hands. An engineer who worked on one [explains the clash](https://gamedeveloper.com/design/opinion-adventures-with-guns-in-a-third-person-shooter): the crosshair and the barrel do not see the same things.

| Problem | What to ask for |
|---|---|
| Shots miss what the crosshair is on | Aim from the camera at the crosshair first |
| I can shoot through my own cover | Also check the path from the gun barrel |
| My character blocks the view | Place them to one side, and let players swap sides |
| A wall fills the screen | Move the camera in, or fade what is in the way |
| It makes me feel sick | Less camera shake, and settings for view width and turning speed |

**From a real game:** Gears of War did not invent hiding behind things. Epic designer Lee Perry saw the cover system in an older game, Kill Switch, and [showed it to Cliff Bleszinski](https://kotaku.com/how-cover-shaped-gamings-last-decade-5452654). Kill Switch had not sold well, so it was a risk, but cover became a big part of Gears.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Hits to beat a basic enemy | 3 to 5 |
| Enemies in one fight | 3 to 6 |
| Weapons | 1, then 3 |
| One fight | 1 to 3 minutes |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want a cover system" | Finding edges, new animations, camera changes and enemies that use it too | Large |
| "I want to switch to first-person" | A second camera, hands and testing of every level twice | Medium to large |
| "I want to dress up my character" | You see them all the time, so it pays off. Each outfit must fit every movement | Medium |
| "I want smarter enemies" | Flanking (coming round the side) and finding their own cover | Medium to large |
| "I want to play with friends" | Online sharing of movement and hits, and cheat protection | Large |
| "I want climbing and jumping" | It heads towards *Action-adventure* | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the camera behave?** Test tight rooms, corners and doorways.
2. **Do shots go where aimed?** Test close, far and from behind cover.
3. **Does shooting feel strong?** Add sound, flash, kickback and enemy flinching.
4. **Is there a reason to move?** Add enemies that rush, flank or throw things.
5. **Is movement snappy?** Don't let animations delay the buttons.
6. **Can you read the fight?** Make cover, enemies and danger stand out.

## What usually goes wrong

- **The camera is an afterthought.** It decides how wide rooms and doors must be.
- **Stop and wait.** If hiding is always safest, fights become dull.
- **Sticky cover.** The character grabs a wall by mistake. Let players leave easily.
- **Too much animation.** A realistic but slow turn feels like lag (delay).

## Art, sound and technical needs

- **Art:** the main character is on screen constantly, so spend effort there. Cover should look like cover.
- **Sound:** gun, hits, empty clip, footsteps and enemy shouts.
- **Technical:** start from a ready-made 3D engine (game-making toolkit) and its character controller (the code that moves a character). Real gun names and likenesses may need permission.

## The smallest version worth making

One yard, a few crates, one character, one gun, three enemies and a restart.

## Mixes well with

Survival horror, Looter shooter, Stealth, Action-adventure, Battle royale

## Copy and paste this

> Help me make a small single-player third-person shooter for [computer/phone/console] using an existing engine. Use plain blocks first. Get the camera, movement and one gun right in a test room, so shots land where the crosshair is and can't pass through walls. Then add one enemy. Don't add a cover button or online play until I say shooting is fun.

## Sources

- [Wikipedia: third-person shooter](https://en.wikipedia.org/wiki/Third-person_shooter)
- [Game Developer: guns in a third-person shooter](https://gamedeveloper.com/design/opinion-adventures-with-guns-in-a-third-person-shooter)
- [Kotaku: how cover shaped a decade](https://kotaku.com/how-cover-shaped-gamings-last-decade-5452654)
- [Game Developer: common third-person camera problems](https://gamedeveloper.com/design/third-person-camera-view-in-games---a-record-of-the-most-common-problems-in-modern-games-solutions-taken-from-new-and-retro-games)
