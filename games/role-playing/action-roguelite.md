# Action roguelite

> **Also called:** action roguelike, rogue-lite, roguelike (used loosely), run-based action game, roguevania, permadeath action game
> **You might say:** "a game like Hades", "when you die you start again but keep something", "the rooms are different every time and you fight your way through"
> **Games like this:** Hades, Dead Cells, The Binding of Isaac, Enter the Gungeon
> **Not quite this?** Turn by turn, losing nearly everything on death: *Traditional roguelike*. Cards instead of reflexes: *Roguelike deck-builder*. Weapons fire by themselves against crowds: *Survivors-like*. A fixed map that opens up: *Metroidvania*.

**In one sentence:** you fight through a short, shuffled adventure called a run, and when you die you start again, a bit wiser and often a bit stronger.

**How hard for one person:** 3 out of 5 for a small one. You make less level art than a long story game needs, but balancing many upgrades takes time. Online co-op adds a lot.

## What the player keeps doing

Start a run → fight a room → pick a reward → choose a path → fight a boss → die or win → spend what you kept → start again.

The pull is **"this time I'll try a different build"** (a build is your set of weapons and upgrades).

## What it needs

**Must have**
- Attack, dodge and hits that feel great
- Rooms that are put together in a new order each run
- A choice of upgrades that changes how you play
- A boss, and a restart within seconds

**Add later**
- Lasting unlocks between runs
- More weapons, characters and areas
- Story that moves on after each death

**Skip at first**
- Making every wall and floor at random
- Online play
- Hundreds of items

## Upgrades that change the run

| Idea | Why |
|---|---|
| Offer 1 of 3 | A choice beats a gift |
| Some upgrades combine | Finding a pair is the thrill |
| Some change what you do, such as dash leaving fire | Each run feels new |
| Give a clear description | Nobody can plan around mystery words |

**From a real game:** in Dead Cells, players stayed far back and fired bows until everything died, because arrows never ran out. The makers added limited ammo that returns when enemies are killed, then adjusted bows for boss fights. ([Game Developer](https://gamedeveloper.com/design/how-watching-people-play-i-dead-cells-i-incorrectly-influenced-its-designers))

## Starting numbers

These are estimates to test, not rules.

| Thing | Start with |
|---|---|
| Length of a winning run | 20 to 30 minutes |
| Rooms before a boss | 6 to 8 |
| Upgrades in the first version | 15 to 20 |
| Time from death to playing again | Under 10 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "Every level should be random" | Join hand-made rooms first. Fully random maps need checking that they can be finished | Medium to large |
| "I want to keep my stuff" | Lasting unlocks. Too many turn skill into grinding | Medium |
| "I want more weapons" | New moves, effects and pairings to balance | Medium to large |
| "It's too hard" | An optional helper that reduces damage, leaving the fights the same | Small |
| "I want to save mid-run" | Save on leaving, and stop people reloading to undo a death if that matters | Small to medium |
| "I want to play with friends" | Camera, shared rewards and death rules. Online is a big job | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do attack and dodge feel sharp?** Fix this before anything else.
2. **Was death fair?** Warn before attacks and show what hit them.
3. **Do upgrades change play?** Replace "plus 5%" with new behaviour.
4. **Do runs differ?** Add rooms, enemy mixes and choices of path.
5. **Is the start dull?** Give an early strong choice.
6. **Is losing still progress?** Unlock something, or move the story on.

## What usually goes wrong

- **Weak openings.** Every run begins at the start, so a slow first ten minutes is felt again and again.
- **One best build.** If one choice always wins, the others might as well not exist.
- **Grind disguised as progress.** The player should win by learning, not only by collecting.
- **No help for strugglers.** Hades has an optional God Mode that lowers damage taken, and raises that protection with each death. ([Inverse](https://inverse.com/gaming/hades-god-mode-interview))

## Art, sound and technical needs

- **Art:** reusable room pieces, readable enemies and clear warning effects.
- **Sound:** hits, dodge, warnings, reward choice and music that lifts for bosses.
- **Technical:** keep upgrades and enemies in data files. Record each run's seed (the number that shapes its randomness) so bugs can be repeated.

## The smallest version worth making

One hero, one weapon, five rooms in random order, three enemy types, ten upgrades, one boss and instant restart.

## Mixes well with

Action RPG, 2D platformer, Survivors-like, Roguelike deck-builder, Boss rush

## Copy and paste this

> Help me make an action roguelite for [phone/computer/browser], seen from [above/side]. Start with one test room, attack and dodge, using plain shapes. Once that feels good, add five rooms in random order, a choice of three upgrades and a quick restart. Keep upgrades in data files. Give me a plan first.

## Sources

- [Game Developer on watching Dead Cells players](https://gamedeveloper.com/design/how-watching-people-play-i-dead-cells-i-incorrectly-influenced-its-designers)
- [Inverse on Hades and God Mode](https://inverse.com/gaming/hades-god-mode-interview)
- [Roguelikes and roguelites, by Josh Bycer](https://www.gamedeveloper.com/design/the-roguelike-debate----roguelikes-vs-roguelites)
- [The trouble with slow early runs](https://gameroom.substack.com/p/bad-beginnings-solving-roguelikes)
