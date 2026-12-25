# City builder

> **Also called:** city-building game, town builder, village builder, settlement builder, city sim, city management game, construction and management sim (a wider family)
> **You might say:** "a game like SimCity", "like Cities: Skylines", "I lay down roads and houses and watch people move in"
> **Games like this:** SimCity, Cities: Skylines, Townscaper, Frostpunk
> **Not quite this?** Caring about each person and their moods: *Colony sim*. Running a company for profit: *Tycoon / business sim*. Building walls to survive attacks: *Base building*. Mainly moving goods and passengers: *Transport and logistics*.

**In one sentence:** you place buildings and roads, people and money follow, and you keep fixing the next problem as the town grows.

**How hard for one person:** 3 out of 5 for a small or relaxed one. A deep city with thousands of people and traffic is 5. Online shared cities add a lot.

## What the player keeps doing

Place something → people and money change → a shortage or complaint appears → fix it → unlock new buildings → grow → meet the next problem.

The fun is **watching something you made come alive**.

## What it needs

**Must have**
- A map, a way to place and remove things, and a camera that moves and zooms
- Homes, workplaces and one or two needs, such as food and power
- Clear reasons shown when something goes wrong
- Money or materials that limit building
- Pause, speed control and saving

**Add later**
- Happiness, pollution, taxes and services
- Seasons or disasters
- Decorations and goals for each map

**Skip at first**
- Every citizen walking a full daily routine
- Hills, rivers and bridges
- Trade between cities

## Decide what kind of pressure

| Style | What keeps it interesting |
|---|---|
| Relaxed | Making pretty places, with no way to lose |
| Management | Balancing money and needs |
| Survival | Winter, hunger or cold that can end the town |

Ask which the player wants. A relaxed builder given disasters and debts can feel like homework.

**From a real game:** Will Wright was making a helicopter bombing game, Raid on Bungeling Bay, and found he [enjoyed designing its islands more than playing it](https://en.wikipedia.org/wiki/SimCity_(1989_video_game)). That led towards SimCity, which publishers doubted because it could not be won or lost.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Map | 40 by 40 squares |
| Building types | 6 |
| Resources to track | Money and 2 others |
| First new unlock | Within 3 minutes |
| Refund for removing a building | Most or all of the cost |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more buildings" | A new picture is small. A new job for it in the city is more | Small to medium |
| "I want to see people walking" | A few for show is easy. Real people with homes and jobs is heavy work | Small to large |
| "I want traffic" | Route finding, jams and roads that players can fix | Large |
| "I want disasters" | Damage, warnings, repair and an option to turn them off | Medium |
| "I want a bigger map" | The game may slow down badly. Test speed early | Medium to large |
| "I want to visit friends' towns" | Accounts, online saving and checks on what is shared | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is building easy?** Drag to lay roads, show a preview and allow undo.
2. **Is it clear why something is wrong?** Point at the building and say what it lacks.
3. **Is there a next goal?** Unlock something at each population step.
4. **Does the town look alive?** Add smoke, lights, small movement and sounds.
5. **Is the late game dull?** Add new needs, seasons or a map with a different problem.
6. **Is waiting long?** Add faster speeds or raise income.

## What usually goes wrong

- **A solved city.** Once money only goes up, there is nothing to do. A maker of Against the Storm [said](https://gamedeveloper.com/business/how-against-the-storm-managed-to-mix-city-building-and-roguelite-play) a stable city must be shaken up or players get bored. That game ends each settlement and starts another.
- **Hidden rules.** A house empties and nobody knows why.
- **Slowdown.** It runs well with 50 people and crawls with 5,000.
- **Copying the giants.** Pick one small idea rather than a whole modern city.

## Art, sound and technical needs

- **Art:** buildings must be recognisable when tiny. A grid keeps drawing simple.
- **Sound:** placing, removing, warnings, a gentle town background and calm music.
- **Technical:** update the city a few times a second, not every frame (screen redraw). Keep building costs and effects in data files.

## The smallest version worth making

A small grid with roads, houses, one workplace and one food source, money that goes up and down, and a goal of 50 people.

## Mixes well with

Survival crafting, Action roguelite, Tower defence, Factory / automation, Cosy game

## Copy and paste this

> Help me make a city builder for [phone/computer/browser] about [idea]. It should be [relaxed/management/survival]. Start with a small grid, plain coloured squares, roads, houses, one workplace and money. When something goes wrong, show me why. Keep building numbers in data files. Give me a plan first and warn me what could make it run slowly.

## Sources

- [City-building game, Wikipedia](https://en.wikipedia.org/wiki/City-building_game)
- [SimCity, Wikipedia](https://en.wikipedia.org/wiki/SimCity_(1989_video_game))
- [How Against the Storm mixed city building and repeat runs, Game Developer](https://gamedeveloper.com/business/how-against-the-storm-managed-to-mix-city-building-and-roguelite-play)
- [How its small team kept the project manageable, Game Developer](https://gamedeveloper.com/production/here-s-how-the-small-team-behind-against-the-storm-kept-project-scope-in-check)
