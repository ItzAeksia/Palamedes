# Traditional roguelike

> **Also called:** roguelike, classic roguelike, true roguelike, turn-based roguelike, ASCII roguelike, coffee break roguelike (a short one)
> **You might say:** "a game like NetHack", "like the old Rogue game made of letters", "every step is a turn and if I die it's all gone", "a different dungeon every time where I have to think before I move"
> **Games like this:** Rogue, NetHack, Brogue, Caves of Qud
> **Not quite this?** Real-time action, often keeping some upgrades after death: *Action roguelite*. Gentler rules, partners and a town between trips: *Mystery dungeon*. A fixed dungeon to explore with a team: *Dungeon crawler*. Cards instead of weapons: *Roguelike deck-builder*.

**In one sentence:** you explore a new dungeon each game, on a grid, one turn at a time, and death sends you back to the very start.

**How hard for one person:** 3 out of 5 for a small one. The art can be simple letters or tiles, but many rules that work together take a long time to test.

## What the player keeps doing

Enter a new dungeon → step into the unknown → study the danger → use what you found, cleverly → go deeper → die or win → start fresh, knowing more.

Nothing moves until you do, so players can think as long as they like. **What carries over is the player's knowledge.**

People now say "roguelike" for many action and card games too. Ask which they mean.

## What it needs

**Must have**
- Floors built by the computer that can always be finished
- Turns on a grid: you move, then everything else does
- Death that ends that game
- Items and monsters with clear, different effects
- A message saying what just happened, and why you died

**Add later**
- Unknown potions and scrolls you learn by trying
- Hunger or light that runs down, to stop endless waiting
- Effects that combine, such as water carrying electricity
- Daily challenges using the same dungeon for everyone

**Skip at first**
- Hundreds of items
- A large story
- Permanent power upgrades, which move it towards a roguelite

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Floors in one game | 8 to 10 |
| A winning game lasts | 30 to 60 minutes |
| Monster kinds | 8 to 12 |
| Item kinds | 12 to 20 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more items" | Easy to add one. Checking how it combines with the rest is the work | Small to large |
| "Let me keep something when I die" | Permanent upgrades change the whole balance | Medium |
| "I want to save and reload" | An optional gentle mode. Keep the strict one too if you like | Small to medium |
| "I want graphics, not letters" | A tile for every monster, item and wall | Medium |
| "I want it on my phone" | Tap controls replacing many keyboard commands | Medium |
| "I want more classes" | A different starting kit is small. New abilities are bigger | Small to large |

**From a real game:** Glenn Wichman, one of Rogue's makers, has written that its big contribution was a [new adventure every time](https://wichman.org/roguehistory.html), so that even the people who made it could be surprised. Aim for floors that surprise you too.

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does death feel fair?** Show the cause and warn before deadly moves.
2. **Can new players understand it?** Let them tap anything to read what it does.
3. **Are there real choices?** Give items more than one use.
4. **Is the start dull?** Offer a choice or find within the first minute.
5. **Do floors feel the same?** Mix in special rooms and new dangers.
6. **Are controls tiring?** Add auto-explore that stops when danger appears.

## What usually goes wrong

- **Too much to learn at once.** Teach each thing the first time it appears.
- **Deaths from hidden rules.** Instant death from something never mentioned feels like cheating.
- **Keyboard mazes.** Dozens of key commands put newcomers off.
- **Waiting is safest.** If resting forever costs nothing, players will do it.
- **A floor that can't be finished.** Test thousands of floors automatically, checking the stairs can be reached.

## Art, sound and technical needs

- **Art:** letters or simple tiles are fine. Danger must stand out at a glance.
- **Sound:** optional, but hits, warnings and low health help.
- **Technical:** keep game rules apart from drawing. Record the seed, the number that rebuilds the same dungeon, so you can repeat bugs. Save on exit, and remove that save on death.

## The smallest version worth making

One hero, three floors, five monsters, six items, stairs, a treasure to reach and a restart button. It should already make people stop and think.

## Mixes well with

Dungeon crawler, Survival crafting, Turn-based tactics, Creature collector, Classic computer RPG

## Copy and paste this

> Help me make a traditional roguelike for [phone/computer/browser]: grid, turns, random floors and death that restarts the game. Start with one floor, letters for art, one monster and stairs. Always check the stairs can be reached, and let me type in a seed to repeat a floor. Keep monsters and items in files I can edit. Plan first.

## Sources

- [Roguelike, Wikipedia](https://en.wikipedia.org/wiki/Roguelike)
- [Glenn Wichman on the history of Rogue](https://wichman.org/roguehistory.html)
- [Bringing a traditional roguelike to more players](https://gamedeveloper.com/design/creating-a-traditional-roguelike-to-a-wider-audience---a-step-into-the-darkness)
