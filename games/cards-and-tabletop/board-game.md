# Board game

> **Also called:** digital board game, tabletop game, online board game, board game adaptation, strategy board game, abstract strategy game, eurogame, race game
> **You might say:** "a game like Monopoly but my own", "like chess or ludo on a phone", "players take turns moving pieces on a board"
> **Games like this:** Chess, Draughts (checkers), Ludo, Catan
> **Not quite this?** A board with lots of minigames for a group: *Party board game*. A table where people move pieces and apply rules themselves: *Virtual tabletop*. Mostly rolling and scoring dice: *Dice game*. Commanding soldiers with many abilities: *Turn-based tactics*.

**In one sentence:** players take turns moving pieces or placing things on a shared board, and the computer makes sure the rules are followed.

**How hard for one person:** 3 out of 5 with a computer opponent. Simple classics are 2, and online play makes it 4 out of 5.

## What the player keeps doing

Look at the board → think about choices → take a turn → see what changed → watch the others → adjust the plan → win or lose.

The fun is **making a clever choice and seeing it pay off**.

## What it needs

**Must have**
- Complete written rules, including ties and odd cases
- A board where it is clear whose turn it is and what is allowed
- Legal-move checks
- Play for two or more on one device
- Saving a half-finished game

**Add later**
- Computer opponents at different strengths
- A guided first game
- Online play, including turns taken hours apart
- Replays and more boards

**Skip at first**
- 3D pieces and animated scenery
- Expansions
- Ranked play

## Paper first

If the game is your own idea, make it from card, coins and scrap paper, and play it with people before any code. Changing a rule then takes a minute.

| Test | Ask |
|---|---|
| First turn | Could someone start without you explaining? |
| Middle | Does everyone still have a chance? |
| Waiting | Is there anything to think about on others' turns? |
| Ending | Does it finish, and is the winner clear? |

**From a real game:** Klaus Teuber's first draft of Catan was very big, with several islands and ships. [It took nearly four years](https://www.npr.org/2020/08/07/897271885) to cut it down to one island. The sea exploring later came out as an add-on.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Players | 2 to 4 |
| One game | 15 to 30 minutes |
| Choices on a typical turn | 3 to 6 |
| Computer's turn | 1 or 2 seconds, with moves shown |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want to play against the computer" | Random legal moves are small. A good opponent is hard | Medium to large |
| "I want to play online" | Accounts or room codes, a server, reconnecting and players who leave | Large |
| "I want it in 3D" | Models, camera and harder tapping, with the same rules | Medium to large |
| "I want new pieces or cards" | New rules to test against all the old ones | Medium |
| "I want a new board" | Easy if the board is kept in a data file (a list outside the code) | Small to medium |
| "I want house rules" | Each switch doubles some of the testing | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is it obvious what I can do?** Highlight legal moves and say why others are not allowed.
2. **Can I see what just happened?** Animate moves and keep a short history.
3. **Can a newcomer learn it?** Teach by playing, one rule at a time.
4. **Is it too slow?** Add speed settings and skip waiting.
5. **Are mistakes forgiven?** Allow undo where nothing hidden was revealed.
6. **Does one tactic always win?** Change costs or turn order, then test again.

## What usually goes wrong

- **Rules left in someone's head.** Code needs an answer for every case.
- **Faithful but unfriendly.** A screen can do the setup and counting, so let it.
- **Tiny boards on phones.** Allow zooming and tap once to choose, again to confirm.
- **Weak or slow computer players.** Start simple and test how long each turn takes.
- **Copying a named game.** Old games such as chess are usually free to use. Names, art and rule text of modern ones are usually protected, so check and ask permission.

## Art, sound and technical needs

- **Art:** pieces told apart by shape as well as colour.
- **Sound:** your turn, move, capture, dice and winning.
- **Technical:** keep the rules apart from the pictures. Store each move in a list, which gives undo, replays and online play a solid base.

## The smallest version worth making

One board, two players on one device, legal moves only, and a winner screen. No computer player yet.

## Mixes well with

Dice game, Trading card game, Roguelike deck-builder, Trivia and quiz

## Copy and paste this

> Help me turn this board game idea into a game for [phone/computer/browser]: [describe it]. First ask me questions until the rules are complete and write them down. Then build two players on one device with plain shapes and tests for the rules. Tell me before adding online play or a computer opponent.

## Sources

- [NPR on how Catan was made](https://www.npr.org/2020/08/07/897271885)
- [When digital board games beat the originals, Game Developer](https://gamedeveloper.com/design/when-digital-versions-of-board-games-surpass-the-originals)
- [Digital tabletop game, Wikipedia](https://en.wikipedia.org/wiki/Digital_tabletop_game)
- [Klaus Teuber, Wikipedia](https://en.wikipedia.org/wiki/Klaus_Teuber)
