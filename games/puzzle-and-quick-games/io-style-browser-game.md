# Io-style browser game

> **Also called:** .io game, io game, browser multiplayer game, web arena game, grow-and-eat game
> **You might say:** "a game like Agar.io", "like Slither.io", "you open a web page, type a name and you're playing with strangers", "start tiny, eat things and get huge"
> **Games like this:** Agar.io, Slither.io, Diep.io
> **Not quite this?** Set teams, lanes and a base to destroy: *MOBA*. A shrinking map and one winner: *Battle royale*. A lasting online world where you keep your character: *MMO*. A tiny game played alone: *Hyper-casual*.

**In one sentence:** a simple online game in the web browser where you join at once and compete with many other people.

**How hard for one person:** 3 out of 5. The rules and art are small. Online play is the game, so it cannot be left out: a server (a computer that runs the shared match) costs time and often money.

## What the player keeps doing

Type a name → join → collect → grow or upgrade → fight or avoid others → climb the score table → get knocked out → join again.

The fun is **rising from nothing and risking it all.**

## What it needs

**Must have**
- A page that loads fast and needs no account
- One or two simple controls, on keyboard and touch
- Things to collect, a way to grow and a way to lose
- A live score table
- Joining and rejoining in seconds

**Add later**
- Team or other modes
- Private rooms with a link to share
- Looks to unlock and upgrade choices

**Skip at first**
- Accounts and friend lists
- Many modes
- Payments

## Keeping big players beatable

The biggest player tends to get bigger. Give the small ones a chance.

| Idea | What it does |
|---|---|
| Size slows you down | Small players can escape |
| Big players drop loot when they lose | Everyone has a reason to hunt them |
| A risky move, such as splitting or boosting | Size becomes something you can waste |
| Short safety after joining | No instant knock-outs |

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Players in one room | 10 to 20 |
| Loading time | Under 5 seconds |
| Time to learn the rules | Under 1 minute |
| Safety after joining | 3 seconds |

The loading and learning targets follow [one developer's talk](https://gitnation.com/contents/lessons-from-7-years-of-io-games-what-works-what-doesnt-work-where-to-go-from-here).

**From a real game:** Agar.io's maker shared an address so people on internet forums could [test it before the proper launch](https://en.wikipedia.org/wiki/Agar.io). Adverts in the game covered the server costs. A rough shared test can come very early.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want skins" (new looks) | Easy if only the look changes. Player uploads need checking | Small to medium |
| "I want to play with just my friends" | Private rooms and share links | Medium |
| "I want teams" | Shared goals, colours and new balance | Medium |
| "I want computer players" | Bots (computer-run players) to fill quiet rooms. Say that they are bots | Medium |
| "I want thousands playing" | Many servers, rooms and ongoing costs | Large |
| "I want it on phones" | Touch controls and a screen where thumbs don't hide the action | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does it respond smoothly online?** Hide delay between a press and the result.
2. **Can a newcomer survive half a minute?** Give safety and a quiet place to start.
3. **Is it clear who is dangerous?** Use size, colour and names.
4. **Is there a clever move?** Add one risky skill.
5. **Is the room lively?** Use a smaller map or honest bots.
6. **Does losing invite another go?** Show the best size reached and rejoin in one press.

## What usually goes wrong

- **Lag** (delay over the internet) causes deaths that feel unfair. Test with players far away.
- **Cheating.** The server must decide movement, growth and who was hit.
- **Empty rooms.** An online game with nobody in it feels broken.
- **Same every time.** One reviewer called Agar.io [repetitive](https://en.wikipedia.org/wiki/Agar.io). Plan one or two things to change it up.
- **Weak controls on touch.** A [Pocket Gamer writer](https://www.pocketgamer.com/articles/070221/7-reasons-why-slither-io-sucks/) complained that thumbs covered Slither.io's screen.
- **Children and strangers.** These games can be played at school. Filter or limit names, be very careful with chat, collect as little data as possible and check the law.

## Art, sound and technical needs

- **Art:** circles, lines and bright flat colours can be the whole style.
- **Sound:** collecting, boosting, a knock-out and reaching the top.
- **Technical:** the server runs the game and sends each player only what is near them. Slither.io's maker said the hardest part was [keeping each server steady with 600 players](https://www.pocketgamer.com/articles/070063/interview-the-future-of-slither-io-and-tips-direct-from-the-developer/), so start far smaller.

## The smallest version worth making

One room, one map, dots to eat, growing, eating smaller players, a score table and rejoin. Test it with three friends.

## Mixes well with

Arcade score-chaser, Battle royale, Top-down / twin-stick shooter, Social hangout world, Idle / clicker

## Copy and paste this

> Help me make a small io-style browser game. Players type a name and join with no account. They move, eat dots, grow, and can eat smaller players. Let the server decide everything important. Start with one room of 10 people and plain circles. Explain how to test it with friends and what hosting it may cost me.

## Sources

- [Wikipedia: .io games](https://en.wikipedia.org/wiki/.io_games)
- [Wikipedia: Agar.io](https://en.wikipedia.org/wiki/Agar.io)
- [Pocket Gamer: Slither.io's maker answers questions](https://www.pocketgamer.com/articles/070063/interview-the-future-of-slither-io-and-tips-direct-from-the-developer/)
- [A developer's talk on seven years of io games](https://gitnation.com/contents/lessons-from-7-years-of-io-games-what-works-what-doesnt-work-where-to-go-from-here)
- [Pocket Gamer: complaints about Slither.io](https://www.pocketgamer.com/articles/070221/7-reasons-why-slither-io-sucks/)
