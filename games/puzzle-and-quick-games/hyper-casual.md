# Hyper-casual

> **Also called:** hypercasual game, one-tap game, one-button game, one-thumb game, instant game, snackable game, time-killer
> **You might say:** "a game like Flappy Bird", "a tiny phone game you understand straight away", "you just tap and try not to lose", "something to play while waiting for the bus"
> **Games like this:** Flappy Bird, Helix Jump, Stack
> **Not quite this?** Running forward for as long as you can: *Endless runner*. Chasing a high score with more depth: *Arcade score-chaser*. Numbers that keep growing while you tap or wait: *Idle / clicker*. Bouncing or climbing ever higher: *Vertical jumper*.

**In one sentence:** a very small game, usually for phones, with one simple action that anyone understands in seconds.

**How hard for one person:** 1 out of 5 for the game itself. Getting lots of people to find it, and earning money from it, is far harder than building it.

## What the player keeps doing

Tap, swipe or drag → see what happens → score or fail → try again at once.

Rounds are short. The pull is "I can do better than that".

## What it needs

**Must have**
- One action, such as tap, hold, swipe or drag
- Rules that are clear without any reading
- A response the instant you touch: movement, sound or a flash
- A score or level number
- Restarting in one tap

**Add later**
- New looks for the player's piece
- A few twists that appear after a while
- Light upgrades that carry over between rounds (often called hybrid-casual)

**Skip at first**
- A story and long menus
- Accounts and online score tables
- Adverts and purchases

## Making one action enough

Pick the action first, then ask what makes it tricky.

| Action | The tricky part could be |
|---|---|
| Tap | Timing: stack a block exactly |
| Hold and let go | Judging how far or how long |
| Drag | Steering past things |
| Swipe | Choosing a direction quickly |

Try several rough ideas and keep the replayed one. A [Unity guide](https://unity.com/resources/how-to-make-hyper-casual-games-part-1-designing) describes cycles of about two weeks, which makes weak ideas easier to drop.

**From a real game:** a solo developer's puzzle game, Chain Cube, showed a full-screen advert every 45 seconds, and [a publisher dropped it after testing](https://gamedeveloper.com/business/developing-a-hyper-casual-project-that-got-turned-down-by-a-publisher-because-of-the-metrics). Among later changes, forced adverts were made less frequent. The share of players coming back the next day rose from about 39% to 60%.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| One round | 10 to 60 seconds |
| Time to understand it | Under 5 seconds |
| Restart | Under 1 second |
| Ideas to try before choosing | 3 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want skins" (new looks) | Easy if only colour or shape changes | Small |
| "I want levels" | Level building, or rules that make levels, plus testing each is possible | Medium |
| "I want a shop and upgrades" | Coins, saving and balance | Medium |
| "I want a world score table" | A server (a computer that stores scores) and checks against cheats | Medium to large |
| "I want to make money with adverts" | An advert service, consent screens and current store rules. Check these first | Medium to large |
| "I want to race friends live" | Both phones must stay in step over the internet | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Can a stranger play with no help?** Watch one try, and say nothing.
2. **Does touch respond instantly?** Fix delay and missed taps.
3. **Was losing fair?** Make the mistake easy to see.
4. **Does success feel good?** Add a sound, a bounce and a small burst.
5. **Does minute two differ from minute one?** Add one new twist.
6. **Is there a reason to return?** Show the best score or a small goal.

## What usually goes wrong

- **Too much is added.** Each extra system makes it less instant.
- **Endless polishing of a dull idea.** Try another action instead.
- **Adverts crowd out play.** Start with none. Later, let players choose to watch for a reward.
- **Expecting a hit.** One team's [list of early mistakes](https://medium.com/playxgames/5-biggest-mistakes-we-made-creating-our-first-few-hyper-casual-mobile-games-5c7da8e2a987) includes expecting their first games to succeed.
- **Copying too closely.** Never take another game's art, name or levels.
- **Children and pressure.** Children may well play. Follow age rules, avoid tricks that push them to spend or keep playing, and check the law on adverts and data.

## Art, sound and technical needs

- **Art:** flat shapes and bright colours are enough. Make dangers stand out.
- **Sound:** tap, success, fail and new best. The game must still work muted.
- **Technical:** make it for an upright phone screen, keep the download small and test on an older phone.

## The smallest version worth making

One screen, one action, one way to lose, a score, a saved best and one-tap restart. Flappy Bird was [made in two to three days](https://en.wikipedia.org/wiki/Flappy_Bird), so keep yours small too.

## Mixes well with

Endless runner, Arcade score-chaser, Physics puzzle, Merge game, Idle / clicker

## Copy and paste this

> Help me make a hyper-casual game for [phone/browser]. Suggest three ideas that each use one touch action, in a sentence each. I will pick one. Build it with plain shapes, instant response, a score, a saved best and one-tap restart. No adverts, shop or accounts yet. Tell me how to test it on a friend.

## Sources

- [Wikipedia: hypercasual game](https://en.wikipedia.org/wiki/Hypercasual_game)
- [Unity: designing hyper-casual games](https://unity.com/resources/how-to-make-hyper-casual-games-part-1-designing)
- [Game Developer: the Chain Cube story](https://gamedeveloper.com/business/developing-a-hyper-casual-project-that-got-turned-down-by-a-publisher-because-of-the-metrics)
- [One team's early mistakes](https://medium.com/playxgames/5-biggest-mistakes-we-made-creating-our-first-few-hyper-casual-mobile-games-5c7da8e2a987)
- [Wikipedia: Flappy Bird](https://en.wikipedia.org/wiki/Flappy_Bird)
