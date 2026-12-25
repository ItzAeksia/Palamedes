# Text adventure

> **Also called:** interactive fiction (IF), text-based adventure, parser game, parser interactive fiction, text-only adventure
> **You might say:** "a game like Zork", "it describes a room and I type what to do", "an old computer game with only words", "I type 'open door' and it tells me what happens"
> **Games like this:** Zork, Colossal Cave Adventure, The Hitchhiker's Guide to the Galaxy
> **Not quite this?** Picking from a list of options: *Choose-your-own-adventure*. Clicking on pictures to solve puzzles: *Point-and-click adventure*. Levelling a character with chat commands: *Text or chat-bot RPG*. A story with character pictures: *Visual novel*.

**In one sentence:** the game describes where you are in words, and you type commands to explore and solve puzzles.

**How hard for one person:** 2 out of 5. No art is needed and free tools exist. Writing replies for all the things players try is the slow part.

## What the player keeps doing

Read the room → type a command → read what happens → pick up, use or examine things → solve a puzzle → open a new area.

The fun is **working it out yourself.**

## What it needs

**Must have**
- A parser (the part that reads what you type)
- Rooms, directions, objects and an inventory (the things you carry)
- Common commands such as look, examine, take, use, help and undo
- Helpful replies when it doesn't understand
- Saving

**Add later**
- People to talk to
- Hints
- Tappable words or buttons for phones
- A map

**Skip at first**
- Pictures and voices
- Mazes
- Timers and hunger

## Understanding what people type

Players don't know which words you had in mind. Being made to hunt for the right one is called "guess the verb". The [interactive fiction wiki advises](https://ifwiki.org/Guess-the-verb) testing widely and accepting words that mean the same thing.

| Player tries | Game should |
|---|---|
| "get lamp", "take lamp", "pick up lamp" | Treat them as one |
| "x lamp" | Examine it (a long-standing short form) |
| Something sensible but impossible | Say why |
| Nonsense | Suggest a few commands |

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Rooms | 8 to 12 |
| Useful objects | 5 to 8 |
| Puzzles | 3 |
| One room description | 2 to 4 sentences |

**From a real game:** Will Crowther, a programmer and caver, wrote the [first Colossal Cave Adventure](https://en.wikipedia.org/wiki/Colossal_Cave_Adventure) partly because he missed his two daughters after a divorce. He based it on a real cave system he had mapped, and wanted non-technical people to play it. Writing about a place you know is a good start.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more rooms" | Each needs descriptions, links and testing | Small each |
| "I want characters I can talk to" | A list of topics is manageable. Free chat is not | Medium to large |
| "I want it to understand anything" | No parser does. An AI model changes cost and can invent things | Large |
| "I want pictures" | Art for every place, and it may stop feeling like a text game | Medium |
| "I want buttons instead of typing" | Easy to add, but it changes how puzzles work | Medium |
| "I want fights" | Health, items and balance, a second system | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does it understand normal words?** Note every failed command and add the good ones.
2. **Is every mentioned thing examinable?** If you write "a torn map", let them look at it.
3. **Do they know what they're trying to do?** State a goal early.
4. **Is there help when stuck?** Give hints a step at a time.
5. **Do puzzles make sense afterwards?** Plant clues.
6. **Is the writing alive?** Short, specific and with a voice.

## What usually goes wrong

The writer Graham Nelson's [list of player's rights](https://www.agiwiki.sierrahelp.com/index.php/The_Craft_of_Adventure_-_A_Bill_of_Player%27s_Rights) is a good check. It includes:

- **Death without warning.**
- **Getting stuck for good** with no notice, for example after doing something that can't be undone.
- **Unlikely actions** that nobody would think of.
- **Too much luck or too many false leads.**

Also watch out for confusing mazes, and test with people who haven't seen your notes.

## Art, sound and technical needs

- **Art:** none needed. A clear, large font matters.
- **Sound:** optional. Check the game works with a screen reader (software that reads the screen aloud).
- **Technical:** tools such as Inform, TADS or ADRIFT already handle parsing and saving. Writing your own parser is possible but takes longer. Keep a copy of your work.

## The smallest version worth making

Five rooms, four objects, one puzzle chain, a clear goal and an ending.

## Mixes well with

Detective / mystery, Escape room, Traditional roguelike, Text or chat-bot RPG, Educational game

## Copy and paste this

> Help me make a text adventure for [computer/phone/browser]. Suggest a free ready-made tool. Help me plan eight rooms, five objects and three puzzles with clues, and draw the map in text. Accept several words for each action, give helpful replies and include save and undo. I will approve the plan before you write it.

## Sources

- [Wikipedia: interactive fiction](https://en.wikipedia.org/wiki/Interactive_fiction)
- [IFWiki: guess-the-verb](https://ifwiki.org/Guess-the-verb)
- [Graham Nelson's list of player's rights](https://www.agiwiki.sierrahelp.com/index.php/The_Craft_of_Adventure_-_A_Bill_of_Player%27s_Rights)
- [Wikipedia: Colossal Cave Adventure](https://en.wikipedia.org/wiki/Colossal_Cave_Adventure)
