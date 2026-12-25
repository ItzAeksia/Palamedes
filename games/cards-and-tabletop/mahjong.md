# Mahjong

> **Also called:** mah-jong, mah-jongg, mah jongg, riichi mahjong, Japanese mahjong, Hong Kong mahjong, American mahjong, mahjong solitaire, Shanghai, Taipei
> **You might say:** "a game like Mahjong Titans", "the one where you match pairs of tiles from a big pile", "the Chinese tile game four people play, a bit like a card game"
> **Games like this:** Mahjong Soul, Shanghai, Mahjong Titans, Taipei
> **Not quite this?** Swapping pieces to make rows of three: *Match-3 and tile matching*. Sorting playing cards on your own: *Solitaire*. Dice instead of tiles: *Dice game*.

**In one sentence:** mahjong means either a four-player game of building a winning hand from tiles, or a one-player game of clearing matching pairs from a pile.

**How hard for one person:** 2 out of 5 for pair matching. 4 out of 5 for the four-player game, and 5 out of 5 with online play.

## What the player keeps doing

**Pairs:** look for two matching free tiles → remove them → uncover more → clear the board or get stuck.

**Four players:** take a tile → decide what to keep → throw one away → watch the others → complete a hand and score.

## What it needs

**Must have**
- The right version chosen, with its rules written down
- Tiles that are easy to tell apart
- For pairs: layered layouts, free-tile checks, undo and a shuffle
- For four players: turns, claiming thrown tiles, win checking, scoring and three computer players

**Add later**
- More layouts or rulesets
- Hints, statistics and a daily board
- Online tables

**Skip at first**
- Several rulesets at once
- Ranked online play
- Paid characters or betting

## Which mahjong?

**Ask this before anything else.** "Mahjong" on a phone often means pair matching, which is a one-player puzzle.

| Version | What to know |
|---|---|
| Mahjong solitaire | Usually 144 tiles. A tile is free if nothing is on top and one side is open |
| Riichi (Japanese) | Usually 136 tiles. A winning hand needs at least one *yaku*, a named pattern or condition |
| Hong Kong | Often 144 tiles, including bonus tiles |
| American | A different game with its own tiles and hand lists. Check who owns any list you use |

**From a real game:** Brodie Lockard, a student paralysed from the neck down after a gymnastics accident, [made a mahjong solitaire game](https://tedium.co/2017/11/15/mahjong-shanghai-brodie-lockard/) in 1981 on a computer system called PLATO. In hospital, Lockard typed on it with a stick held in the mouth. The game later became Activision's Shanghai.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| First pairs layout | 72 tiles, two or three layers |
| First boards | Always solvable |
| Time to finish a pairs board | 3 to 8 minutes |
| Computer's thinking pause | Under 1 second |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more levels" | New tile layouts, each checked to be solvable | Small to medium |
| "I want pictures of my own on the tiles" | Fine for pairs, if each is clearly different | Small |
| "I want four players" | It is a different game, with turns, scoring and computer players | Large |
| "I want a smarter computer" | It must judge risk without seeing hidden tiles | Large |
| "I want to play my family online" | A server, rooms, hidden hands and reconnecting | Large |
| "I want it to teach me" | A guided round, hints and plain names for each pattern | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can the tiles be read?** Make symbols larger and add small numbers as an option.
2. **Is it clear what can be picked?** Dim blocked tiles, or highlight legal moves.
3. **Can the player recover?** Add undo, and shuffle when no pairs remain.
4. **Can a beginner see why they won or lost?** Show the pattern and the score.
5. **Is it too slow?** Shorten animations and computer turns.
6. **Does it sound like tiles?** A crisp click matters.

## What usually goes wrong

- **Building the wrong one.** Pair matching and four-player mahjong share tiles and little else.
- **Boards with no solution.** Build pairs layouts backwards from empty, placing matching pairs that can be removed again.
- **Scoring mistakes.** Write many example hands with correct scores and test against them.
- **"It's rigged."** Some players [accuse a mahjong game of pay-to-win](https://steamcommunity.com/app/2739990/discussions/0/4521135641324404637/?ctp=6). Shuffle fairly, keep the shuffle on the server and offer replays.
- **Online added at the end.** It is very hard to bolt on, so decide early.

**Caution:** mahjong is often played for money. Keep real money and paid chances out, and check age rating and store rules.

## Art, sound and technical needs

- **Art:** 34 main tile faces, plus bonus tiles if used. Shade edges so layers are obvious.
- **Sound:** pick up, place, match, claim and win.
- **Technical:** keep layouts in data files (lists outside the code). For four players, keep the rules separate from the screen so they can be tested.

## The smallest version worth making

One pairs layout of 72 tiles, always solvable, with undo and a win screen.

## Mixes well with

Solitaire, Board game, Roguelike deck-builder, Match-3 and tile matching

## Copy and paste this

> Help me make a mahjong game for [phone/computer/browser]. First ask me whether I mean matching pairs on my own or the four-player game. Start small with plain tiles, write tests for the rules, and give me a plan before coding.

## Sources

- [Mahjong, Wikipedia](https://en.wikipedia.org/wiki/Mahjong)
- [Japanese mahjong, Wikipedia](https://en.wikipedia.org/wiki/Japanese_mahjong)
- [Mahjong solitaire, Wikipedia](https://en.wikipedia.org/wiki/Mahjong_solitaire)
- [Brodie Lockard and Shanghai, Tedium](https://tedium.co/2017/11/15/mahjong-shanghai-brodie-lockard/)
- [A developer on adding multiplayer late](https://faustianbargainhunter.itch.io/game-on-mahjong/devlog/955322/multiplayer-in-hindsight)
