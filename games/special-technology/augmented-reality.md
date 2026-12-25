# Augmented reality

> **Also called:** AR game, AR, mixed reality game, camera game, passthrough game (headsets that show the room through cameras)
> **You might say:** "a game like Pokémon GO with the camera on", "monsters that appear on my kitchen table", "point your phone and it comes to life", "the game is in my real room"
> **Games like this:** Pokémon GO, The Walking Dead: Our World, Angry Birds AR
> **Not quite this?** A headset world that replaces the real one: *Virtual reality*. Play driven by where you are on a map, camera or not: *Location-based game*. Photographing things inside a game: *Photography game*. A pet on a screen with no camera: *Virtual pet*.

**In one sentence:** the game adds things to a live view of the real world, through a phone camera or a headset.

**How hard for one person:** 3 out of 5 for one object game on a table. Ready-made AR tools find surfaces for you, but rooms and lighting vary a lot. Shared or outdoor play makes it 4.

## What the player keeps doing

Point at a space → place or find something → move around it or tap it → see it react → collect or win → finish and put the phone down.

The fun is **the game seeming to be in your own room.** If it works just as well without the camera, ask whether AR is needed.

## What it needs

**Must have**
- A phone or headset that supports AR, and a real one to test on
- Simple instructions for finding a floor or table
- A way to reset when things drift or vanish
- One action that uses the real space
- A clear explanation of why the camera is needed

**Add later**
- Play without AR, for unsupported phones or cramped places
- Two players sharing one scene

**Skip at first**
- Recognising faces or everyday objects
- City-wide maps
- Making players walk long distances

## Safety and camera privacy

- **Watch your surroundings.** Players looking at a screen can miss roads, stairs, people and pets. Remind them, and [don't make them walk backwards](https://developers.google.com/ar/design/user/safety-comfort) or make sudden big movements.
- **Ask for the camera only when needed**, and say why. Don't save or send pictures unless the player chooses to.
- **Other people.** Faces, homes and screens can appear on camera. Sharing a picture should be a clear, separate choice.
- **Children.** Get grown-up help, keep play indoors at first and check the current privacy rules where you publish.

## Ways to anchor things

"Anchor" means fix to a spot.

| Way | Good for | Harder part |
|---|---|---|
| On a floor or table | Board games, pets, towers | Dim or plain surfaces |
| On a printed picture | Cards, posters, books | The picture must stay in view |
| On a face | Masks and silly effects | Privacy and different faces |
| At a real place outside | Walking games | Safety, maps and accuracy |

**From a real game:** while The Walking Dead: Our World was being made, its lead designer, Sulka Haro, found that [half of players did not move at all in AR](https://gamedeveloper.com/design/-fundamentally-we-were-building-an-mmo-designing-i-the-walking-dead-i-ar-game), assuming they had to stand still. Show people what to do.

## Starting numbers

| Thing | Start with |
|---|---|
| One AR session | 2 to 3 minutes, the ideal [Niantic's boss gave](https://arinsider.co/2019/04/29/data-point-of-the-week-ars-3-minute-sweet-spot-in-pokemon-go/) for Pokémon GO's AR mode |
| Play area | A small table (our estimate) |
| Objects at once | 1 to 5 (our estimate) |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "Let my creature walk round the room" | Finding floors, walls and furniture | Large |
| "Friends should see the same thing" | Lining up two views, plus networking | Large |
| "It should stay there tomorrow" | Saving places in the real world, which can fail | Large |
| "Add photo mode" | A picture button and careful privacy choices | Small to medium |
| "Make it outdoors on a map" | It's also a *Location-based game* | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is it safe to play?** Remove anything that makes people rush or walk backwards.
2. **Does setup work?** Guide the player in plain words: more light, move slowly.
3. **Do things stay put?** Fix drifting, floating and wrong size.
4. **Do objects feel real?** Add shadows and sounds.
5. **Is AR doing something?** Make moving around or the table's shape matter.

## What usually goes wrong

- **Testing in one bright room.** Try dim light, plain tables and small spaces.
- **Tiring arms.** Don't make players hold the phone up for long.
- **Battery and heat.** Camera play is demanding. Let players turn AR off.
- **Unsupported phones.** Check the device and offer another mode.

## Art, sound and technical needs

- **Art:** small 3D models with simple shadows. They must read clearly against busy backgrounds.
- **Sound:** helps players find things off screen.
- **Technical:** use a game engine (a program for building games) with AR support. Check which phones it supports and the current store rules.

## The smallest version worth making

Find a table, place one creature, tap to feed or catch it, and a reset button.

## Mixes well with

Location-based game, Virtual pet, Creature collector, Board game, Physics puzzle

## Copy and paste this

> Help me make a simple AR game for [my phone]. Find a flat surface, place one object and let me tap it. Ask for the camera only when needed, save no pictures, add a safety reminder and a reset button. Plan first.

## Sources

- [Keeping AR users safe](https://developers.google.com/ar/design/user/safety-comfort)
- [Apple's AR design guidance](https://developer.apple.com/design/human-interface-guidelines/augmented-reality)
- [Designing The Walking Dead AR game](https://gamedeveloper.com/design/-fundamentally-we-were-building-an-mmo-designing-i-the-walking-dead-i-ar-game)
- [AR session length in Pokémon GO](https://arinsider.co/2019/04/29/data-point-of-the-week-ars-3-minute-sweet-spot-in-pokemon-go/)
