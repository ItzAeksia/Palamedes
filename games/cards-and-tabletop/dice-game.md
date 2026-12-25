# Dice game

> **Also called:** dice-rolling game, dice roller game, push-your-luck game, roll-and-write, roll and keep, dice poker, collectible dice game, Yacht or Yatzy style game
> **You might say:** "a game like Yahtzee", "like Farkle, where you decide whether to roll again", "you roll dice, keep the good ones and try to score the most"
> **Games like this:** Yahtzee, Farkle, Liar's Dice, Shut the Box
> **Not quite this?** Rolling only to move a piece: *Board game*. A board with minigames for a group: *Party board game*. Dice that power fights in runs you restart: *Roguelike deck-builder*. Slot machines, roulette and betting: *Casino-style games*.

**In one sentence:** you roll dice and then decide what to do with the result, such as keep, reroll, place or bluff.

**How hard for one person:** 2 out of 5. The rules are small. Online play against others makes it 3 or 4 out of 5.

## What the player keeps doing

Roll → look at the result → choose what to keep or use → risk another roll, or stop → score → pass the turn or face the next target.

The fun is **hoping, then deciding**. Without a decision it is only watching.

## What it needs

**Must have**
- Fair random rolls
- A real choice after most rolls
- Scoring shown before the player commits
- Clear turns and a clear end
- A computer opponent or a score to beat

**Add later**
- Special dice and powers
- Daily challenges and records
- Play with friends

**Skip at first**
- Realistic 3D dice physics
- Dozens of special dice
- Online rooms

## Give luck a choice

| Idea | What the player decides |
|---|---|
| Hold and reroll | Which dice to keep |
| Push your luck | Bank the points now, or roll on and risk losing them |
| Place dice | Which slot or action gets each die |
| Bluff | Whether to believe what another player claims |
| Build your dice | Which faces to upgrade between rounds |

**From a real game:** Terry Cavanagh, maker of Dicey Dungeons, [tried a grid of dice](https://gamedeveloper.com/design/witch-craft-how-i-dicey-dungeons-i-balances-chance-and-predictability) for the Witch character, but often half the rolled dice could not be used. The later design has six slots, one for each die face, and a spare die can still hit an enemy for one damage.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Dice | 5 six-sided |
| Rolls each turn | 3 |
| Roll animation | Under 1 second, and skippable |
| One game | 5 to 15 minutes |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want 3D rolling dice" | Looks and physics. Pick the number first, or check the landing carefully | Medium |
| "I want special dice" | New faces and rules to balance | Medium |
| "I want to play my friends on one phone" | Passing turns and hiding dice if bluffing | Small to medium |
| "I want online play" | A server that rolls the dice, rooms and players who leave | Large |
| "I want a smarter computer" | Working out odds is easy for simple games, bluffing is harder | Medium |
| "I want to bet coins" | It moves towards gambling. Stop and think first | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is there a real choice?** Add holding, placing or banking.
2. **Can I see my options?** Show what each choice would score.
3. **Does a bad roll still do something?** Give a small use for leftover dice.
4. **Does the roll feel good?** Add a rattle, a bounce and a clear result.
5. **Is it too slow?** Let players tap to skip.
6. **Is each game alike?** Add goals or dice that change the plan.

## What usually goes wrong

- **All luck.** If choices don't change the result, players stop caring.
- **"The dice are rigged."** Some online Catan players [complain this way](https://forum.boardgamearena.com/viewtopic.php?p=201466). Use a good random number source and show a history of rolls.
- **Secretly helping luck.** If the game bends odds, shown numbers mislead. Keep them honest.
- **Hidden odds.** One strategy designer found [showing exact chances](https://www.gamedeveloper.com/game-platforms/analysis-soren-johnson-on-playing-the-odds) made players much happier in Civilization IV.
- **Unfair comebacks.** One lucky roll shouldn't undo a whole game.

**Caution:** dice are used in gambling. Avoid real money and paid rerolls, take care if children play, and check current laws, age ratings and store rules.

## Art, sound and technical needs

- **Art:** large, clear dice faces, using dots or symbols as well as colour.
- **Sound:** rattle, roll, hold, score and lose-it-all.
- **Technical:** decide the result in code, then animate it. For online play the server rolls. A saved seed (a starting number) can repeat rolls while testing.

## The smallest version worth making

Five dice, three rolls, hold buttons, six ways to score and one player chasing a best score. Use your own name and scoring if you plan to publish.

## Mixes well with

Roguelike deck-builder, Board game, Turn-based RPG, Party board game

## Copy and paste this

> Help me make a dice game for [phone/computer/browser]. Start with five dice, hold and reroll, and my own simple scoring list. Show what each choice would score before I pick it. No betting or money. Keep the scoring rules separate from the screen, test them, and show me a plain version first.

## Sources

- [Dice game, Wikipedia](https://en.wikipedia.org/wiki/Dice_game)
- [How Dicey Dungeons balances chance, Game Developer](https://gamedeveloper.com/design/witch-craft-how-i-dicey-dungeons-i-balances-chance-and-predictability)
- [Soren Johnson on playing the odds](https://www.gamedeveloper.com/game-platforms/analysis-soren-johnson-on-playing-the-odds)
- [Players discussing dice luck, Board Game Arena forum](https://forum.boardgamearena.com/viewtopic.php?p=201466)
