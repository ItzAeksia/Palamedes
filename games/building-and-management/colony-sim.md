# Colony sim

> **Also called:** colony simulator, colony management game, colony builder, colony survival game, settler management sim, RimWorld-like, Dwarf Fortress-like
> **You might say:** "a game like RimWorld", "little people who live their own lives and I give them jobs", "I want to look after a group and watch what happens to them"
> **Games like this:** RimWorld, Dwarf Fortress, Oxygen Not Included, Going Medieval
> **Not quite this?** Growing a whole town where people are mostly numbers: *City builder*. You are one person gathering and building: *Survival crafting*. Following one household's lives and friendships: *Life sim*. Mostly walls and defences: *Base building*.

**In one sentence:** you guide a small group of people with their own needs and moods, telling them what needs doing while they decide much of how they live.

**How hard for one person:** 4 out of 5 for a small one. The people's choices affect each other in ways that are hard to test. A deep one can take years.

## What the player keeps doing

Mark jobs to do → watch people carry them out → meet needs such as food and sleep → something goes wrong → cope → grow → face a bigger problem.

The fun is **the stories that happen to people you have come to know**.

## What it needs

**Must have**
- A small map you can dig, build or gather on
- Three to ten people with names
- A job list they pick from, with priorities the player can set
- A few needs and a mood
- Clear messages saying who is in trouble and why
- Events, pause, speed control and saving

**Add later**
- Skills and likes or dislikes
- Friendships, quarrels and memories
- Visitors, raids, weather and illness

**Skip at first**
- Many floors or height levels
- A huge world to travel

## Make people readable

A rich inner life is wasted if nobody notices it. A developer of the game Maia said [showing information to the player was the biggest difficulty](https://www.pcgamer.com/games/strategy/the-challenges-of-developing-the-colony-sim-from-dungeon-keeper-to-dwarf-fortress-and-beyond/). For every new need or feeling, decide how the player will see it: an icon, an action, a short line of text.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Starting people | 3 |
| Needs | Food, sleep and mood |
| Job types | 5 |
| One in-game day | 5 to 10 minutes |
| Calm time before the first trouble | 2 days |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want them to have personalities" | A few traits that change choices is manageable. Deep memories are not | Medium to large |
| "I want them to make friends" | Opinions of each other, reasons for them and a way to show it | Medium |
| "I want enemies to attack" | Combat, injury, defences and fair warning | Large |
| "I want more jobs" | A new item and place, plus changes to how people choose work | Medium |
| "I want hundreds of people" | Route finding for each one can slow the game badly. Test early | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do people do sensible things?** Fix idling, getting stuck and ignoring food.
2. **Can you tell why?** Clicking a person should show their job and worries.
3. **Is it fiddly?** Add priorities, repeat orders and select-all tools.
4. **Do stories appear?** Give traits and events that people react to differently.
5. **Is there breathing space?** Follow trouble with calm, then raise the stakes.
6. **Are losses fair?** Warn first and leave a chance to recover.

## What usually goes wrong

- **Drowning in detail.** Tynan Sylvester, maker of RimWorld, named [getting lost in your own complexity](https://www.pcgamer.com/games/strategy/the-challenges-of-developing-the-colony-sim-from-dungeon-keeper-to-dwarf-fortress-and-beyond/) as the main design danger.
- **Stuck workers.** Someone walls themselves in, or two jobs wait on each other.
- **Constant babysitting.** The player should set plans, not click every action.
- **Late slowdown.** More people and items mean more to work out. Some Oxygen Not Included players [report bad slowdown late on](https://forums.kleientertainment.com/forums/topic/132991-terrible-performance-in-late-game-and-how-to-prioritize-projects-and-mitigate-issues/).
- **Grim themes.** Death, injury and drink can upset people or raise the age rating. Decide the tone early.

**From a real game:** in Dwarf Fortress, cats were getting ill in taverns. Co-creator Tarn Adams explained that [they walked through spilt drink and licked it off their feet](https://www.pcgamer.com/how-cats-get-drunk-in-dwarf-fortress-and-why-its-creators-havent-figured-out-time-travel-yet), and a full dose was treated as a whole mug. Simple rules can combine oddly.

## Art, sound and technical needs

- **Art:** simple figures are fine. Jobs, needs and danger must be clear at a glance.
- **Sound:** work noises, a warning for trouble and calm music.
- **Technical:** separate "what needs doing" from "who does it". Keep needs, jobs and items in data files (lists outside the code).

## The smallest version worth making

One small flat map, three named people, hunger and sleep, chopping, building and farming, one kind of trouble and a goal of surviving ten days.

## Mixes well with

Survival crafting, Base building, City builder, Tower defence, Traditional roguelike

## Copy and paste this

> Help me make a colony sim for [computer/phone/browser] set in [place]. Start with a small flat map, three named people, hunger, sleep and three jobs with priorities. Use plain shapes. Clicking a person must show what they're doing and why. Keep job and need numbers in data files. Give me a plan first, and warn me what will run slowly with more people.

## Sources

- [The challenges of making colony sims, PC Gamer](https://www.pcgamer.com/games/strategy/the-challenges-of-developing-the-colony-sim-from-dungeon-keeper-to-dwarf-fortress-and-beyond/)
- [How cats got drunk in Dwarf Fortress, PC Gamer](https://www.pcgamer.com/how-cats-get-drunk-in-dwarf-fortress-and-why-its-creators-havent-figured-out-time-travel-yet)
- [Talk summary on how RimWorld was designed, Game Developer](https://gamedeveloper.com/design/video-how-i-rimworld-i-found-success-through-ridiculous-contrarian-design)
- [Players discussing late-game slowdown, Klei forums](https://forums.kleientertainment.com/forums/topic/132991-terrible-performance-in-late-game-and-how-to-prioritize-projects-and-mitigate-issues/)
