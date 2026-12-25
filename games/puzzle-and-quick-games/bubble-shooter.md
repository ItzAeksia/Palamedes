# Bubble shooter

> **Also called:** bubble popper, bubble pop game, Puzzle Bobble style game, Bust-a-Move style game
> **You might say:** "a game like Puzzle Bobble", "fire balls up at the other balls and get three the same colour", "aim the bubble and bounce it off the wall", "pop them all before they reach the bottom"
> **Games like this:** Puzzle Bobble (also called Bust-a-Move), Snood, Bubble Witch Saga
> **Not quite this?** Swapping pieces already on a board: *Match-3 and tile matching*. A bat and a bouncing ball that smashes blocks: *Brick breaker*. Pieces that drop and must be fitted: *Falling blocks*. Moving a ship and shooting enemies: *Shoot 'em up*.

**In one sentence:** you aim and fire coloured bubbles up into a cluster, popping groups of the same colour before the cluster reaches you.

**How hard for one person:** 1 out of 5 for a basic one, which takes days. Many good levels, special bubbles and polish take it to 2.

## What the player keeps doing

See the next colour → aim → fire → stick → pop a group → watch loose bubbles fall → the ceiling creeps down → clear the board.

The fun is **the clever bank shot**, off a wall, that drops a whole bunch at once.

## What it needs

**Must have**
- Aiming and firing by mouse, finger or keys
- Bubbles that bounce off side walls and stick in a neat grid
- Three or more the same colour pop
- Anything left hanging from nothing falls
- A preview of the next bubble
- Winning, losing and instant restart

**Add later**
- A dotted aiming line
- Special bubbles, such as a bomb or an any-colour one
- Levels, stars and a level map

**Skip at first**
- Lives that take time to refill
- A shop
- Online battles

## Aiming and fairness

- Make the aiming line match where the shot really goes, bounces included.
- Only give colours that are still on the board. [Puzzle Bobble does this](https://en.wikipedia.org/wiki/Puzzle_Bobble).
- Choose the pressure: a timer, a limit on shots, or a ceiling that drops every few shots.

Rows are usually offset, like bricks, so each bubble touches up to six others. This is the part that needs careful testing.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Bubbles across | 8 to 11 |
| Colours at first | 3 or 4 |
| Starting rows | 5 |
| Ceiling drops | Every 6 to 8 shots |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want power-ups" | Special bubbles that change what the best shot is | Medium |
| "I want lots of levels" | A level editor for you, then hand testing | Large |
| "I want a longer aiming line" | A simple change that makes the game much easier | Small |
| "I want it endless" | New rows keep arriving and speed up slowly | Small |
| "I want to battle a friend" | Popped bubbles send rows across. Online is far harder than one screen | Medium to large |
| "I want to sell boosts" | Payments, store rules and fair levels without them. Check current rules | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the shot go where aimed?** Fix bubbles that stick in surprising places.
2. **Do pops feel great?** Pop in a quick ripple, with rising sounds and falling bubbles.
3. **Can colours be told apart?** Add a shape or symbol to each.
4. **Is it fair?** Check that levels can be won without rare luck.
5. **Does each level differ?** Change the shape and add one new twist.
6. **Is there a goal beyond clearing?** Free a character or earn stars.

## What usually goes wrong

- **Wrong snapping.** The bubble lands one space from where it seemed to hit.
- **Luck beats skill.** A Pocket Gamer review of Bubble Witch Saga 2 [complained that the bubbles given did not suit the level](https://www.pocketgamer.com/bubble-witch-saga-2/review/).
- **Pushy payments.** The same review found the random rewards and paid extras hard to stomach. Be careful, above all with children.
- **Gimmicks that only add bother.** One developer advises that [a special bubble should change the best move](https://dev.to/imagebear/building-popverse-what-i-learned-designing-a-bubble-shooter-with-500-levels-1i83), not just make it harder to do.

**From a real game:** Snood, a game in this style, was made by a geology professor, Dave Dobson. He told a student newspaper that [its popularity was a big surprise to him](https://guilfordian.com/archives/2001/03/30/snood-the-craze-is-spreading).

## Art, sound and technical needs

- **Art:** bright, glossy circles with symbols, a launcher and a plain background.
- **Sound:** fire, bounce, stick, pop and a big cascade.
- **Technical:** store the grid, then search outwards from the new bubble for matches, and from the ceiling for bubbles still attached.

## The smallest version worth making

One launcher, four colours, wall bounces, popping, falling, a ceiling that drops, five levels and restart.

## Mixes well with

Match-3 and tile matching, Brick breaker, Arcade score-chaser, Hyper-casual, Cosy game

## Copy and paste this

> Help me make a bubble shooter for [phone/computer/browser] with my own art and characters. Start with aiming, wall bounces, snapping into an offset grid, popping three or more and dropping loose bubbles. Only give colours still on the board and add symbols to each colour. Give me a plan first and show how you will test snapping.

## Sources

- [Puzzle Bobble, Wikipedia](https://en.wikipedia.org/wiki/Puzzle_Bobble)
- [Snood, Wikipedia](https://en.wikipedia.org/wiki/Snood_(video_game))
- [Guilfordian on Snood](https://guilfordian.com/archives/2001/03/30/snood-the-craze-is-spreading)
- [Bubble Witch Saga 2 review, Pocket Gamer](https://www.pocketgamer.com/bubble-witch-saga-2/review/)
- [A developer on designing a bubble shooter](https://dev.to/imagebear/building-popverse-what-i-learned-designing-a-bubble-shooter-with-500-levels-1i83)
