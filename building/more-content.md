# From one good level to thirty

> **Use this when:** one part of the game works and they want lots more: levels, enemies, items, puzzles or quests.
> **You might say:** "I need more levels", "they all feel the same", "how do I make 50 items?", "it gets boring after a bit"

**In one sentence:** work out why the first one is good, list the pieces it's made from, then combine them in small, checked batches.

In this page, a **piece** means one level, puzzle, enemy, card, question or whatever the game needs more of.

## What the AI should do

1. **Check the first one is good.** Someone else should enjoy it without help. If not, fix it first. See [make it better](../make-it-better.md).
2. **Ask what made it good.** Get one sentence, such as "you have to choose between the coin and safety".
3. **List the building blocks.**
4. **Plan the order** in a table before making anything.
5. **Make three to five**, then play them in a row.
6. **Fix the method**, then make the next batch.
7. **Stop when new ones stop adding anything.** Ten good ones beat thirty copies.

## Building blocks

Ask: what can change that makes the player **think or act differently**? A new colour or a bigger number usually doesn't.

| Kind of game | Blocks to combine |
|---|---|
| Platformer | Gap, moving floor, spike, spring, enemy, timer |
| Enemies | How it moves, how it attacks, its weak spot, what sets it off |
| Items or cards | What it does, when it works, what it costs you |
| Story or quests | Who asks, what they want, what's in the way, what changes after |
| Quiz or word game | Subject, type of question, time allowed, what a wrong answer does |
| Racing or sport | Track shape, surface, weather, what the rival does |

Start with a few of each. To make something new, pair two that haven't met, or keep one and change a number a lot. A writer on [designing retro enemies](https://gamedeveloper.com/design/build-a-bad-guy-workshop-designing-enemies-for-retro-games) suggests mixing a few behaviours, and notes that the same enemy moving three times as fast would play very differently.

## A simple plan for difficulty and variety

For each new block, use four steps:

| Step | What happens |
|---|---|
| **Meet** | Try it somewhere safe |
| **Practise** | Use it with some risk |
| **Twist** | Use it in a way they didn't expect |
| **Show off** | Put it with earlier blocks |

**From a real game:** the director of Super Mario 3D Land, Hayashida, described a [four-step shape like this](https://www.nintendolife.com/news/2012/04/super_mario_3d_land_director_shares_level_design_inspirations) for its levels, similar to four-panel Japanese comics.

Then mix the pace. Follow a hard one with an easier one. Don't bring in two new blocks at once.

**A worked example.** The first level is good because waiting for the right moment feels tense.

| Level | Blocks | Step | Feel |
|---|---|---|---|
| 1 | Spike | Meet | Calm |
| 2 | Spike, gap | Practise | Busier |
| 3 | Moving spike | Twist | Tense |
| 4 | Spring over a moving spike | Show off | Exciting |
| 5 | Spring, coins | Meet | A rest |

For games without levels, the rows are the order players meet enemies, cards, customers or questions.

## Make them in batches

- **Keep the list in a plain file**, one row per piece, so the game reads from it. Ask your AI to set this up. Then changing a number doesn't mean rebuilding anything.
- **Sketch first.** A line of words or a quick drawing is cheap to throw away.
- **Art and sound last**, once the piece is fun.
- **Let the AI draft, then you choose.** Ask for ten ideas and keep the best three.

## Check each one

- Can it be finished? Play it, don't assume.
- What does the player do here that they didn't before?
- Could you describe it without saying its number?
- Is it unfair, or just hard? Watch a new person try.
- For items and enemies: is there one that everyone picks, or nobody does?

If two get the same answers, change one or cut it.

## What usually goes wrong

- **Lots of tiny differences.** Some call this the [10,000 bowls of oatmeal problem](https://ems.andrew.cmu.edu/2021s/60210a/bumble_b/02/13/bumble_b-reading02/index.html): each bowl is different, but nobody can tell.
- **Only turning up the numbers.** More health makes fights longer, not newer.
- **Making all thirty before testing any.** One mistake then needs fixing thirty times.
- **Random made with no rules.** A computer can shuffle blocks, but someone must check the results can be finished.
- **The best ideas come last.** Players who get bored early never see them.

## Copy and paste this

> My first [level/enemy/item] works, and I like it because [reason]. List the building blocks it's made from, suggest a few more, and make a table of the first ten showing what's new in each and where the easier ones are. Build three, tell me how to test them, and wait before making more.

## Sources

- [Super Mario 3D Land director on level design, Nintendo Life](https://www.nintendolife.com/news/2012/04/super_mario_3d_land_director_shares_level_design_inspirations)
- [Designing enemies for retro games, Game Developer](https://gamedeveloper.com/design/build-a-bad-guy-workshop-designing-enemies-for-retro-games)
- [Reading notes on procedural variety, Carnegie Mellon course site](https://ems.andrew.cmu.edu/2021s/60210a/bumble_b/02/13/bumble_b-reading02/index.html)
