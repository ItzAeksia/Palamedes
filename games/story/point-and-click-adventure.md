# Point-and-click adventure

> **Also called:** point and click game, graphic adventure, adventure game, classic adventure, point-and-tap adventure, inventory puzzle game
> **You might say:** "a game like Monkey Island", "you click around the screen, pick things up and use them on other things", "a cartoon story where you talk to people and solve puzzles", "you tap where you want the character to walk"
> **Games like this:** The Secret of Monkey Island, Broken Sword, Machinarium
> **Not quite this?** Typing commands, words only: *Text adventure*. Finding listed items in busy pictures: *Hidden object*. Getting out of a locked room: *Escape room*. Exploring in first person with little or no puzzling: *Walking simulator*.

**In one sentence:** you click or tap on scenes to explore, talk to people, collect things and use them to solve puzzles as a story unfolds.

**How hard for one person:** 3 out of 5. The code is modest, but every scene, character and odd item needs art and writing.

## What the player keeps doing

Look around → talk and examine → pick something up → work out where it helps → solve it → see new places and more story.

The fun is the **"oh, that's what that's for!"** moment.

## What it needs

**Must have**
- Clickable spots that are easy to find
- An inventory (the things you carry)
- Using or combining items
- Conversations with choices
- Saving, and a reply to wrong tries

**Add later**
- A hint system
- A map for quick travel
- Voices and short animated scenes

**Skip at first**
- Full walking animation in many directions
- Voice acting
- Deaths and timers

## Puzzles that make sense

Puzzles whose answers make no sense are often called "moon logic". Before drawing anything, write each as a chain: **goal → what blocks it → what solves it → where the clue is.**

In 1989 the designer Ron Gilbert wrote [rules against common faults](https://www.filfre.net/?p=2730): puzzles should not be arbitrary, and players should not be stuck for leaving an item behind with no way back.

**From a real game:** Ron Gilbert wanted pirate sword fights in Monkey Island without action play, so [the fights became contests of insults](https://gamesradar.com/making-of-monkey-island-insult-sword-fighting). The idea came as the team watched old pirate films and Gilbert noticed more insulting than fighting. A puzzle can stand in for an action scene.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Scenes | 4 to 6 |
| Characters to talk to | 2 or 3 |
| Items | 5 to 8 |
| Puzzles open at once | 2 or 3 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more rooms" | Art, clickable spots, writing and new puzzle links | Medium each |
| "I want voices" | Recording every line, again after changes | Large |
| "I want a hint button" | Hints in steps, kept up to date with progress | Medium |
| "I want it on phones" | Bigger touch spots and no reliance on hovering a mouse | Small to medium |
| "I want several endings" | Extra scenes, and tracking earlier choices | Medium to large |
| "I want to walk around freely" | Movement and paths, or a move towards *Action-adventure* | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can players find things?** Add a button that shows all clickable spots.
2. **Do they know what they're trying to do?** Show the current goal.
3. **Is each answer fair?** Plant a clue and test on a fresh person.
4. **Do wrong tries get a good reply?** Write something better than "no".
5. **Is walking slow?** Allow double-click to jump there.
6. **Is there always something to try?** Open two puzzles at once.

## What usually goes wrong

A [review of the genre's faults](https://www.gamedeveloper.com/design/flaws-of-an-undead-genre---what-s-wrong-with-point-click-adventures-) lists:

- **Pixel hunting:** searching for tiny hidden spots.
- **Only one solution** where players can think of others.
- **Long stretches stuck** with nothing new.
- **Slow walking** to reach things.
- **Sudden action scenes** and unfair deaths.

Another danger is drawing everything before testing whether the puzzles work. Test them with plain boxes and labels.

## Art, sound and technical needs

- **Art:** the main cost. Backgrounds, characters and item pictures in one style.
- **Sound:** music for each place, and sounds for picking up and success.
- **Technical:** ready-made tools such as Adventure Game Studio, or a game engine (ready-made game-building software), save a lot of work. Check their terms.

## The smallest version worth making

Three scenes, one character, four items, three linked puzzles and an ending.

## Mixes well with

Detective / mystery, Visual novel, Escape room, Hidden object, Episodic story game

## Copy and paste this

> Help me make a short point-and-click adventure for [phone/computer/browser]. First help me write the puzzle chain: each goal, block, solution and clue. Then build three scenes with plain boxes and labels, an inventory, a button showing clickable spots and saving. No art until I have tested the puzzles.

## Sources

- [Wikipedia: adventure game](https://en.wikipedia.org/wiki/Adventure_game)
- [The Digital Antiquarian on Ron Gilbert's rules](https://www.filfre.net/?p=2730)
- [GamesRadar: the making of insult sword fighting](https://gamesradar.com/making-of-monkey-island-insult-sword-fighting)
- [Game Developer: faults of point-and-click adventures](https://www.gamedeveloper.com/design/flaws-of-an-undead-genre---what-s-wrong-with-point-click-adventures-)
