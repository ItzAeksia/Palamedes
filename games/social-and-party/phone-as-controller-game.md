# Phone-as-controller game

> **Also called:** phone controller party game, room code game, Jackbox-style game, second screen game, companion app game, couch party game
> **You might say:** "a game like Jackbox", "the game's on the TV and everyone joins on their phone", "type a code and you're in", "no controllers, we just use our phones"
> **Games like this:** The Jackbox Party Pack, games on AirConsole, Drawful
> **Not quite this?** Everyone shares one screen with ordinary controllers: *Party minigames*. A board with turns and minigames: *Party board game*. Each person plays inside a messaging app: *Games played inside chat apps*. Viewers of a live video steer the game: *Live-stream audience game*.

**In one sentence:** one big screen shows the game, and each player's own phone is their controller and private view.

**How hard for one person:** 4 out of 5. You're really building two screens and a link between them.

## What the player keeps doing

Scan or type a code → pick a name → get a prompt on the phone → answer, draw or press → watch the big screen → laugh and vote → next round.

The fun is **the room**. The phone should be quick to use.

## What it needs

**Must have**
- Joining through a phone's web browser with a short room code
- A big screen that's readable from the sofa
- Phone screens that show only what's needed now
- Reconnecting without losing your place
- A host who can start, pause and remove players

**Add later**
- More round types
- An audience who can vote
- Remote play over a video call

**Skip at first**
- A separate app to install
- Fast action needing split-second timing
- Accounts

## Two kinds of game

| Kind | Phone use | Watch out for |
|---|---|---|
| Rounds (typing, drawing, voting) | Players can look down | Waiting for slow people |
| Action (moving, jumping) | Eyes stay on the big screen | Delay between press and result |

For action games, one AirConsole article suggests [no more than four large buttons, one in each corner](https://www.gamedeveloper.com/design/airconsole-using-smartphones-as-controllers), so thumbs find them without looking.

## Starting numbers

Estimates to test.

| Thing | Start with |
|---|---|
| Players | 3 to 8 |
| Room code | 4 letters |
| Time to type an answer | 60 to 90 seconds |
| One game | 10 to 15 minutes |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more games" | A new big screen and phone screens for each | Medium to large |
| "I want it without internet" | One device hosts on the home network, which can be fiddly | Large |
| "I want people far away to join" | They need to see the big screen, so use screen sharing | Small to medium |
| "I want tilt controls" | Phone sensors, permission prompts and calibrating (setting the starting position) | Medium |
| "I want an audience" | Many connections and a simple vote | Medium |
| "I want longer timers" | A host setting | Small |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can someone join in under a minute?** Show the address and code very large.
2. **Do people know where to look?** The phone should say "Look at the screen."
3. **Does a locked or dropped phone recover?** Return them to the same seat.
4. **Is one slow player holding everyone up?** Use a timer and a safe default.
5. **Are the reveals fun?** Show answers one at a time.

## What usually goes wrong

- **Phones drop out.** In a Jackbox survey, a player [found disconnecting mid-game frustrating](https://jackboxgames.com/responding-to-your-questions-from-the-jackbox-customer-survey). Jackbox's advice was to refresh and tap Reconnect.
- **Something blocks joining.** Jackbox lists [VPNs and ad blockers](https://support.jackboxgames.com/hc/en-us/articles/15794785923223-I-m-having-trouble-connecting-my-device-to-the-game) (tools that hide your connection or block adverts) among possible causes.
- **Forgotten joiners and leavers.** AirConsole's guidance says to [check what happens mid-game](https://developers.airconsole.com/best-practices) and when too many devices connect.
- **Nasty or private words on the big screen.** Give the host remove and hide tools. For children, use private rooms, set prompts where possible, and check current privacy and age rules.

**From a real game:** Jackbox once had a separate controller app. Its chief executive, Mike Bilder, [learned from it that "an app was friction"](https://www.nintendolife.com/features/time-to-laughter-is-like-zero-jackbox-games-ceo-on-quiplash-t-shirts-and-10-years-of-party-packs), meaning an extra hurdle, and the company moved to phone web browsers.

## Art, sound and technical needs

- **Art:** huge text on the big screen, big buttons on phones.
- **Sound:** play it from the main screen only, with joining and time-up cues.
- **Technical:** a small server passes messages and holds the game state (who's in, scores and answers). It costs money to run, so check prices.

## The smallest version worth making

One room, a code, three to eight players, one question round, voting, scores and reconnecting. Test with real phones, not only browser tabs.

## Mixes well with

Trivia and quiz, Drawing and art game, Social deduction, Party minigames, Party board game

## Copy and paste this

> Help me make a phone-as-controller party game. A computer or TV browser shows the game, and players join on phone browsers with a 4-letter code. Start with one typing and voting round. Phones must reconnect to the same player. Give me a plan first, say what hosting it involves, and tell me how to test it.

## Sources

- [Jackbox's chief executive interviewed, Nintendo Life](https://www.nintendolife.com/features/time-to-laughter-is-like-zero-jackbox-games-ceo-on-quiplash-t-shirts-and-10-years-of-party-packs)
- [Phones as controllers, Game Developer](https://www.gamedeveloper.com/design/airconsole-using-smartphones-as-controllers)
- [AirConsole best practices](https://developers.airconsole.com/best-practices)
- [Jackbox answers a player survey](https://jackboxgames.com/responding-to-your-questions-from-the-jackbox-customer-survey)
