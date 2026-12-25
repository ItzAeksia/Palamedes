# Wargame

> **Also called:** war game, computer wargame, strategy wargame, hex-and-counter game, consim (conflict simulation), operational wargame, tactical wargame, historical war sim
> **You might say:** "a game like Unity of Command", "move army pieces over a map of hexagons like a real battle", "a history battle where supplies and ground matter, not just who has more soldiers"
> **Games like this:** Panzer General, Unity of Command, Combat Mission, Steel Panthers
> **Not quite this?** A few fighters with special moves: *Turn-based tactics*. Running a whole nation's politics and money: *Grand strategy*. Gathering resources and building a base live: *Real-time strategy*. Lighter, simpler turns about war: *Turn-based strategy*.

**In one sentence:** you command military units on a map that tries to behave like real war, where ground, supplies and information matter.

Some people use "wargame" for any war title, or for painted tabletop models. Ask which they mean.

**How hard for one person:** 3 out of 5 for one small scenario (a set battle) against simple enemies. A detailed series is 5. Online play adds a lot.

## What the player keeps doing

Read the situation → plan → move units → choose attacks → protect supply lines → see results → face the enemy's reply → take objectives before time runs out.

The fun is **outthinking the other side with limited forces**.

## What it needs

**Must have**
- A map where terrain changes movement and defence, often in hexagons (six-sided spaces)
- Units with a few clear values, such as strength and movement
- A preview of likely results
- A goal and a turn limit
- A computer opponent that protects its weak spots

**Add later**
- Supply, morale and fog of war (hidden enemy positions)
- Weather, aircraft and artillery
- A campaign linking battles, and a scenario editor

**Skip at first**
- A whole war
- Hundreds of unit types
- Simultaneous turns or live online play

## Pick how realistic

| Style | What it feels like |
|---|---|
| Light | A clever puzzle with tanks, a few rules |
| Medium | Supplies, flanking (hitting from the side) and hidden enemies |
| Heavy | Detailed records, long manual, keen fans |

Ask before building. "Realistic" can mean any of these.

**From a real game:** in 1824, a young Prussian officer, Georg von Reisswitz, showed the king and senior generals his map war game with an umpire. The army's chief of staff praised it as [training for war](https://en.wikipedia.org/wiki/Kriegsspiel), and the king ordered a set for every regiment. In your game, the computer is the umpire.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Map | About 12 by 16 hexes |
| Units per side | 6 to 10 |
| Unit types | 3 |
| Turns | 8 to 12 |
| One scenario | 20 to 30 minutes |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more units" | Researched values, icons and balance | Medium |
| "I want real battles" | Maps and forces from reliable history, then tuned to be playable | Large |
| "I want smarter enemies" | Holding lines, pulling back and guarding supplies | Large |
| "I want fog of war" | Track what each side has seen, and stop the computer peeking | Medium to large |
| "Let me make scenarios" | An editor, saving, sharing and checking files | Large |
| "I want to play a friend" | Sharing a device is simple unless units are hidden. Online is larger | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can the player read the map?** Clear terrain, sides and movement range.
2. **Are results understandable?** Show odds and what changed them.
3. **Are there few clicks?** Add undo for safe moves and a "next unit" button.
4. **Does position matter?** Add supply, zones of control (spaces next to a unit that slow enemies) or better terrain.
5. **Does the enemy plan?** Give it objectives to defend.
6. **Do scenarios differ?** Change goals and forces.

## What usually goes wrong

- **Rules the screen can't show.** Tomislav Uzelac of 2×2 Games says his main rule for Unity of Command was to [leave out mechanics that the interface handles badly](https://spillhistorie.no/a-few-words-with-tomislav-uzelac-from-2x2-games/).
- **Hidden key facts.** In one [design study](https://gamedeveloper.com/design/design-case-study-unity-of-command), designer Jon Shafer praised its supply system but wanted supply limits easier to see.
- **Weak enemy.** Test whether walking straight at it always wins.
- **Sensitive history.** Real wars involved real suffering. Avoid hateful symbols and glorifying atrocities, and check the rules of any store you use.

## Art, sound and technical needs

- **Art:** simple unit symbols or small figures, distinct by shape and colour.
- **Sound:** movement, fire, retreat and a restrained tune.
- **Technical:** keep units, terrain and scenarios in data files (lists separate from the code). Write the combat maths so it can be tested alone.

## The smallest version worth making

One hex map, three kinds of unit, two sides, one objective, a turn limit and a computer that fights back.

## Mixes well with

Grand strategy, Turn-based strategy, Card battler, Action roguelite, Real-time tactics

## Copy and paste this

> Help me make a small wargame for [computer/phone/browser] about [real or invented conflict]. It should be [light/medium/heavy]. Start with one hex map, three unit types in plain shapes, a turn limit and one objective. Show movement range and likely combat results. Keep units and scenarios in data files. Give me a plan first and warn me about hard parts.

## Sources

- [Computer wargame, Wikipedia](https://en.wikipedia.org/wiki/Computer_wargame)
- [Kriegsspiel, Wikipedia](https://en.wikipedia.org/wiki/Kriegsspiel)
- [Tomislav Uzelac of 2×2 Games, Spillhistorie](https://spillhistorie.no/a-few-words-with-tomislav-uzelac-from-2x2-games/)
- [Design case study: Unity of Command](https://gamedeveloper.com/design/design-case-study-unity-of-command)
- [Wargame design glossary](https://lerugray.github.io/wargame-design-book/appendix_f_glossary.html)
