# Trading card game

> **Also called:** TCG, collectible card game, CCG, customisable card game, digital collectible card game, DCCG, living card game, LCG, expandable card game
> **You might say:** "a game like Magic: The Gathering", "like the Pokémon cards but on a phone", "you collect cards, make your own deck and fight other people with it"
> **Games like this:** Magic: The Gathering, Pokémon Trading Card Game, Yu-Gi-Oh!, Hearthstone
> **Not quite this?** New cards during a run that you lose at the end: *Roguelike deck-builder*. Quick card fights with no big collection: *Card battler*. One ordinary pack and fixed rules: *Solitaire*. Just a shared table for cards you already own: *Virtual tabletop*.

**In one sentence:** players collect cards, choose some to make their own deck, and use it to duel another player.

**How hard for one person:** 4 out of 5 for a small set against a computer opponent. Online with collections and trading is 5 out of 5.

## What the player keeps doing

Look through the collection → build a deck → play a duel → win or learn something → get new cards → change the deck.

The fun is partly **planning the deck**.

## What it needs

**Must have**
- Clear turn rules, written down before any code
- A deck builder that enforces the rules, such as deck size and copy limits
- A limit on what can be played each turn
- Cards you can tap to read in full
- Ready-made starter decks, so nobody begins with a blank page
- A computer opponent

**Add later**
- More cards in themed groups, called sets
- Online duels, ranking and replays
- A mode where players build from random cards

**Skip at first**
- Trading between players
- Paid packs
- Animated card art

## Cards, rules and collections

Decide these early:

| Question | Simple first answer |
|---|---|
| How are cards earned? | Everyone gets them all, or earns them by playing |
| What stops one deck winning everything? | At most 2 copies of a card |
| Two effects at once? | One at a time, in a fixed order |

**From a real game:** while testing early Magic, a player told its designer, Richard Garfield, that his deck held a card that would win on the next turn. The card was meant to make the opponent miss a turn, but it said ["Opponent loses next turn"](https://magic.wizards.com/en/news/making-magic/creation-magic-gathering-2013-03-12). Garfield called it his first real lesson in how hard card wording is.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Deck size | 30 cards |
| Opening hand | 4 |
| Health each | 20 |
| Energy | 1 on turn one, one more each turn, up to 8 |
| First set | 60 different cards |
| One match | 10 minutes |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more cards" | Each new one must be tested against all the old ones | Medium to large |
| "I want card packs" | Random rewards, odds, duplicates and possibly legal duties | Medium to large |
| "I want to trade" | Accounts, a server that owns the collection, and protection from scams | Large |
| "I want shiny cards" | A visual effect only | Small |
| "I want to play my friends online" | A server that keeps hands secret and checks every move | Large |
| "I want a smarter computer" | Planning ahead with hidden cards is hard | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can a new player finish a match?** Add a guided first game and starter decks.
2. **Is it clear what just happened?** Highlight the card, its target and the result.
3. **Are there real choices?** Give more than "play the biggest card".
4. **Do several kinds of deck win?** Adjust cards that are in every winner.
5. **Do bad starting hands ruin games?** Let players swap opening cards once.
6. **Does it feel good to play a card?** Add movement and sound.

## What usually goes wrong

- **Unclear wording.** Use one word for one thing, and test the text on others.
- **Power creep.** Each new set is stronger, so old cards become useless. Add new ideas, not bigger numbers.
- **Buying wins.** If strong cards are hard to get, newer players lose and leave.
- **A rules tangle.** Reuse a few shared effects.
- **No opponents.** Keep a computer opponent.

**Caution:** random packs bought with money are compared to gambling, and many card players are children. Check current laws and store rules, and get advice before selling anything. Don't copy another game's art or characters.

## Art, sound and technical needs

- **Art:** one picture per card, one frame design, and text readable on a phone.
- **Sound:** draw, play, attack, turn start and win.
- **Technical:** keep cards in data files (lists outside the code). Online, the server must shuffle and hold the hidden cards to stop cheating.

## The smallest version worth making

Two ready-made decks of 30 cards, 20 different cards, one computer opponent, no collection. Try them on paper first.

## Mixes well with

Card battler, Creature collector, Turn-based RPG, Board game

## Copy and paste this

> Help me make a trading card game for [phone/computer/browser] about [my own idea]. Start with 20 cards, two ready-made decks and a simple computer opponent, using plain rectangles. Write the turn rules in plain words first and ask me to agree them. No packs, money or trading. Keep cards in data files and give me a plan before coding.

## Sources

- [Collectible card game, Wikipedia](https://en.wikipedia.org/wiki/Collectible_card_game)
- [The creation of Magic, by Richard Garfield](https://magic.wizards.com/en/news/making-magic/creation-magic-gathering-2013-03-12)
- [A Hearthstone designer on power creep, GameSpot](https://www.gamespot.com/articles/hearthstone-dev-addresses-power-creeping-concerns/1100-6430432/)
