# Idle / clicker

> **Also called:** idle game, clicker game, incremental game, idle clicker, tapper, tapping game, AFK game, "number go up" game
> **You might say:** "a game like Cookie Clicker", "you tap to get money and buy things that earn more", "it keeps earning while I'm away", "something I can leave running"
> **Games like this:** Cookie Clicker, AdVenture Capitalist, Clicker Heroes
> **Not quite this?** Dragging two things together to make a better one: *Merge game*. Running a business with real decisions about staff and layout: *Tycoon / business sim*. A little character that lives on your screen while you work: *Desktop companion*.

**In one sentence:** you earn something, spend it on things that earn it for you, and watch the numbers grow, even while you are doing something else.

**How hard for one person:** 1 out of 5. It's mostly buttons and numbers. The tricky part is the maths that keeps it interesting after the first hour. Cloud saves or leaderboards push it to 2 or 3.

## What the player keeps doing

Tap or wait → earn → buy something that earns faster → unlock something new → reset for a permanent bonus → go further than before.

The fun is **always being a little way from the next thing.**

## What it needs

**Must have**
- One main resource and a clear button to earn it
- Four or five things to buy that earn by themselves
- Upgrades that change the numbers in a noticeable way
- Saving, including what was earned while away
- Short number names, such as 1.2 million, so the screen stays readable

**Add later**
- Prestige (start again, keeping a permanent bonus)
- Achievements
- New mechanics that appear as you progress

**Skip at first**
- Adverts and purchases
- Online leaderboards
- Several kinds of currency

## How the numbers work

Each time you buy something, the next one costs more. Its earnings usually go up in equal steps, while its price multiplies. So buying gets slower, and the player looks for something new.

| Thing | Start with |
|---|---|
| Price rise for each one bought | Multiply by about 1.07 to 1.15 |
| Bonus at set amounts | Double earnings at 25 and 50 owned |
| First purchase | Within 10 seconds |
| Something new | Every few minutes early on |
| Time away that counts | At least 24 hours |

The 1.07 comes from [an example based on AdVenture Capitalist](https://gamedeveloper.com/design/the-math-of-idle-games-part-i). The rest are starting guesses.

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more things to buy" | A new line of data, a picture and a balance check | Small |
| "It should earn while I'm away" | Save the time on leaving, then work out earnings on return | Small |
| "I want rebirths" | Prestige. Decide what resets and what stays, and add a reason to repeat | Medium |
| "I want heroes and fighting" | An idle RPG, with enemies, gear and much more balancing | Large |
| "I want to make money from it" | Adverts or purchases, with store rules, privacy duties and care for children | Large |
| "I want to compare scores with friends" | Accounts, a server and checks against cheating | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does pressing feel good?** Add a bounce, a floating number and a soft sound.
2. **Is there a next goal in sight?** Show the next unlock and how close it is.
3. **Does progress stall?** Find where waits get long and add an upgrade or event there.
4. **Are there real choices?** Make two upgrades good in different ways.
5. **Does something new appear?** A new mechanic beats another bigger number.
6. **Is coming back nice?** Show a clear summary of what was earned.

## What usually goes wrong

- **The wall.** Waits become hours long with nothing to decide.
- **Demanding constant tapping.** It stops being idle, and hands get sore. Let players automate it.
- **Stale resets.** If a reset only means doing the same again faster, people leave.
- **Trusting the device clock.** Players can change it to cheat. Decide whether you care, and never let a clock change break the save.
- **Pressure to pay.** Don't slow the game on purpose to sell a fix. These games can be hard to put down, so take extra care if children may play, and check the current rules before adding money.

**From a real game:** Cookie Clicker's maker [wrote it in a single evening](https://en.wikipedia.org/wiki/Cookie_Clicker), and it found a large audience within hours. It grew from there, so start tiny.

## Art, sound and technical needs

- **Art:** one satisfying main object to press and a clear icon for each purchase.
- **Sound:** quiet and pleasant, because it repeats constantly. Include a mute button.
- **Technical:** keep prices in one data file. Very large numbers can outgrow normal number types, so ask about this early. Give saves a version number so updates don't wipe progress.

## The smallest version worth making

One thing to tap, four buildings that earn, six upgrades, saving, offline earnings and one goal to reach in about half an hour.

## Mixes well with

Merge game, Tycoon / business sim, Hero collector, Desktop companion, Shop keeper

## Copy and paste this

> Help me make an idle clicker game for [phone/computer/browser]. Start with one button, four things that earn by themselves and six upgrades. Keep all prices and earnings in one data file. Save progress and add earnings for time away. Use plain shapes. Give me a table showing how long each purchase takes to afford, so we can spot boring gaps. No adverts or purchases.

## Sources

- [The maths of idle games, Game Developer](https://gamedeveloper.com/design/the-math-of-idle-games-part-i)
- [Incremental game, Wikipedia](https://en.wikipedia.org/wiki/Idle_game)
- [Cookie Clicker, Wikipedia](https://en.wikipedia.org/wiki/Cookie_Clicker)
