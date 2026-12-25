# Artillery game

> **Also called:** artillery shooter, turn-based artillery, tank duel, tank game, Worms-like, angle and power game
> **You might say:** "a game like Worms", "little tanks on hills taking turns to fire", "you pick the angle and how hard to shoot", "lobbing bombs at your friend across the map"
> **Games like this:** Worms, Scorched Earth, Pocket Tanks, ShellShock Live
> **Not quite this?** Flinging things to knock down buildings, with no opponent firing back: *Physics puzzle*. A squad moving on a grid: *Turn-based tactics*. Driving a tank and firing at will: *Vehicle and mech combat*.

**In one sentence:** players take turns firing across the land, judging angle, strength and wind so the shot lands on the enemy.

**How hard for one person:** 2 out of 5 for two players on one device. Computer opponents and breakable ground push it to 3. Online play adds accounts, turn handling and cheating, so call it 4.

## What the player keeps doing

Look at the land and wind → choose a weapon → set angle and power → fire → watch where it lands → correct your aim next turn.

The fun is **nearly hitting, adjusting, then nailing it**, and laughing when it goes wrong.

## What it needs

**Must have**
- A shot that flies in a curve and behaves the same way every time
- Easy controls for angle and power, with the numbers shown
- Hills that block some shots
- Health, turns and a clear winner
- A computer opponent or a second player

**Add later**
- Ground that shells blow holes in
- Wind, falls and water
- Several weapons with different jobs
- Moving your tank or character a little each turn

**Skip at first**
- Online play
- Dozens of weapons
- A story campaign

## Make every shot readable

| Problem | What to ask for |
|---|---|
| I have no idea why I missed | Show the trail of the last shot |
| It takes too long to learn | A short dotted preview of the first part of the path |
| Waiting for the other player is dull | A turn timer and fast shell flight |
| The computer never misses | Make it aim badly at first, then improve a little each turn |
| One weapon always wins | Give strong weapons limited ammunition |

**From a real game:** Worms grew from an artillery game by Andy Davidson. He has said that letting the tanks move made it more interesting, and later swapping the tanks for little creatures felt like a [eureka moment](https://www.timeextension.com/features/the-making-of-worms-the-bedroom-coded-classic-that-spawned-a-million-selling-series).

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Players | 2 |
| Direct hits to win | 3 or 4 |
| Weapons | 3 |
| Turn timer | 30 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more weapons" | Each needs its own flight, blast, picture and balance | Small to medium each |
| "I want the ground to blow up" | The land must change shape, and tanks must fall properly | Medium |
| "I want to play against the computer" | Easy to aim perfectly, harder to miss in a believable way | Medium |
| "I want teams" | Turn order, choosing characters and knowing whose go it is | Medium |
| "I want to play with friends online" | A server, turns, leavers and cheat checks | Large |
| "I want a shop" | Money earned per round, prices and balance. Check the rules before using real money | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is aiming easy to control?** Allow tiny changes, and remember the last angle and power.
2. **Does a hit feel big?** Add a flash, a bang, flying dirt and a short camera shake with an off switch.
3. **Can players learn from misses?** Show the last trail and where it landed.
4. **Do turns move quickly?** Cut long waits and animations.
5. **Do the maps differ?** Vary hills, gaps, water and starting spots.
6. **Is it funny or tense enough?** Add reactions, silly weapons and close calls.

## What usually goes wrong

- **The first shot decides it.** If going first wins, limit the first turn or give the other side something back.
- **A solved shot.** Without wind or hills, players find one setting and repeat it.
- **Buried and stuck.** Deep holes can leave a player unable to shoot. Allow a small move or digging shot.
- **Numbers-only play.** Without a little preview or trail, beginners give up.

## Art, sound and technical needs

- **Art:** small characters, clear land and big explosions. The land should stand out from the sky.
- **Sound:** firing, flying, landing and reactions.
- **Technical:** keep flight maths in one place and use it for both the real shot and the preview. For breakable land, store the ground so holes can be cut from it. Online, send angle and power, and let one trusted computer work out the result.

## The smallest version worth making

One hilly map, two tanks, angle and power, one weapon, health and a winner. Pass the device between players.

## Mixes well with

Party minigames, Games played inside chat apps, Action roguelite, Physics puzzle

## Copy and paste this

> Help me make a turn-based artillery game for [computer/phone/browser]. Start with two plain tanks on fixed hills, taking turns on one device. I set angle and power, and the shell flies in a curve. Show the last shot's trail. Keep gravity, wind and weapon numbers where I can edit them. Don't add breakable ground until the basic duel is fun.

## Sources

- [Time Extension: the making of Worms](https://www.timeextension.com/features/the-making-of-worms-the-bedroom-coded-classic-that-spawned-a-million-selling-series)
- [Wikipedia: artillery game](https://en.wikipedia.org/wiki/Artillery_game)
- [Wikipedia: Scorched Earth](https://en.wikipedia.org/wiki/Scorched_Earth_(video_game))
