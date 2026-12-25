# Football

> **Also called:** soccer game, football game, footy game, football sim, arcade football, five-a-side game, street football, futsal game (indoor football), penalty shootout game, free kick game
> **You might say:** "a game like EA Sports FC (the old FIFA)", "like Sensible Soccer, seen from above", "kick a ball about and score goals with my team", "just the penalties"
> **Games like this:** EA Sports FC, eFootball, Sensible Soccer, Rematch
> **Not quite this?** Buying players and picking the team, not kicking the ball: *Sports manager*. American football, ice hockey or cars with a ball: *Team sports*. Basketball hoops: *Basketball*.

**In one sentence:** two teams try to kick a ball into each other's goal, and you control the players.

**How hard for one person:** 4 out of 5 for a full match with sensible computer players. A penalty or free kick game is a 1 or 2, and small five-a-side from above is a 3. Online matches make it 5.

## What the player keeps doing

Win the ball → pass or dribble forward → find space → shoot → defend the reply → restart after a goal → finish the match.

The fun is **building a move and seeing it end in a goal**.

## What it needs

**Must have**
- A ball that feels good to touch, pass and shoot
- Player switching that picks the one you expect
- Team-mates who find space and defend
- A goalkeeper who saves some shots, not all
- Goals, a clock and a restart

**Add later**
- Tackles with fouls, throw-ins, corners and offside
- Tactics, seasons and cups
- Local two-player
- A crowd, replays and commentary

**Skip at first**
- Eleven a side
- Real clubs and players
- Career modes
- Online play

## Make the ball feel right

| Problem | What to ask for |
|---|---|
| Ball sticks to feet | Small touches ahead of the runner |
| Ball runs away | Slower touches and easier control when walking |
| Passes go to the wrong player | Aim by the direction held, and show the target |
| Shooting feels random | Hold longer for more power, with a clear aim |
| Switching is confusing | Mark the current player and add a manual switch button |

**From a real game:** Behold the Kickmen's developer, Dan Marshall, [changed football's rules in his game](https://gamedeveloper.com/design/dan-marshall-rewrote-all-the-rules-for-i-behold-the-kickmen-i-), with a round pitch and extra goals for shooting from outside the box. Your game need not copy real rules if a change makes play better.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Players a side | 3, one of them the keeper |
| Match length | 4 minutes |
| Buttons | Pass, shoot or tackle, sprint |
| Goals per match | 3 to 6 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want 11 against 11" | Formations, far more decisions and a new camera view | Large |
| "I want real teams" | Names, badges, kits, players and faces usually need permission | Not a coding job |
| "I want offside" | A rule check at the moment of each pass, plus smarter runs | Medium |
| "I want tricks" | Each needs animation, a button and a way to defend it | Medium to large |
| "I want to manage the club" | Money, transfers and a league. See *Sports manager* | Large |
| "I want to play online" | A server and quick, fair syncing of ball and players | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do kick and control feel good?** Tune ball speed, touches and sounds.
2. **Does the right player respond?** Fix switching and passing.
3. **Do team-mates help?** Give runs, support and defending jobs.
4. **Is the keeper fair?** Mix great saves with visible mistakes.
5. **Can you see the play?** Adjust camera, team colours and ball shadow.
6. **Does a goal feel big?** Net movement, crowd noise and a short replay.

## What usually goes wrong

- **A frustrating computer.** Players in one [EA Sports FC 26 forum thread](https://forums.ea.com/discussions/fc-26-general-discussion-en/fc-26-gameplay-feedback-%E2%80%93-core-systems-are-fundamentally-broken/13210822) complain of passes to wrong targets, defenders losing shape and uneven goalkeeping.
- **The ball is an afterthought.** A developer of Rematch called it [the basic brick of the game](https://www.pcgamer.com/games/sports/rematch-devs-talk-balls-specifically-how-to-balance-the-balls-feel-with-function-its-the-basic-brick-of-the-game-its-like-an-atomic-component).
- **One-sided matches.** Marshall said winning by too much is boring and losing by too much is frustrating. Offer difficulty levels.
- **A messy first version.** He also wished he had restarted the code properly once it became a full game.

## Art, sound and technical needs

- **Art:** a clear ball, two strong team colours, pitch lines and a few animations.
- **Sound:** kick, whistle, post, net and crowd.
- **Technical:** computer players need jobs such as attack, mark and return. Keep ball and player numbers in one data file (a list you can edit).

## The smallest version worth making

One pitch from above, three a side, pass and shoot, simple keepers, a score and a timer. Use made-up teams.

## Mixes well with

Team sports, Sports manager, Party minigames, Arcade score-chaser, Card battler

## Copy and paste this

> Help me make a small football (soccer) game for [phone/computer/browser], seen from above. Start with one player, a ball and a goal, and make dribbling, passing and shooting feel good. Then add three a side and simple computer players. Use invented teams. Give me a plan first, and warn me before adding online play.

## Sources

- [Game Developer: Behold the Kickmen's rules](https://gamedeveloper.com/design/dan-marshall-rewrote-all-the-rules-for-i-behold-the-kickmen-i-)
- [PC Gamer: Rematch developers on the ball](https://www.pcgamer.com/games/sports/rematch-devs-talk-balls-specifically-how-to-balance-the-balls-feel-with-function-its-the-basic-brick-of-the-game-its-like-an-atomic-component)
- [EA forums: player feedback on FC 26](https://forums.ea.com/discussions/fc-26-general-discussion-en/fc-26-gameplay-feedback-%E2%80%93-core-systems-are-fundamentally-broken/13210822)
