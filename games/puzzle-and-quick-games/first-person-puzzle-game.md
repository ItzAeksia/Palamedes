# First-person puzzle game

> **Also called:** first-person puzzler, Portal-like, Myst-like, puzzle adventure, test chamber game, 3D puzzle game
> **You might say:** "a game like Portal", "walk round a mysterious island and work out what the machines do", "rooms with one clever tool and no shooting people", "you see through your eyes and solve stuff"
> **Games like this:** Portal, Myst, The Witness, The Talos Principle
> **Not quite this?** Locked in one small space with items and codes: *Escape room*. Mostly walking and hearing a story: *Walking simulator*. Clicking still scenes, talking and using items: *Point-and-click adventure*. Knocking things over to see what happens: *Physics puzzle*.

**In one sentence:** you look through your character's eyes and solve puzzles built into the place around you.

**How hard for one person:** 3 out of 5 for still pictures or a few simple rooms. A large, detailed 3D world makes it 4.

## What the player keeps doing

Look around → notice what's odd → try something → watch the world respond → understand the rule → use it in a harder way.

The fun is **the "oh!" when the rule clicks.**

## Two main flavours

| | Chamber style (like Portal) | Exploring style (like Myst) |
|---|---|---|
| Place | A chain of separate test rooms | A world you wander, often in any order |
| Puzzles | One tool or idea, pushed further each room | Machines, symbols and clues spread around |
| Player keeps | A new skill in their head | Notes about what they've seen |
| Main danger | Rooms that feel the same | Getting lost with no idea what to do |

Pick one for the first version.

## What it needs

**Must have**
- Comfortable looking and moving
- One clear way to touch things
- A clear answer from the world, such as a light, sound or moving door
- A first room that teaches without a wall of text
- Saving, and a reset for anything that can get stuck

**Add later**
- A voice or story
- A map, notebook or photo tool
- Optional hard puzzles

**Skip at first**
- Enemies and death
- A huge open world
- Realistic graphics
- A level editor

## Teach, then twist

Show each new idea somewhere safe, use it once on its own, then combine it with an old one. When testers kept struggling with a hard Portal idea, the makers [split it into smaller steps](https://www.gamedeveloper.com/design/thinking-with-portals-creating-valve-s-new-ip): one puzzle became three sections.

**From a real game:** before fully building Myst, its studio Cyan [played through the whole game as a tabletop role-playing session](https://en.wikipedia.org/wiki/Myst), where people describe what they do, to catch big problems. You can try your puzzle on a friend with paper the same way.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want portals" | Seeing and moving through a hole in the world is tricky. Ask for a ready-made system | Large |
| "I want more rooms" | Each needs a fresh idea and testing | Medium each |
| "I want an island to explore" | Much more art, routes and clues to keep track of | Large |
| "Add a talking guide" | Writing, voice and deciding when it speaks. Text first is cheaper | Medium |
| "Give me hints" | Steps from a nudge to the answer for every puzzle | Medium |
| "Let me play it in VR" | Movement, controls and comfort all need redoing | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does it feel comfortable?** Add settings for look speed, head bob and field of view (how wide you can see).
2. **Can you tell what you can use?** Make those things look alike across the game.
3. **Does the world answer?** Show a cable, light or camera glance from switch to door.
4. **Is anyone stuck?** Watch a new player, then add a clue or a smaller step.
5. **Is there much walking back?** Open shortcuts or move clues closer.
6. **Do you want to see what's next?** Add a view, a change in the place or a bit of story.

## What usually goes wrong

- **The maker's logic only.** Test early, watch quietly and don't explain.
- **Looking for pixels, not thinking.** Make important things easy to see.
- **Soft locks** (you can't continue but the game hasn't ended). Always offer a reset.
- **Clues only by colour or sound.** Add shapes or words.
- **Fiddly jumping.** If the point is thinking, don't punish poor timing.

## Art, sound and technical needs

- **Art:** plain, clean rooms work well. Use light to lead the eye.
- **Sound:** buttons, doors and a success sound. Give subtitles for speech.
- **Technical:** use a ready-made 3D engine (the toolkit that draws the world). Save the state of every switch and object. Myst-style games can instead use still views you click between, which is far less work.

## The smallest version worth making

One tool or one kind of machine, five connected puzzles, a reset button and an ending. Use plain blocks until testers enjoy it.

## Mixes well with

Escape room, Walking simulator, Physics puzzle, Puzzle platformer, Detective / mystery

## Copy and paste this

> Help me make a first-person puzzle game for [computer/console/phone]. I want [separate test rooms/a place to explore]. Start with comfortable walking and looking, and one button that uses things. Build three short puzzles in plain blocks that teach one idea and then twist it. Add reset and saving, and tell me how to test it on a friend.

## Sources

- [Game Developer: creating Portal, by its makers](https://www.gamedeveloper.com/design/thinking-with-portals-creating-valve-s-new-ip)
- [Valve's Portal postmortem slides](https://cdn.fastly.steamstatic.com/apps/valve/2008/GDC2008_PortalPostMortem.pdf)
- [Wikipedia: Myst](https://en.wikipedia.org/wiki/Myst)
- [PlayStation Blog: the makers of The Witness and Obduction talk](https://blog.playstation.com/2017/08/24/dev-on-dev-the-witness-obduction-creators-trade-notes/)
