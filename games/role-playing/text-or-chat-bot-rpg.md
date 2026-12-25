# Text or chat-bot RPG

> **Also called:** text RPG, text-based RPG, chat-bot RPG, Discord RPG bot, Telegram RPG bot, MUD (multi-user dungeon), online text RPG, BBS door game (an old name), command-based RPG
> **You might say:** "a game like EPIC RPG", "I type commands in our chat and my character fights", "a bot in our server where we level up", "an RPG with just words and buttons, no graphics"
> **Games like this:** EPIC RPG, IdleRPG, Legend of the Red Dragon, MUD1
> **Not quite this?** A written story with puzzles, usually alone: *Text adventure*. Reading and picking from options: *Choose-your-own-adventure*. A graphical online world: *MMO*. Other games inside a messaging app: *Games played inside chat apps*.

**In one sentence:** you play a character by typing commands or pressing buttons, and the game answers in words.

**How hard for one person:** 2 out of 5 for a small one, as there is little art. A shared world with trading that many people use is 3 or 4 out of 5.

## What the player keeps doing

Send a command → read the result → gain experience and items → upgrade → wait or explore → compare with friends → come back.

Three shapes are common: a **chat bot** in a group, a **MUD** where players share rooms described in words, and a **play-by-post** game, where people take turns writing, sometimes with no computer rules at all. Ask which they mean.

## What it needs

**Must have**
- A few commands, or buttons, that are easy to find
- Short, clear replies
- Saved characters
- Something to decide, not only something to press
- Waiting times between actions, called cooldowns, if rewards are automatic

**Add later**
- Bosses a group fights together
- Trading, guilds (player clubs) and leaderboards
- Events and rare finds

**Skip at first**
- Player trading
- Hundreds of commands
- Paid advantages

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Commands | 5 to 8 |
| One reply | Fits on a phone screen |
| Main action cooldown | 1 to 5 minutes |
| Monster kinds | 10 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want pictures" | Art for monsters and items, shown with replies | Medium |
| "I want buttons" | Menus in place of typing | Small to medium |
| "I want trading" | Safe swaps, and guards against scams and spare accounts | Large |
| "I want a shared boss" | Many people acting at once, with fair rewards | Medium to large |
| "I want it on two chat apps" | Each app has its own rules and tools | Medium to large |
| "Let people pay for stuff" | Payment rules, app rules and care over children | Large |

**From a real game:** the first version of Legend of the Red Dragon, a game on dial-up bulletin boards, had [only chatting and flirting](https://en.wikipedia.org/wiki/Legend_of_the_Red_Dragon). Its maker, Seth Robinson, wanted something to bring people back, and later added a limited number of turns per day. A small game with a reason to return can grow.

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can a newcomer start?** A single start command that says what to do next.
2. **Are replies easy to read?** Shorten them and put the result first.
3. **Is there a choice?** Pick a path, a risk or a fighting style.
4. **Is it only waiting?** Add something to do during cooldowns.
5. **Do people play together?** Add a shared goal.
6. **Is money piling up?** Add things worth spending it on.

## What usually goes wrong

- **Number goes up and nothing else.** Add decisions early.
- **Money loses value.** If every action creates coins and few remove them, prices soar.
- **Spare accounts.** People make extra ones to feed or rob. Limit what can be passed around.
- **The chat app changes its rules.** Discord, for one, limits which messages bots can read. Use the app's built-in commands, and check its current rules.
- **Children may be there.** Follow the app's age rules, keep content suitable, collect little personal data and moderate player writing.

## Art, sound and technical needs

- **Art:** optional. An icon and a few pictures go a long way.
- **Sound:** usually none in chat apps.
- **Technical:** a bot needs a computer that stays on, and a database (organised storage). Keep the bot's secret key private and out of public code. Handle two commands arriving at once, so items can't be copied. Make backups.

## The smallest version worth making

Start, fight, bag, shop and profile commands, five monsters, five items and one boss the whole group can hit.

## Mixes well with

Idle / clicker, Turn-based RPG, Creature collector, Text adventure, Social hangout world

## Copy and paste this

> Help me make a text RPG bot for [Discord/Telegram/website]. Start with five commands, saved characters and one monster. Use buttons where possible. Keep monsters and items in files I can edit, stop items being copied, and tell me how to keep the secret key safe. Plan first, in plain words.

## Sources

- [Online text-based role-playing games, Wikipedia](https://en.wikipedia.org/wiki/Online_text-based_role-playing_game)
- [Legend of the Red Dragon, Wikipedia](https://en.wikipedia.org/wiki/Legend_of_the_Red_Dragon)
- [Questions answered by a developer of a chat-bot game](https://dankmemer.lol/blogs/mels-july-qa)
- [Discord's guide to what bots can read](https://docs.discord.com/developers/gateway/you-might-not-need-a-privileged-intent)
- [Richard Bartle on making the first MUD](https://www.engadget.com/2011-04-12-the-game-archaeologist-plays-with-muds-a-talk-with-richard-bart.html)
