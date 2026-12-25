# Card battler

> **Also called:** card battle game, card battling game, card strategy game, lane battler, lane card game, deck battler, card fighting game
> **You might say:** "a game like Marvel Snap", "like Clash Royale", "you put cards down and little fighters come out and battle"
> **Games like this:** Marvel Snap, Clash Royale, Gwent, Triple Triad
> **Not quite this?** A large collection with trading and long duels: *Trading card game*. Building a deck during one run, then losing it: *Roguelike deck-builder*. You buy a team that fights by itself: *Auto-battler*. Building a base and army with no cards: *Real-time strategy*.

**In one sentence:** you use a small set of cards to fight an opponent, where each card is a fighter, attack or trick.

**How hard for one person:** 3 out of 5 with turns and a computer opponent. Live online battles make it 5 out of 5.

## What the player keeps doing

Pick a few cards → watch what the opponent does → spend energy to play one in the right place → see the result → win or lose quickly → adjust the cards.

The fun is **the right card, in the right place, at the right moment**.

## What it needs

**Must have**
- A small deck and hand that are easy to see
- Energy (or a similar limit) that refills
- Places that matter, such as lanes or a grid
- A clear way to win
- A computer opponent

**Add later**
- More cards to unlock
- Special places that change the rules
- Online play and ranking
- A story, or a run of harder opponents

**Skip at first**
- Live online battles
- Card levels that raise strength
- A shop

## Turns or live battle

Settle this first, because it changes almost everything.

| Style | How it plays | What is hard |
|---|---|---|
| Take turns | Both think, then play | Making waiting short |
| Both choose, then reveal | Guessing games and bluffs | Showing what happened |
| Live | Cards go down at any moment | Speed, balance and online connections |

**From a real game:** the makers of Marvel Snap first played it [on the backs of business cards](https://developer.apple.com/news/?id=sosm2p7q), with names and powers written in pen. The foundations were set in about two days, then four years went on refining. One change was to show "Escaped!" instead of a defeat when a player retreats.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Deck size | 8 to 12 cards |
| Cards in hand | 4 |
| Places to play | 3 |
| Turns in a match | 6 |
| One match | 3 to 5 minutes |
| Different cards | 20 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more cards" | Each needs art, a job and testing against the others | Medium |
| "I want the fighters to move and attack" | Animation and movement rules for every card | Large |
| "I want to upgrade my cards" | Saving and new balance problems, especially against people | Medium to large |
| "I want new arenas" | New looks are small, new rules bigger | Small to medium |
| "I want to play against people" | A server, fair matching of opponents and cheat protection | Large |
| "I want to collect and trade them" | It is becoming a *Trading card game* | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can you tell who is winning?** Show the score for each place in big numbers.
2. **Does placing matter?** Give places different rules, or let cards affect neighbours.
3. **Is there a second guess?** Let players bluff, hold a card back or raise the stakes.
4. **Is one card always best?** Make it cost more or give it a weakness.
5. **Does a card landing feel exciting?** Add a drop, a sound and a short effect.
6. **Is a loss quick to shake off?** Shorten the end screen and offer a rematch.

## What usually goes wrong

- **Art before rules.** Test on paper first.
- **Too much text.** A card should be read at a glance.
- **Levels beat skill.** If paid or ground-out upgrades decide matches, people feel cheated.
- **Surprising players with big changes.** Supercell, maker of Clash Royale, [has described a backlash](https://mobilegamer.biz/how-did-we-misjudge-this-so-badly-what-supercell-learned-from-its-fierce-clash-royale-community/) to changes, and said lessons included explaining clearly and not springing surprises.
- **Nobody online.** Keep the computer opponent.

**Caution:** random card packs or paid boosts raise gambling and fairness worries, and children may play. Check current laws and store rules before selling anything.

## Art, sound and technical needs

- **Art:** clear shapes and colours that show your side and theirs. Cards must be readable on a small screen.
- **Sound:** card pick-up, landing, hit, energy ready and match end.
- **Technical:** keep card numbers in data files (lists outside the code). Online, the server must decide what happened.

## The smallest version worth making

Three lanes, ten cards, one computer opponent, six turns and a winner screen.

## Mixes well with

Trading card game, Tower defence, Auto-battler, Creature collector

## Copy and paste this

> Help me make a card battler for [phone/computer/browser] about [idea]. Use turns, not live play. Start with three lanes, ten cards, energy that goes up each turn and a simple computer opponent, all with plain boxes. Keep card numbers in one file so I can change them. Show me a plan first and tell me how to test if matches are fun.

## Sources

- [Behind the design of Marvel Snap, Apple](https://developer.apple.com/news/?id=sosm2p7q)
- [Ben Brode on making Marvel Snap, mobilegamer.biz](https://mobilegamer.biz/second-dinners-ben-brode-reveals-marvel-snaps-recipe-for-success-literally/)
- [What Supercell learned from Clash Royale players, mobilegamer.biz](https://mobilegamer.biz/how-did-we-misjudge-this-so-badly-what-supercell-learned-from-its-fierce-clash-royale-community/)
- [Digital collectible card games, Wikipedia](https://en.wikipedia.org/wiki/Digital_collectible_card_game)
