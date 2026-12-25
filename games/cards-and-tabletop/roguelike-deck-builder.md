# Roguelike deck-builder

> **Also called:** deck-building roguelike, roguelike deckbuilder, roguelite deck-builder, deck-building roguelite, card roguelike, Spire-like
> **You might say:** "a game like Slay the Spire", "like Balatro", "you fight with cards, pick new ones as you go, and start again when you die"
> **Games like this:** Slay the Spire, Balatro, Monster Train, Inscryption
> **Not quite this?** Building a deck at home, then playing other people: *Trading card game*. Cards that send units into a live battle: *Card battler*. Random runs where you move and dodge yourself: *Action roguelite*. One ordinary pack and fixed rules: *Solitaire*.

**In one sentence:** you start each run (one attempt from the beginning) with a weak set of cards, add better ones as you win, and lose the set when the run ends.

**How hard for one person:** 3 out of 5. Art can be plain, but balancing takes a long time. Online play against others adds a lot.

## What the player keeps doing

Draw a hand → spend limited energy to play cards → beat the enemy → pick a new card → choose a path → face a boss → die or win → start again with a different mix.

The fun is **finding cards that work brilliantly together**.

## What it needs

**Must have**
- A draw pile, a hand, a discard pile and reshuffling
- A small limit on what can be played each turn
- Enemies that show what they will do next
- A choice of new cards after each win
- Clear text on every card, and a run that can be saved part way

**Add later**
- A branching map, shops and places to rest
- Items that change the rules
- More characters, each with their own cards
- Unlocks between runs

**Skip at first**
- Hundreds of cards
- Animated card art
- Online play

## Make cards work together

A pile of separate good cards is dull. Plan two or three **strategies**, then give each a few cards.

| Ingredient | Example |
|---|---|
| Starter | A card that applies poison |
| Payoff | A card that hits harder for each poison |
| Thinning | A way to remove weak starting cards |
| Skip | Turning down a reward must be allowed |

**From a real game:** Slay the Spire's makers [tracked what players picked](https://gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder) and how runs went. It showed that players holding many "Power" cards struggled against a final boss that grew stronger each time one was played. The team made it grow more slowly.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Starting deck | 10 cards |
| Cards drawn each turn | 5 |
| Energy each turn | 3 |
| Different cards in the first version | 30 |
| New cards offered after a win | 3 |
| One full run | 20 to 30 minutes |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more cards" | Quick to type, slow to balance, since each meets all the others | Medium to large |
| "I want another character" | A new strategy and a whole set of cards | Large |
| "I want an undo button" | Easy to add, but it must not let players peek at draws and take them back | Medium |
| "I want to keep things between runs" | Unlocks and saving. Too much power makes early runs feel pointless | Medium |
| "I want to play friends" | Turns, matching and much stricter balance | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can the player plan a turn?** Show the enemy's next move and the real damage numbers.
2. **Is each reward a real choice?** If one card is always taken, weaken it or strengthen the others.
3. **Do cards combine?** Add payoffs for strategies that already exist.
4. **Are runs different?** Vary enemies, items and paths, not only card order.
5. **Is it quick?** Speed up animations.
6. **Does a big combo feel big?** Shake the screen and raise the pitch.

## What usually goes wrong

- **Too much content too soon.** Get one strategy fun with 20 cards first.
- **Endless loops.** Two cards can repeat for ever. Test strange pairs and set limits.
- **Unreadable cards.** Long text on a small phone screen. Keep each card to a line or two.
- **Looks like gambling.** Poker and slot themes may affect age ratings, even with no real money. Check the current store rules, and never add paid chances without advice.

## Art, sound and technical needs

- **Art:** one picture per card, or a simple icon. Enemy warnings need very clear symbols.
- **Sound:** draw, play, hit, shuffle and a satisfying combo sound.
- **Technical:** keep cards in data files (simple lists outside the code). Use a saved random seed (a number that makes the same run again) to track down bugs.

## The smallest version worth making

One character, 25 cards, six enemies, one boss, a reward after each fight and no map.

## Mixes well with

Turn-based RPG, Dice game, Solitaire, Tower defence, Dungeon crawler

## Copy and paste this

> Help me make a roguelike deck-builder for [phone/computer/browser] about [idea]. Start with one fight using plain rectangles for cards: a 10 card deck, draw 5, 3 energy, and an enemy that shows its next move. Keep cards in data files. Give me a plan first, then suggest two strategies.

## Sources

- [Roguelike deck-building game, Wikipedia](https://en.wikipedia.org/wiki/Roguelike_deck-building_game)
- [How Slay the Spire's makers used data, Game Developer](https://gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder)
- [Would an undo button ruin Slay the Spire 2? A.V. Club](https://www.avclub.com/slay-the-spire-2-mewgenics-roguelikes)
- [Slay the Spire 2's card pool, PC Gamer](https://www.pcgamer.com/games/roguelike/slay-the-spire-2-dev-says-an-early-idea-was-to-actually-reduce-the-card-pool-but-players-hated-it-we-need-new-stuff/)
