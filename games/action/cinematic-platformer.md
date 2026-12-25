# Cinematic platformer

> **Also called:** cinematic platform game, 2D cinematic platformer, cinematic puzzle platformer
> **You might say:** "a game like the old Prince of Persia", "the character moves like a real person, not a cartoon", "you can't turn in mid-air and a long fall kills you", "a moody game like Inside"
> **Games like this:** Prince of Persia (the 1989 original), Another World (also called Out of This World), Flashback, Limbo, Inside
> **Not quite this?** Quick, springy jumping: *2D platformer*. Very hard timing with instant retries: *Precision platformer*. Puzzles first, whatever the movement feels like: *Puzzle platformer*. Sneaking past guards is the main point: *Stealth*.

**In one sentence:** you guide a fragile, realistic person through dangerous places, seen from the side, where each step, climb and jump must be planned and the game unfolds like a film.

**How hard for one person:** 3 out of 5 with simple shapes or dark outlines. Detailed, lifelike animation pushes it to 4, because there is so much drawing.

## What the player keeps doing

Arrive somewhere new → look before moving → line up → commit to a jump, climb or fight → survive or die → try again → see the next part of the story.

The fun is **tension and weight.** A small gap should feel like a real risk.

## What it needs

**Must have**
- One body that walks, runs, stops, turns, jumps, climbs and hangs
- Moves that carry through once started, so choosing when matters
- Ledges and gaps measured to match those moves
- Frequent checkpoints (places you restart from)
- Danger you can see or hear before it gets you

**Add later**
- Short scenes that show the story without much text
- Puzzles with switches, crates and lifts
- A weapon or a chase

**Skip at first**
- Lots of speech and long cutscenes
- Big fights
- A huge world

## Make heavy movement feel fair

"Weighty" means the character takes a moment to start and stop. Too much and it feels broken. The maker of Lunark, a newer game in this style, explains that [letting each animation finish before the next can make buttons feel late](https://wayforward.itch.io/lunark/devlog/519042/lunark-the-art-of-movement), and says they tried to make the controls snappier.

Players should always know why the character hasn't moved yet. Build ledges on a grid, so every gap is one the character can clearly make or clearly can't.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Running jump | 2 or 3 body widths |
| Safe fall | About the character's own height |
| Restart after death | Under 2 seconds |
| Distance between checkpoints | One or two tricky moments |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "Make the animation smoother" | Many more drawings for every move and change between moves | Large |
| "I want it to respond faster" | Shorter start and stop animations, or letting some moves be cut off | Medium |
| "I want sword fights" or "a gun" | A second set of controls, animations and enemy behaviour | Large |
| "I want cutscenes" | Short ones using your game art are manageable. Filmed-quality ones are not | Small to large |
| "Turn my own videos into the animation" | Tracing over film, called rotoscoping. Lifelike, but slow work | Large |
| "I want it spookier" | Darker colours, quieter sound, something hunting you | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the character do what was asked?** Fix ignored presses and delays that have no visible cause.
2. **Are jumps predictable?** The same start should give the same landing.
3. **Are deaths fair?** Show the danger first, and restart close by.
4. **Is it clear what can be grabbed?** Give ledges one consistent look.
5. **Is there a mood?** Add footsteps, breathing, weather and quiet stretches.
6. **Does each area show something new?** A fresh danger, sight or turn in the story.

## What usually goes wrong

- **Stiff controls.** Realism turns into wrestling with the character.
- **Death by surprise.** Trial and error soon wears thin.
- **Too much animation.** Every new move needs links to the others. Choose few moves.
- **Puzzles with a hidden fix.** A designer of Limbo found that [wrong ideas should look clearly wrong](https://www.gamedeveloper.com/game-platforms/gdc-europe-i-limbo-i-s-carlsen-on-making-players-your-worst-enemy-and-your-best-friend).

**From a real game:** for the first Prince of Persia, Jordan Mechner [filmed his 15-year-old brother David running, leaping and climbing](https://news.ubisoft.com/en-gb/article/6yLrRf7b0U1MBYxmlxE225/prince-of-persia-35th-anniversary---a-look-back-at-the-original-game), and used the film to make the hero's animation. If you film a person, ask first, and get a parent's permission for a child.

## Art, sound and technical needs

- **Art:** a clear outline that reads against the background. Dark shapes save drawing.
- **Sound:** footsteps, landings, grabs and distant dangers. Silence helps.
- **Technical:** treat each move as a "state" (a mode), with rules for what follows. Keep jump distances in one place.

## The smallest version worth making

One character who walks, runs, jumps, climbs and hangs, five linked screens, two kinds of danger, one simple puzzle and an ending.

## Mixes well with

Puzzle platformer, Stealth, Survival horror, Action-adventure, Metroidvania

## Copy and paste this

> Help me make a cinematic platformer for [computer/phone/browser]. Start with one test room and a plain stick figure that walks, runs, turns, jumps, grabs ledges and climbs. Movement should feel heavy but never ignore me. Keep move timings and jump distances in one place. Don't draw detailed art until I say the movement feels right. Give me a plan first.

## Sources

- [The maker of Lunark on what a cinematic platformer is](https://wayforward.itch.io/lunark/devlog/515960/lunark-what-is-a-cinematic-platformer)
- [The maker of Lunark on movement](https://wayforward.itch.io/lunark/devlog/519042/lunark-the-art-of-movement)
- [Ubisoft looks back at the first Prince of Persia](https://news.ubisoft.com/en-gb/article/6yLrRf7b0U1MBYxmlxE225/prince-of-persia-35th-anniversary---a-look-back-at-the-original-game)
- [A Limbo designer's talk, reported by Game Developer](https://www.gamedeveloper.com/game-platforms/gdc-europe-i-limbo-i-s-carlsen-on-making-players-your-worst-enemy-and-your-best-friend)
- [TV Tropes on cinematic platformers](https://tvtropes.org/pmwiki/pmwiki.php/Main/CinematicPlatformer)
