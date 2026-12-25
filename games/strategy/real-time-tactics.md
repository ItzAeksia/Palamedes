# Real-time tactics

> **Also called:** RTT, real-time tactical game, squad tactics game, real-time tactical simulation, stealth tactics (when sneaking is the focus)
> **You might say:** "a game like Commandos", "command a small squad without building a base", "big battles where I place my troops and charge", "I want to pause, give everyone orders and watch it happen"
> **Games like this:** Commandos, Myth: The Fallen Lords, Shadow Tactics, Desperados III
> **Not quite this?** Gathering resources and building a base: *Real-time strategy*. Waiting for turns on a grid: *Turn-based tactics*. Sneaking as one character: *Stealth*. You pick troops and they fight by themselves: *Auto-battler*.

**In one sentence:** you command the units you're given, in battles that keep moving, and win with position and timing rather than by building more.

**How hard for one person:** 4 out of 5. Units finding their way and enemies behaving well are hard. Online play adds much more.

## What the player keeps doing

Study the ground → place your units → give orders → watch and adjust → use a special skill at the right moment → win or retry with a new plan.

There are two main shapes. **Battles** move groups of soldiers in formation. **Squad stealth** controls a few experts sneaking past guards. Ask which they want.

## What it needs

**Must have**
- Easy selecting and ordering
- Units that walk round walls and each other
- Ground that matters, such as cover or high places
- Different unit strengths and weaknesses
- Clear signs of who sees, hears or attacks whom

**Add later**
- A pause for giving orders
- Morale, meaning troops can lose heart and run
- Weather, more units and a campaign (a chain of missions)

**Skip at first**
- Online play
- Hundreds of units
- A free camera you can spin in every direction

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Units you control | 3 heroes, or 4 small groups |
| Unit types | 3 |
| One mission | 10 to 20 minutes |
| Speeds | Pause, normal and slow |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want to pause and plan" | Queue orders, then run them together | Medium |
| "I want hundreds of soldiers" | Speed work, group movement and readable art | Large |
| "I want smarter enemies" | Guards that search, call help or go round your side | Medium to large |
| "I want quicksave" | Saving everything mid-battle, loading fast | Medium |
| "I want base building" | It becomes a *Real-time strategy* game | Large |
| "I want to play against friends" | Keeping both screens in step online | Large |

**From a real game:** Shadow Tactics has a quicksave. Its makers reported that loading once took 50 to 60 seconds on console, and they [cut it to 3 seconds at worst](https://gamedeveloper.com/business/postmortem-mimimi-s-i-shadow-tactics-blades-of-the-shogun-i-). Make trying again quick.

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do units do what you asked?** Fix unit routes, and confirm orders with a marker and sound.
2. **Can you see the danger?** Show view cones (the area a guard can see) and attack ranges.
3. **Is it too frantic?** Add pause or slow time.
4. **Is one plan always best?** Give enemies and ground clear counters.
5. **Do you understand why you lost?** Show what spotted or hit you.
6. **Do battles differ?** New goals such as rescue, hold or escape.

## What usually goes wrong

- **Too much to click at once.** Units should defend themselves sensibly.
- **Units getting stuck.** Bungie, maker of Myth, reported its path-finding worked for most cases and accepted the rest.
- **Unfair surprises.** Guards who see through walls ruin planning.
- **Luck in a retry game.** If players reload until lucky, randomness loses its point.

## Art, sound and technical needs

- **Art:** units must be told apart when small. Use shapes as well as colours.
- **Sound:** spoken or distinct replies to orders, and alarms when spotted.
- **Technical:** build path-finding first. Keep unit numbers in files you can edit. On a phone, use tap to select, tap to move and a large pause button.

Real armies, weapons and vehicles under brand names may need permission, and real wars deserve care.

## The smallest version worth making

One map, three units with one skill each, one enemy type that patrols, a pause and a single goal.

## Mixes well with

Stealth, Tactical RPG, Wargame, Grand strategy, Tower defence

## Copy and paste this

> Help me make a real-time tactics game for [phone/computer], about [squad stealth/army battles]. No base building. Start with one test map, three units, tap or click orders, walking round walls and a pause that lets me queue orders. Use plain shapes, and keep unit numbers in one file. Plan first.

## Sources

- [Real-time tactics, Wikipedia](https://en.wikipedia.org/wiki/Real-time_tactics)
- [Shadow Tactics postmortem by Mimimi](https://gamedeveloper.com/business/postmortem-mimimi-s-i-shadow-tactics-blades-of-the-shogun-i-)
- [Designing Desperados III](https://gamedeveloper.com/design/designing-the-real-time-stealth-and-combat-of-i-desperados-iii-i-)
- [Bungie's postmortem on Myth](https://www.gamedeveloper.com/design/postmortem-bungie-s-i-myth-the-fallen-lords-i-)
