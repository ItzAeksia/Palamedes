# Stealth

> **Also called:** stealth game, stealth action, sneaking game, sneak-'em-up, espionage game, infiltration game
> **You might say:** "a game like Metal Gear Solid", "sneak past the guards without being seen", "a thief creeping round a mansion at night", "if they spot you, you're in trouble"
> **Games like this:** Metal Gear Solid, Thief, Splinter Cell, Mark of the Ninja
> **Not quite this?** Hiding from a monster you can't fight: *Hide-and-escape horror*. Mostly open fighting: *Action-adventure*. Many ways to solve every problem: *Immersive sim*. Solving a crime by gathering clues: *Detective / mystery*.

**In one sentence:** you reach goals by staying unseen and unheard, watching enemies and choosing the right moment to move.

**How hard for one person:** 3 out of 5 for a small 2D or top-down one. Detailed 3D pushes it to 4, and online play makes it 4 or 5.

## What the player keeps doing

Watch the guards → plan a route → creep, hide or distract → slip through or get spotted → escape or retry → reach the goal.

The fun is **feeling clever**, so the player must understand what the guards can see and hear.

## What it needs

**Must have**
- Walking and a slower, quieter sneak
- Guards with patrol routes (set paths they walk)
- A clear view of who can see what, and where hiding works
- A warning stage between "didn't notice" and "caught you"
- One or two ways to distract or hide
- A goal, a way out and quick restarts

**Add later**
- Gadgets, takedowns and disguises
- Several routes through each level
- A rating for staying unseen

**Skip at first**
- A large open world
- Complex combat
- Clever guards that hunt in teams

## Make the rules visible

| Problem | What to ask for |
|---|---|
| Was I hidden? | A light meter, or a clear change in how the character looks |
| How did they see me? | Show guard view areas and a filling alert meter |
| Did they hear that? | Draw a circle where noise reaches |
| One mistake ends it all | A chance to run, hide and let things calm down |

**From a real game:** during the making of Thief, players could not tell how hidden they were. Studio founder Paul Neurath [recalled](https://gamedeveloper.com/design/building-the-original-i-thief-s-i-revolutionary-stealth-system) that the fix was a small on-screen gem that brightened or dimmed to show how visible you were.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Time from first glimpse to caught | 1 to 2 seconds |
| Guard view cone (the wedge they can see) | About 90 degrees |
| Guards in one area | 2 to 4 |
| Search before giving up | 10 to 20 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want smarter guards" | Searching, calling others and remembering, all without seeming to cheat | Large |
| "I want to knock guards out" | A move, a body, and others finding it | Medium |
| "I want gadgets" | Each one can break old levels, so retest them | Medium per gadget |
| "I want disguises" | Rules about who is fooled, where and for how long | Large |
| "I want to fight if caught" | A second game to make good, and sneaking may stop mattering | Large |
| "I want to play with friends" | Shared alarms, rescue rules and online syncing | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the player know why they were seen?** Fix signals first.
2. **Does sneaking control precisely?** Fix sticking on walls and clumsy hiding.
3. **Can they recover from a mistake?** Add hiding spots and calm-down time.
4. **Is waiting dull?** Shorten patrol loops and add distractions.
5. **Is there only one answer?** Open a second route.
6. **Is retrying quick?** Add checkpoints between tense parts.

## What usually goes wrong

- **Unclear detection.** It feels random, so players stop planning.
- **Instant failure.** A [GamesRadar writer complained](https://gamesradar.com/how-developers-can-fix-stealth-mechanics) about missions that end the moment you are spotted.
- **Long walks after each mistake.** Mark of the Ninja's lead designer, Nels Anderson, [advised](https://gamedeveloper.com/design/-i-mark-of-the-ninja-i-s-five-stealth-design-rules) checkpoints between encounters.
- **Silly guards.** Forgetting at once looks daft, yet never forgetting is harsh.
- **Forced stealth** dropped into a game built for something else.

## Art, sound and technical needs

- **Art:** strong light and shadow, with guards that stand out. Show alert state with a shape or symbol as well as colour.
- **Sound:** footsteps on different floors and guard voices that warn what they are thinking. Add text for players who can't hear them.
- **Technical:** guards need states such as calm, suspicious, searching and alarmed. Add a test view showing what each sees.

## The smallest version worth making

One building, two guards, one hiding place, one distraction, one thing to steal and an exit.

## Mixes well with

Action-adventure, Immersive sim, 2D platformer, Detective / mystery, Survival horror

## Copy and paste this

> Help me make a small stealth game for [computer/phone/browser], seen from [above/the side/behind]. Start with plain shapes, one guard on a set path, visible view areas, hiding spots and a warning meter. Show me why I was caught every time. Put sight, hearing and timing numbers in one place. Add more guards only when I say sneaking feels fair.

## Sources

- [Game Developer: building Thief's stealth system](https://gamedeveloper.com/design/building-the-original-i-thief-s-i-revolutionary-stealth-system)
- [Game Developer: Mark of the Ninja's stealth rules](https://gamedeveloper.com/design/-i-mark-of-the-ninja-i-s-five-stealth-design-rules)
- [GamesRadar: fixing stealth](https://gamesradar.com/how-developers-can-fix-stealth-mechanics)
- [Wikipedia article on stealth games, via Wikiwand](https://wikiwand.com/EN/Stealth-based_game)
