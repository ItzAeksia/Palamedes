# Tennis and racket sports

> **Also called:** tennis game, table tennis, ping pong, badminton game, squash game, padel, pickleball, racket game, paddle game, Pong clone
> **You might say:** "a game like Mario Tennis", "Pong but nicer", "hit the ball back and forth until someone misses"
> **Games like this:** Pong, Virtua Tennis, TopSpin, Mario Tennis
> **Not quite this?** Hitting a ball to break a wall of blocks: *Brick breaker*. A net and teams that keep the ball up by hand: *Cricket, rugby and volleyball*. One careful shot at a time: *Golf, pool and bowling*.

**In one sentence:** you get to the ball in time and send it back where your opponent can't reach it.

**How hard for one person:** 1 out of 5 for a Pong-style game, 2 to 3 for tennis with proper shots and a computer opponent. Online play adds a lot, because the ball moves fast and both players must agree where it is.

## What the player keeps doing

Read the shot → move into place → choose a shot → time the swing → recover to the middle → win or lose the point.

## What it needs

**Must have**
- Quick, responsive movement
- A swing that is clear and forgiving
- A ball whose height and landing spot are easy to judge
- A computer opponent that can be beaten
- Correct scoring and serving

**Add later**
- More shots: lob (high), drop (short), smash and spin
- Players with different strengths
- Tournaments, a career and doubles

**Skip at first**
- Realistic 3D bodies
- Many courts and outfits
- Real players and tournaments, which normally need permission
- Online play

## Make hitting the ball feel right

| Problem | What to ask for |
|---|---|
| I swung and missed for no clear reason | A slightly generous reach, and "early" or "late" messages |
| I can't tell where it will land | A shadow under the ball, or a landing mark |
| Moving and aiming at once is too hard | Let the game nudge the player towards the ball, with a setting to turn it off |
| Rallies all feel the same | Aim by timing or direction, and let the ball speed up |

**From a real game:** Pong's maker, Allan Alcorn, split each paddle into eight parts so the ball left at different angles, and made it speed up during a rally. A flaw also stopped the paddles reaching the top of the screen. Alcorn kept it, because it stopped two good players going on forever. ([Wikipedia](https://en.wikipedia.org/wiki/Pong))

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Match length | 3 to 5 minutes |
| Points to win | 7 or 11, or one short set of tennis |
| Ball speed | Slow, rising a little with each hit |
| Computer opponent | Waits a short moment before moving, and sometimes aims badly |
| Shot types at first | 2 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want special shots" | A charge bar, effects and a fair way to return them | Medium |
| "I want doubles" | A partner who covers the right space | Medium to large |
| "I want to swing my phone" | Motion controls, tested on real devices, with a safety warning | Large |
| "I want a career" | Opponents, training, saving and balance | Large |
| "I want two players on one phone" | Easy for Pong. Cramped for tennis | Small to medium |
| "I want to play online" | Handling delay so hits still feel fair | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the player move when asked?** Remove delay and sliding.
2. **Is timing understandable?** Show when the swing was good. TopSpin 2K25 added a timing meter for this. ([Push Square](https://pushsquare.com/features/interview-hangar-13-on-topspin-2k25s-triumphant-ps5-return))
3. **Do points end?** Make wide shots and risky hits matter. That game's director said they made errors more frequent to shorten rallies.
4. **Does the opponent have a style?** One hits deep, one rushes the net.
5. **Can you hear a great hit?** Use a sharper sound, a flash and a crowd reaction.

## What usually goes wrong

- **Endless rallies.** Speed up the ball or tire the players.
- **A computer that never misses.** Give it limits on speed and aim.
- **Flat ball.** Without a shadow, players can't judge height.
- **Needing the internet for solo play.** TopSpin 2K25 players complained that even single-player modes needed a connection, and server trouble stopped some playing. ([Push Square](https://www.pushsquare.com/news/2024/05/topspin-2k25-is-being-slaughtered-for-its-always-online-requirement-even-when-playing-solo))

## Art, sound and technical needs

- **Art:** ready, run, forehand, backhand, serve and celebrate. A bright ball against a calm court.
- **Sound:** racket hit, bounce, net, the call of "out" and crowd.
- **Technical:** store the ball's height separately from its place on court. Test on the slowest phone you expect people to use.

## The smallest version worth making

Two paddles, one ball, a computer opponent and first to 7. Then turn the paddles into players and add a serve and one more shot.

## Mixes well with

Sports manager, Life sim, Arcade score-chaser, Action roguelite

## Copy and paste this

> Help me make a [tennis/table tennis/badminton] game for [phone/computer/browser]. Start like Pong, with plain shapes and one computer opponent that sometimes misses. Get movement and hit timing right, and add a ball shadow, before any art. No real players or tournaments. Give me a plan and tell me how to test each step.

## Sources

- [Wikipedia on Pong](https://en.wikipedia.org/wiki/Pong)
- [Push Square interview about TopSpin 2K25](https://pushsquare.com/features/interview-hangar-13-on-topspin-2k25s-triumphant-ps5-return)
- [Push Square on TopSpin 2K25's online requirement](https://www.pushsquare.com/news/2024/05/topspin-2k25-is-being-slaughtered-for-its-always-online-requirement-even-when-playing-solo)
