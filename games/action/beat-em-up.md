# Beat 'em up

> **Also called:** brawler, scrolling beat 'em up, belt scroller, belt-scroll action, side-scrolling fighting game, beat 'em all, street fighting game
> **You might say:** "a game like Streets of Rage", "walk along the street punching gangs", "like a fighting game but you go through levels and there are loads of bad guys"
> **Games like this:** Final Fight, Double Dragon, Streets of Rage 4, River City Girls
> **Not quite this?** One against one in an arena: *2D fighter*. Fast weapon fighting in 3D: *Hack and slash*. Hundreds of soldiers on a battlefield: *Crowd battler*. Levels, gear and grinding: *Side-scrolling action RPG*.

**In one sentence:** you walk through levels and fight groups of enemies with punches, kicks, throws and weapons.

**How hard for one person:** 3 out of 5. The rules are simple, but every fighter needs many animations. Online play pushes it to 4 or more.

## What the player keeps doing

Walk on → a group appears → fight them off → grab food or weapons → move on → face a boss.

In many of these games the floor has **depth**: you can walk up and down the screen as well as left and right. That is what "belt scroller" means. Choose this or a flat line early.

## What it needs

**Must have**
- One hero with a punch combo (a chain of hits), jump attack and throw
- Hits that stagger enemies, with sound and a tiny pause
- Three or four enemy kinds that behave differently
- A screen that locks during fights, then says "go"
- Health, food pickups, checkpoints and one boss

**Add later**
- More heroes, each playing differently
- Weapons to pick up and things to smash
- Two players on the same device

**Skip at first**
- Online play
- Stories
- Dozens of moves

## Fighting a crowd fairly

| Problem | What to ask for |
|---|---|
| Everyone hits me at once | Let only one or two attack at a time, while others move around |
| I can't see the attack coming | A clear wind-up pose and sound before each attack |
| I get hit from off screen | Enemies must step into view before attacking |
| My punches miss by a hair | Make up-and-down reach a bit generous |
| I'm surrounded and helpless | A special move that clears space, with a cost |

A [Game Developer article on close combat](https://gamedeveloper.com/design/enemy-design-and-enemy-ai-for-melee-combat-systems) shows that many games do this.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Enemies on screen | 3 to 5 |
| Enemies attacking at once | 1 or 2 |
| Hits to beat a basic enemy | 4 to 6 |
| Length of one level | 4 to 6 minutes |

**From a real game:** a designer of Streets of Rage 4 [said](https://www.nintendolife.com/news/2020/12/feature_the_making_of_streets_of_rage_4_by_the_people_who_made_it_happen) the team capped enemies at five on screen on easy, normal and hard.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more combos" | New animations and timing, then balance checks | Medium |
| "I want another character" | A whole set of animations and moves | Large |
| "I want to play with a friend" | Same device means shared camera and more enemies. Online means keeping two games in step | Medium to large |
| "I want weapons" | Pickups with their own swings and breaking | Medium |
| "I want to level up" | A few unlockable moves is modest. Full gear and stats is another type | Medium to large |
| "I want smarter enemies" | Better positioning and timing, not only more health | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do hits land with force?** Add a short pause, shove, flash and thud.
2. **Do buttons respond at once?** Shorten slow wind-ups on the player's attacks.
3. **Can the player line up hits?** Add shadows and forgiving depth.
4. **Is every hit on them fair?** Add warnings and limit attackers.
5. **Is every fight the same?** Mix enemy types, hazards and objects.
6. **Is it too long?** Cut health bars and weak sections before adding more.

## What usually goes wrong

- **One best move.** Players spam it and ignore the rest. Give enemies answers to it.
- **Repetition.** The same crowd in street after street gets boring.
- **Sponge enemies.** Huge health makes fights slow, not hard.
- **Lost in the crowd.** Players can't find themselves. Use outlines, markers or bright colours.
- **Harsh restarts.** Sending players back to the very start puts many off.

## Art, sound and technical needs

- **Art:** idle, walk, several attacks, hurt, fall and get up, for every fighter. This is most of the work.
- **Sound:** varied hits and lively music.
- **Technical:** draw characters lower on screen in front of those higher up. Keep attack boxes and hurt boxes visible while testing.

## The smallest version worth making

One hero, a three-hit combo, a throw, two enemy types, one street with three fights and one simple boss.

## Mixes well with

Side-scrolling action RPG, 2D platformer, Action roguelite, Co-op chaos game, Hack and slash

## Copy and paste this

> Help me make a 2D beat 'em up for [phone/computer]. Start with one hero and one enemy in a plain room with up-and-down movement. Make a three-hit combo and a throw feel great before adding more. Only let two enemies attack at once, and give each attack a warning. Use boxes for art until I say the fighting feels good.

## Sources

- [Nintendo Life: the making of Streets of Rage 4](https://www.nintendolife.com/news/2020/12/feature_the_making_of_streets_of_rage_4_by_the_people_who_made_it_happen)
- [Game Developer: enemy design for close combat](https://gamedeveloper.com/design/enemy-design-and-enemy-ai-for-melee-combat-systems)
- [Game Developer: hitboxes in Wulverblade](https://www.gamedeveloper.com/design/designing-great-hitboxes-for-a-2d-beat--em-up-with-swords-and-shields)
- [Wikipedia article on beat 'em ups, via Wikiwand](https://wikiwand.com/en/Beat_'em_up)
