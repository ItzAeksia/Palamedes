# Combining and discovery game

> **Also called:** alchemy game, element combining game, crafting puzzle, mix-and-discover game, Little Alchemy-like, discovery game, god alchemy game
> **You might say:** "a game like Little Alchemy", "mix two things to make a new one", "start with fire and water and end up with everything", "drag one word onto another and see what you get"
> **Games like this:** Little Alchemy, Doodle God, Infinite Craft
> **Not quite this?** Joining two the same on a board that fills up: *Merge game*. Gathering materials to make tools and stay alive: *Survival crafting*. Fitting objects together to solve a story: *Point-and-click adventure*. Messing about with sand, fire and water that move: *Physics sandbox*.

**In one sentence:** you put two different things together to find out what they make, and fill up a collection.

**How hard for one person:** 2 out of 5 with a hand-written list. The code is small but the writing and pictures are not. Results made by a text-generating program are 3 or more, with running costs and checking.

## What the player keeps doing

Look at what you have → guess a pair → combine → see the result → try it with other things.

The fun is **guessing what might work and being surprised or proved right.** Unlike a merge game, the two things are usually different and nothing runs out of room.

## What it needs

**Must have**
- A few starting things, such as water, fire, earth and air
- A list of which pairs make what
- Easy dragging or tapping of two items
- A collection that is saved
- A clear message when nothing happens

**Add later**
- Hints and goals
- Search, sorting and groups
- Short descriptions or facts

**Skip at first**
- Hundreds of items
- Results invented while playing
- Online records
- Adverts and purchases

## Where do results come from?

| Kind | How it works | Harder part |
|---|---|---|
| Hand-written | You decide every pair | Writing lots of pairs that make sense |
| Made while playing | A text-generating program suggests new results, as Infinite Craft does | Cost, odd or rude results, needs the internet |

Start hand-written.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Starting items | 4 |
| Items to discover | 50 |
| First new find | The first or second try |
| Free hint after | About 2 minutes stuck |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want thousands of things" | A name, picture and sensible recipe for each | Large |
| "I want hints" | Pointing to a pair that works with what they already have | Small |
| "I want endless results" | A service that invents them, saving, filtering and ongoing bills | Large |
| "I want it to be about cooking" | Same rules, new list and art | Medium |
| "I want to share my finds" | A share picture is small. Shared records need a server | Small to large |
| "I want goals" | Target items or themed sets | Small to medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do results make sense?** After seeing the answer, people should think "of course".
2. **Are early guesses rewarded?** Add more pairs among the first items.
3. **Is there help when stuck?** Give gentle hints.
4. **Can I find things?** Add search, and hide items that have nothing left to make.
5. **Is a new find exciting?** Add a flourish, a sound and a counter.
6. **Is there a next aim?** Show categories with empty spaces.

## What usually goes wrong

- **Blind guessing.** [Common Sense Education](https://www.commonsense.org/education/reviews/little-alchemy-2) found Little Alchemy 2 can turn into trial and error.
- **Strange logic.** The same review says some combinations are hard to predict. Ask a friend to explain each recipe back to you.
- **Too many pictures.** Little Alchemy's developer, Jakub Koziol, said [his library of over 500 images had to scale well](https://web.dev/case-studies/little-alchemy). Start small and keep pictures light.
- **Unchecked results.** If a program invents results, filter them, let people report them and take extra care if children play. Never present invented results as facts.

**From a real game:** in Infinite Craft, [a new pair gets a result from a text-generating program, which is then saved](https://en.wikipedia.org/wiki/Infinite_Craft) so every player gets the same one. The first person to make something brand new sees it marked "First Discovery".

## Art, sound and technical needs

- **Art:** one simple matching icon for each item. Emoji can stand in while testing, though they look different on each device.
- **Sound:** a pick up, a fizzle for nothing and a chime for a new find.
- **Technical:** keep recipes in an editable list. Make "fire plus water" the same as "water plus fire". Write a check that every item can actually be reached.

## The smallest version worth making

Four starting items, forty discoveries, drag to combine, a saved collection and one hint button.

## Mixes well with

Cosy game, Educational game, Idle / clicker, Trivia and quiz, God game

## Copy and paste this

> Help me make a small combining game for [phone/computer/browser] about [theme]. Start with four items and about forty discoveries in a hand-written list I can edit. Check that every item can be reached. Add saving and one hint button. Don't use a live text-generating service. Give me a plan first.

## Sources

- [Infinite Craft, Wikipedia](https://en.wikipedia.org/wiki/Infinite_Craft)
- [Doodle God, Wikipedia](https://en.wikipedia.org/wiki/Doodle_God)
- [Little Alchemy case study, web.dev](https://web.dev/case-studies/little-alchemy)
- [Little Alchemy 2 review, Common Sense Education](https://www.commonsense.org/education/reviews/little-alchemy-2)
