# Live-stream audience game

> **Also called:** audience participation game, chat plays game, Twitch plays, stream interactive game, chat game, viewer interaction game, Twitch integration game, crowd play, community-controlled game
> **You might say:** "a game my chat can play while I stream", "like Twitch Plays Pokémon", "viewers type something and it happens in the game", "my followers vote on what happens to me"
> **Games like this:** Twitch Plays Pokémon, Choice Chamber, Marbles on Stream
> **Not quite this?** Friends in the room joining on their phones: *Phone-as-controller game*. A shared world to chat and hang out in: *Social hangout world*. A quiz that isn't built around a stream: *Trivia and quiz*.

**In one sentence:** people watching a live stream change what happens in the game by typing or voting.

**How hard for one person:** 3 out of 5 for one streaming site and a few chat commands. Your own panel or buttons inside the video page, accounts or huge crowds push it to 4.

## What the player keeps doing

The streamer plays → the game offers a choice → viewers type or tap → the game counts it → everyone sees what happened → the next choice opens.

**Viewers must be able to see that they made a difference.**

## What it needs

**Must have**
- One or two very simple commands, shown on screen
- Allowance for delay: viewers see the stream late, so their input arrives late
- Limits on how often each person can act, and on what they can trigger
- A filter for names and messages before they appear on screen
- A streamer's pause, mute and "switch chat off" button

**Add later**
- Points, teams and on-screen buttons for viewers

**Skip at first**
- Anything needing split-second timing from viewers
- Free typing that appears on screen
- Several streaming sites at once

## Keep the chat safe

Check viewer names as well as messages. Offer fixed options rather than free writing. Never let one person crash the game, erase saves or end the stream. Avoid flashing effects, especially ones viewers can set off again and again, because flashing can trigger seizures. Children may be watching, and rules on collecting viewer details vary by country and site, so store as little as you can and check the current rules.

## Starting numbers

| Thing | Start with |
|---|---|
| Time to vote | 30 to 60 seconds |
| Choices per vote | 2 to 4 |
| Wait before one viewer can act again | 10 to 30 seconds |
| Viewers needed to play | 1 |

These are guesses to test.

**From a real game:** in Twitch Plays Pokémon, typed commands became button presses in one shared game. A "Democracy" mode was added that counted votes before moving, and many players protested. It was later reworked so that viewers could vote between it and the free-for-all "Anarchy". ([Wikipedia](https://en.wikipedia.org/wiki/Twitch_Plays_Pok%C3%A9mon))

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "Chat picks what happens next" | A timed vote with a few options | Small |
| "Viewers' names should appear" | Easy to show, but needs filtering and a way to remove someone | Medium |
| "Let chat send enemies at me" | Limits, a queue and a cap, or the screen floods | Medium |
| "Everyone gets their own character" | Joining, leaving, crowd sizes and a readable screen | Large |
| "Let them pay or use channel points" | Site rules, refunds and legal limits. Check them first | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can a newcomer join in ten seconds?** Keep the command short and on screen.
2. **Is the result visible?** Show the vote filling up, the winner and who helped.
3. **Does the delay hurt?** Lengthen voting, or collect moves for the next round.
4. **Is it fun with three viewers and three hundred?** Change targets to suit the crowd.
5. **Can trolls ruin it?** Tighten limits and remove harmful options.
6. **Is the streamer still the show?** Keep panels small and give them things to talk about.

## What usually goes wrong

- **Designing for a huge crowd.** Many streams are small. A vote needing 50 people may never finish.
- **Chat only picks the worst thing.** Offer choices where every answer is fun.
- **Cluttered screen.** Instructions, votes and the game fight for room.
- **People leave mid-game.** Their turn must not block everyone else.

## Art, sound and technical needs

- **Art:** large text and bold shapes, because streams get squashed and are often watched on phones.
- **Sound:** one clear sound when a vote opens and one when it ends.
- **Technical:** the game reads chat through the streaming site's official connection, which may change. Never put secret keys (passwords for the connection) in shared code or on screen.

## The smallest version worth making

A tiny game where chat votes between two things every 30 seconds, with a visible timer, a pause button and a fake-viewer test mode.

## Mixes well with

Trivia and quiz, Action roguelite, Arcade score-chaser, Choose-your-own-adventure

## Copy and paste this

> Help me make a game my stream viewers can join, for [streaming site]. Start with a two-choice vote in chat and a fake-viewer test mode, before connecting to the real site. Filter names, limit how often each person can act, avoid flashing and give me a pause button. Check the site's current developer rules and tell me anything that will be hard to change later.

## Sources

- [Game Developer: designing for Twitch audiences](https://www.gamedeveloper.com/design/twitch-plays-everything-designing-for-a-new-frontier)
- [Research paper on design challenges in audience participation games](https://joseph.seering.org/papers/Glickman_etal_2018_Design_Challenges.pdf)
- [Wikipedia on Twitch Plays Pokémon](https://en.wikipedia.org/wiki/Twitch_Plays_Pok%C3%A9mon)
- [Jackbox Games on safety when streaming](https://www.jackboxgames.com/blog/safety-and-moderation-streaming-jackbox-games)
- [Xbox guideline on flashing and seizures](https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-118-photosensitivity)
