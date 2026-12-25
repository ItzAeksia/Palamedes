# Balancing

> **Use this when:** the game works but is too hard, too easy, unfair or grindy (slow and repetitive).
> **You might say:** "nobody can beat level 3", "it's too easy now", "one weapon beats everything", "it takes forever to buy anything"

**In one sentence:** decide what a normal player should manage, do the sums, change one thing, then watch people play.

## What the AI should do

1. **Agree the target in plain words**, such as "most new players beat the first boss within three tries". Ask who the game is for.
2. **Put the numbers in one file** so they're easy to change. See [starting numbers](../parts-of-a-game.md#starting-numbers) and [simple sums](../parts-of-a-game.md#simple-sums-the-ai-can-use).
3. **Do the sums** before playing.
4. **Measure real play:** time taken, deaths and where, money earned, what gets picked.
5. **Change one number**, say why, and keep the old value.
6. **Make the step big enough to feel.** Designer Sid Meier's advice is to [double it or halve it](https://www.gamedeveloper.com/game-platforms/analysis-sid-meier-s-key-design-lessons), then home in.
7. **Test again** against the target.

## Four sums

| Question | Sum |
|---|---|
| How many hits to beat it? | Health ÷ damage, rounded up |
| How long will it take? | Health ÷ damage done per second in real play |
| How many mistakes are allowed? | Player health ÷ enemy damage, rounded up, then take away 1 |
| How long to afford it? | Price ÷ money earned per minute |

## A worked example

**Target:** a new player beats the first boss, in a fight of about a minute.

- The sword does 10 damage, twice a second: 20 per second. Players aren't always swinging, so guess half: **10 per second**. Measure this later.
- Boss health: 10 × 60 = **600**, or 60 hits.
- The player has 100 health and the boss does 20. The fifth hit kills, so **4 mistakes** are allowed.
- The boss attacks every 3 seconds: 60 ÷ 3 = 20 attacks. The player must avoid 16 of them.

**Test:** new players get hit about 7 times. 7 × 20 = 140, so they die.

**Change:** halve the boss's damage, from 20 to 10. 7 × 10 = 70, leaving 30 health. A player now survives 9 hits and falls on the tenth. Test again. If it's now too easy, try 12 or 14.

**Money:** a shield costs 200 and players earn 8 a minute: 200 ÷ 8 = 25 minutes. To make it about 10 minutes, the price is 8 × 10 = **80**.

## Computer players

Your AI can write simple players, or bots, that play many rounds quickly. Try a careless one and a careful one. Use them to find choices that nearly always win, money that grows without limit and rounds that can't be finished.

Small runs mislead. As a rough guide, near a 50% win rate, 100 rounds can be out by 10 points and 1,000 rounds by about 3.

Bots can't say what's fun, confusing or unfair-feeling, and they don't learn as people do. A study of automatically balanced game levels concluded that [people still need to judge the result](https://arxiv.org/html/2407.11396v1).

## Watching real people

- Find people who haven't played. You're too practised to judge.
- Don't help or explain. Note where they stop, die or look lost.
- Ask "What happened there?", not "Was that too hard?"
- If everyone loses in one place, check they could see the danger before changing numbers.

**From a real game:** the makers of Slay the Spire [recorded players' choices](https://www.gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder), such as which cards they picked and which appeared in winning decks. A card rarely picked or nearly always winning got a closer look. They still read player feedback, because numbers don't show how things feel.

If your game sends play data anywhere, check privacy rules first, especially for children.

## Difficulty choices

- Offer them when your players differ a lot. Describe what changes, not how good the player is.
- Change a few clear things: damage taken, game speed, warning time, lives.
- Let people switch at any time.
- Celeste has an Assist Mode that lets players [adjust things such as game speed and invincibility](https://gameaccessibilityguidelines.com/celeste-assist-mode).
- Test every setting you offer.

## What usually goes wrong

- **Balancing for yourself.** It ends up too hard for new players.
- **Changing five numbers at once.** You can't tell what worked.
- **Only raising health.** Fights get longer, not better.
- **Weakening every favourite.** Try lifting the weak choices first.
- **Balancing too early.** New features will move the numbers again.

## Copy and paste this

> Help me balance my game. A normal player should be able to [target]. Put the numbers in one file, show me the sums for hits, time and cost in plain words, and tell me what to measure. Change one number at a time and keep the old value. If you use bots, say what they can't tell us.

## Sources

- [Sid Meier's key design lessons, Game Developer](https://www.gamedeveloper.com/game-platforms/analysis-sid-meier-s-key-design-lessons)
- [How Slay the Spire's devs use data, Game Developer](https://www.gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder)
- [It might be balanced, but is it actually good? research paper](https://arxiv.org/html/2407.11396v1)
- [Celeste assist mode, Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/celeste-assist-mode)
