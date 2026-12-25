# Puzzle platformer

> **Also called:** puzzle platform game, platform puzzle game, puzzle-platform game
> **You might say:** "a game like Fireboy and Watergirl", "jumping about but you have to work out how to get through", "push boxes and pull levers to open the door", "a platformer where I can rewind time to solve things"
> **Games like this:** Braid, Limbo, Fez, Fireboy and Watergirl
> **Not quite this?** Running and jumping is the main challenge: *2D platformer*. Very hard timing with instant retries: *Precision platformer*. Pushing blocks on a grid with no jumping: *Block-pushing puzzle*. Slow, weighty movement and a filmed look: *Cinematic platformer*.

**In one sentence:** you move and jump around rooms, but the real task is working out how to get through.

**How hard for one person:** 3 out of 5 for a small one, because good puzzles take many tries to design and test. Online co-op makes it 4.

## What the player keeps doing

Enter a room → look at what's there → try something → see what happens → have an idea → carry it out → meet a twist on that idea.

The reward is the moment of **"Oh, that's how!"**

## What it needs

**Must have**
- Simple movement that does what the player expects
- One special idea, such as rewinding time, two characters or moving gravity
- A few objects that react the same way every time
- Rooms where the goal is in plain sight
- A button to restart the room at once
- Saving after each room

**Add later**
- New objects that combine with the old ones
- Optional harder rooms and hidden collectables
- Undo, hints and a way to skip

**Skip at first**
- Many different powers
- Combat
- A level editor and online play

## Keep the thinking separate from the jumping

| Problem | What to ask for |
|---|---|
| I know the answer but can't do it | Wider timing and shorter jumps |
| I don't know what this object does | Meet it alone in a safe room first |
| I've broken the room | An instant restart, and no way to get trapped for good |
| My wrong idea nearly worked | Make it fail clearly |
| I'm completely stuck | A hint in small steps, or a second room to try |

**From a real game:** Jeppe Carlsen, who worked on Limbo's puzzles, [said](https://www.gamedeveloper.com/game-platforms/gdc-europe-i-limbo-i-s-carlsen-on-making-players-your-worst-enemy-and-your-best-friend) early ones were far too complex, and a lot of work had to be thrown away. Carlsen also said it matters that the right answer is fairly easy to carry out, or players give up on it after a few failed tries.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more levels" | Each needs a new thought, not just a longer walk | Medium to large |
| "I want a new power" | It must work with every object, and may break old rooms | Large |
| "I want to rewind time" | The game must record everything that moves. Plan it from the start | Large |
| "I want two characters" | Switching on one device is manageable. Online play is far more work | Medium to large |
| "I want hints" | A few written nudges for each room | Small to medium |
| "Make the boxes move realistically" | Lifelike physics can give odd results that spoil answers | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do objects always behave the same way?** Fix jitters and stuck boxes.
2. **Can the player see what connects to what?** Show wires, colours or a sound when a switch works.
3. **Is doing the answer easy once found?** Loosen tight jumps and timers.
4. **Does each room teach or twist something?** Cut rooms that repeat.
5. **Is the climb smooth?** Find where testers stall and add an easier step.
6. **Is restarting painless?** Restart only the room, at once.

## What usually goes wrong

- **Only the maker can solve it.** You already know the answer. Watch someone new, and say nothing.
- **Hidden rules.** A puzzle that relies on something never shown feels like a trick.
- **Accidental shortcuts.** Players find a way round your puzzle. Try to break it yourself.
- **Too few ideas.** More rooms with the same trick wear thin. Shorter is fine.

## Art, sound and technical needs

- **Art:** things you can use must look different from scenery. Don't rely on colour alone.
- **Sound:** clear sounds for switches, doors and success.
- **Technical:** make every object reset properly. Build levels from tiles, and keep physics simple where puzzles depend on it.

## The smallest version worth making

One character, one special idea, three kinds of object and eight rooms that each use the idea differently.

## Mixes well with

2D platformer, 3D platformer, Metroidvania, Physics puzzle, Cinematic platformer

## Copy and paste this

> Help me make a puzzle platformer for [computer/phone/browser]. My special idea is [describe it, or suggest three]. Start with one grey test room with simple movement, one switch, one door and a restart button. Then help me design a few rooms on paper before building them. Tell me how to test whether a new player can solve them.

## Sources

- [Game Developer: Limbo's puzzle designer on making puzzles](https://www.gamedeveloper.com/game-platforms/gdc-europe-i-limbo-i-s-carlsen-on-making-players-your-worst-enemy-and-your-best-friend)
- [Game Developer: how Jonathan Blow designs puzzles](https://gamedeveloper.com/design/indiecade-inside-jonathan-blow-s-puzzle-design-process)
- [Giant Bomb: puzzle platformer](https://giantbomb.com/wiki/Concepts/Puzzle_Platformer)
- [Steam tag: puzzle platformer, listed on SteamDB](https://steamdb.info/tag/5537)
