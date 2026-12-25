# Games played inside chat apps

> **Also called:** chat game, chat app game, messaging app game, bot game, in-chat game, Discord game, Telegram game, iMessage game
> **You might say:** "a game we can play in our group chat", "something like GamePigeon", "I want a bot that runs games in our server", "tap a button in the chat and it opens"
> **Games like this:** GamePigeon, Pokétwo, Mudae
> **Not quite this?** Growing a character by commands over weeks: *Text or chat-bot RPG*. Phones steering a game on a shared screen: *Phone-as-controller game*. Viewers of a live video steer it: *Live-stream audience game*. A night of quick contests in its own app: *Party minigames*.

**In one sentence:** friends play without leaving the chat app, through messages, buttons or a small game window that opens inside it.

**How hard for one person:** 2 out of 5 for a small turn-based one. Live action for many players, or a bot used by many groups, makes it 3 or 4.

This describes where it's played, so pick the kind of game too.

## What the player keeps doing

See an invite or a friend's turn → tap or type → see the result in the chat → react and talk → come back for the next turn or round.

The fun is **doing something together where people already are.**

## What it needs

**Must have**
- One app chosen first
- Joining in one tap or one command
- Short rules shown when needed
- Results that fit on a phone screen
- A game that survives someone leaving halfway
- A way for group owners to limit or switch it off

**Add later**
- Scores for each group
- More game modes
- A second chat app

**Skip at first**
- Trading, money or prizes
- Daily reminders and private messages
- Accounts of your own

## Choose the shape

| Shape | Good for | Harder part |
|---|---|---|
| Messages and buttons | Quizzes, word and turn games | Limited looks, busy chats |
| A game window (a small web page inside the app) | Drawing, boards, action | More to build and test on phones |
| An app's own add-on system | Two player turns | Tied to certain devices |

Each app allows different things. Check its current developer pages.

## Keep it safe

- **The bot token is the bot's password.** Keep it out of code you share, screenshots and chat. Telegram's guide says to [treat it like a password](https://core.telegram.org/bots/tutorial). If it leaks, replace it at once.
- **Follow the app's rules.** For example, Discord's developer policy [bans unsolicited direct messages](https://support-dev.discord.com/hc/en-us/articles/8563934450327).
- **Collect little data.** Save only what the game needs, such as a player number and score. Don't store everyone's messages. Offer deletion.
- **Children.** Follow age rules, keep content suitable and give ways to report and block.
- **Money.** Avoid gambling, and check the rules and law before charging.

**From a real game:** Sabotage Studio ran a story game on Discord, and built a bot to check and reward its crowdfunding backers. [Thousands used it in the first hour](https://discord.com/developer-case-studies/sabotage), which set off Discord's spam filters and shut it down. Plan for everyone arriving at once.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Players in one round | 2 to 8 |
| One round | 1 to 5 minutes |
| Commands | 3 to 5 |
| Messages per turn | 1, edited where the app allows |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want pictures and animation" | A game window or generated images | Medium to large |
| "I want a leaderboard" | Saved scores, per group first, and cheat checks | Small to medium |
| "Put it on another app too" | New connections, buttons and rules | Medium to large |
| "It should remind people" | Opt-in only, and within app rules | Medium |
| "Add prizes or payments" | Store rules, law and children's safety | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can someone join at once?** One command, with a clear reply.
2. **Is the chat still pleasant?** Fewer messages, and a private reply for errors.
3. **Is it clear whose turn it is?** Name the player and show a time limit.
4. **Do players affect each other?** Add voting, guessing or teams.
5. **Does it survive problems?** Restart the bot mid-game and check nothing is lost.

## What usually goes wrong

- **Flooding the chat.** People mute or remove it.
- **Everyone presses at once.** Count each move only once.
- **The computer running it stops.** A bot needs somewhere that stays on.
- **The app changes.** Keep the game rules separate from the chat app code.

## Art, sound and technical needs

- **Art:** an icon and a few small pictures.
- **Sound:** none for message games.
- **Technical:** a program that stays on, saved data and backups, plus a web page if there's a game window.

## The smallest version worth making

One app, one game, three commands, saved scores, and one group of friends testing it.

## Mixes well with

Trivia and quiz, Word game, Drawing and art game, Social deduction, Dice game

## Copy and paste this

> Help me make a small game for [chat app]. Two to eight players, join with one command, one short round, scores per group. Keep the bot token out of the code, store only what's needed, and check the app's current rules. Plan first.

## Sources

- [Telegram's bot tutorial](https://core.telegram.org/bots/tutorial)
- [Telegram's gaming platform](https://core.telegram.org/bots/games)
- [Discord's developer policy](https://support-dev.discord.com/hc/en-us/articles/8563934450327)
- [Discord's design tips for in-chat games](https://docs.discord.com/developers/activities/design-patterns)
- [How Sabotage Studio used Discord](https://discord.com/developer-case-studies/sabotage)
- [GamePigeon, Wikipedia](https://en.wikipedia.org/wiki/GamePigeon)
