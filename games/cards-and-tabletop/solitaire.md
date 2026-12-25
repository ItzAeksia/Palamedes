# Solitaire

> **Also called:** patience, card solitaire, one-player card game, solitaire card game, kabal or kabale (Danish and Norwegian)
> **You might say:** "the card game that came with old computers", "like Klondike or FreeCell", "a card game you play on your own, sorting cards into piles"
> **Games like this:** Klondike, Spider, FreeCell, TriPeaks
> **Not quite this?** Cards are upgraded between fights and runs: *Roguelike deck-builder*. Matching pairs of tiles from a heap: *Mahjong*. Playing another person with your own collection: *Trading card game*. Number and picture puzzles without cards: *Jigsaw, sudoku and nonogram*.

**In one sentence:** you play alone, moving cards by fixed rules until they are all sorted or cleared, or you get stuck.

**How hard for one person:** 2 out of 5. The rules are small, but moving cards by touch or mouse takes care to get right.

## What the player keeps doing

Look at the table → find a legal move → make it → turn over something new → plan further ahead → win or get stuck → deal again.

The fun is **calm thinking and the neat feeling of clearing up**.

## What it needs

**Must have**
- One ruleset, written down exactly
- A shuffle, a deal and a check for every move
- Cards that are easy to move, by tapping or dragging
- Undo, restart and new game
- A win screen
- The game saved as you go

**Add later**
- A daily deal that everyone gets
- Statistics, such as wins in a row
- Hints, card designs and more rulesets

**Skip at first**
- Dozens of rulesets
- Coins, shops and levels
- Playing against others

## Which solitaire?

Ask this first. They are different games.

| Name | Roughly | Feels like |
|---|---|---|
| Klondike | Build four piles from ace up to king | The familiar one, with some luck |
| FreeCell | All cards face up, four spare spaces | Mostly planning |
| Spider | Build long runs in one suit | Longer and harder |
| TriPeaks or Golf | Clear cards one higher or lower | Quick and light |
| Pyramid | Remove pairs that add to 13 | Short sums |

## Winnable or not?

A random shuffle can give a deal nobody can win. You can leave that as part of the game, or check deals first with a **solver** (code that tries the moves to see if winning is possible).

**From a real game:** Windows FreeCell came with 32,000 numbered deals. Players in the Internet FreeCell Project shared them out to solve, and [only deal 11982 was found to be unwinnable](https://en.wikipedia.org/wiki/Microsoft_FreeCell). Numbering the deals made it possible to divide them up.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Card move animation | About 0.2 seconds |
| Undo | Unlimited |
| Cards turned from the pile | 1, with 3 as a harder option |
| One game | 3 to 10 minutes |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want nicer cards" | New card faces and backs that stay readable | Small to medium |
| "I want every game to be winnable" | A solver, or a list of checked deals | Medium |
| "I want Spider too" | A second set of rules and layout | Medium |
| "I want a daily challenge" | The same numbered deal for everyone on a date, plus results | Medium |
| "I want hints" | Showing any legal move is small, a good move is much harder | Small to medium |
| "I want to race my friends" | Same deal, compared scores. Live racing needs a server | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do cards move the way you expect?** Tap to send a card to the best place, and snap dropped cards.
2. **Can you read them on a phone?** Make the number and suit large in the corner.
3. **Can mistakes be undone?** Add undo and restart.
4. **Is it quick at the end?** Finish automatically once the win is certain.
5. **Does winning feel good?** Add a short burst of moving cards and a sound.
6. **Is there a reason to return?** Add a daily deal or personal records.

## What usually goes wrong

- **Rule slips.** Moving several cards at once and reusing the draw pile are easy to get wrong. Test them.
- **Fiddly dragging.** Fingers hide the card. Make touch areas generous.
- **"It's rigged."** Use a proper shuffle and show the deal number.
- **Ads in the way.** Players [complain about many ads between games](https://answers.microsoft.com/en-us/windows/forum/all/is-anyone-else-having-5-6-or-more-ads-show-up/18921b93-c623-4acb-a081-45d1610eeca3). Never put one in the middle of a game.
- **Looking like gambling.** Keep real money and betting out.

## Art, sound and technical needs

- **Art:** 52 cards, a back and a table. Check free art's licence (terms of use).
- **Sound:** shuffle, place, turn over and win, with an off switch.
- **Technical:** store each pile as a list. Save the deal number and the moves, which makes undo and bug reports easy.

## The smallest version worth making

Klondike, one card at a time, tap to move, undo, new game and a win message.

## Mixes well with

Roguelike deck-builder, Turn-based RPG, Tower defence, Hidden object

## Copy and paste this

> Help me make a solitaire game for [phone/computer/browser]. Start with Klondike only, drawing one card. Give each deal a number so I can replay it. Add tap to move, drag, unlimited undo and saving. Write tests for the move rules first, then show me a plain version before any art.

## Sources

- [Patience, Wikipedia](https://en.wikipedia.org/wiki/Patience_(game))
- [Microsoft FreeCell, Wikipedia](https://en.wikipedia.org/wiki/Microsoft_FreeCell)
- [How an intern made Microsoft Solitaire, Mental Floss](https://www.mentalfloss.com/article/76427/how-intern-developed-microsoft-solitaire)
- [Zach Gage on clear design, interview](https://jesperjuul.net/handmadepixels/interviews/gage.html)
