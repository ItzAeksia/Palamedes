# On-rails shooter

> **Also called:** rail shooter, on rails, light gun game, light gun shooter, arcade gun game, shooting gallery game
> **You might say:** "a game like Time Crisis", "like The House of the Dead at the arcade", "the game moves by itself and I just shoot", "tap the baddies as they pop up"
> **Games like this:** Time Crisis, The House of the Dead, Star Fox 64, Panzer Dragoon
> **Not quite this?** You walk where you like: *First-person shooter*. A flat scrolling screen where you steer a ship: *Shoot 'em up*. You run and jump on foot from the side: *Run and gun*. The same ride, but taking pictures: *Photography game*.

**In one sentence:** the game carries you along a set path, like a theme park ride, while you aim and shoot.

**How hard for one person:** 2 out of 5 with flat pictures that pop up, 3 out of 5 for a few short 3D stages. You skip free movement, but every second of the ride has to be built by hand.

## What the player keeps doing

The view moves to a new spot → enemies appear → pick a target → shoot before it hits you → reload or take cover → move on → beat a boss → aim for a higher score.

The fun is **quick aim and deciding what to shoot first**.

## What it needs

**Must have**
- A camera that follows a planned path
- Aiming that lands exactly where the player points or taps
- Enemies that appear in a set order, with a warning before they hit
- A health or lives display and a score
- One stage with a boss

**Add later**
- A reload, cover or dodge button
- Forks in the path
- Things to shoot for bonuses, and people you must not hit
- Two players on one screen

**Skip at first**
- Free walking
- Many weapons
- Light gun hardware

## Aiming and timing

| Problem | What to ask for |
|---|---|
| I can't tell which enemy is about to hit me | A ring or colour that changes just before the attack |
| Shots miss when I was clearly on target | A slightly bigger area that counts as a hit |
| Enemies appear behind or off screen | Keep attackers in view, or point an arrow to them |
| The camera swings make me queasy | Slower turns, no sudden spins, and a switch to stop shaking |
| My thumb covers the target | Fire at a marker just above the finger |

**From a real game:** older Namco gun controllers relied on the flash of an old-style television. That trick does not work on HD screens, so for Time Crisis 4 the makers [built a new gun that reads points of light](https://www.gamedeveloper.com/pc/q-a-i-time-crisis-4-i-producer-on-the-return-of-the-gun-game). Plan for mouse or finger aiming.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Warning before an enemy hits | 1 to 2 seconds |
| Enemies on screen | 2 to 4 |
| Stage length | 3 to 5 minutes |
| Lives | 3 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want to walk around" | It stops being this type, and needs free movement and full levels | Large |
| "I want more levels" | A new path, scenery, enemy timing and boss each | Large |
| "I want to choose my route" | Forks double some of the building. Try one short fork | Medium |
| "I want it on a phone" | Tap to shoot works well. Watch for fingers hiding targets | Small to medium |
| "I want it in a headset" | A *Virtual reality* build, with extra care over comfort | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the shot go where they point?** Fix aim and delay.
2. **Is danger clear and fair?** Add warnings before every hit.
3. **Do targets react?** Add a flash, a stagger, a sound and a score popping up.
4. **Is the ride varied?** Mix quiet moments, crowds, chases and set pieces (big staged events).
5. **Is there a reason to replay?** Combos, hidden targets, forks and grades.
6. **Is it comfortable?** Smooth the camera and offer aim help.

## What usually goes wrong

- **Over too soon.** A path is used up quickly. Plan scores and forks that reward another go.
- **Memory is the only way.** A surprise hit that can only be avoided by knowing it is coming feels unfair.
- **Seen as shallow.** This type has [had that reputation](https://en.wikipedia.org/wiki/Rail_shooter), so give the player real choices.

## Art, sound and technical needs

- **Art:** you only need to build what the camera can see. Enemies need appear, attack, hit and fall poses.
- **Sound:** gunshots, reload, a warning sound and reactions.
- **Technical:** keep a timeline, a list saying what appears where and when.

## The smallest version worth making

One 90 second path, three enemy types, tap or click to shoot, three lives, one boss and a score.

## Mixes well with

Virtual reality, Boss rush, Arcade score-chaser, Spelling and typing, Survival horror

## Copy and paste this

> Help me make a small on-rails shooter for [computer/phone/browser]. Use plain shapes. The camera follows a set path and I shoot by clicking or tapping. Give every enemy a clear warning before it hits me. Put the order and timing of enemies in a list I can edit, and add a way to start testing from any point. Tell me how to test it.

## Sources

- [Wikipedia: rail shooter](https://en.wikipedia.org/wiki/Rail_shooter)
- [Wikipedia: light gun shooter](https://en.wikipedia.org/wiki/Light_gun_shooter)
- [Wikipedia: Time Crisis](https://en.wikipedia.org/wiki/Time_Crisis_(video_game))
- [Game Developer: Time Crisis 4 producer interview](https://www.gamedeveloper.com/pc/q-a-i-time-crisis-4-i-producer-on-the-return-of-the-gun-game)
