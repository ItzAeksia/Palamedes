# Rhythm game

> **Also called:** music game, rhythm action, beat game, note highway game, VSRG (vertical scrolling rhythm game, where notes fall down the screen)
> **You might say:** "a game like Guitar Hero", "tap to the beat", "notes come down and you hit them in time", "I want the game to move with my song"
> **Games like this:** Guitar Hero, osu!, Crypt of the NecroDancer
> **Not quite this?** Moving your whole body: *Dance game*. Composing your own tunes: *Music-making game*. Jumping levels set to music: *Precision platformer*. Exercise is the main aim: *Fitness game*.

**In one sentence:** you press, tap or move in time with music, and the game judges how close you were.

**How hard for one person:** 2 out of 5 for a few songs and tapping. Good timing on many devices pushes it to 3. Online duels or many song charts make it 3 or 4.

## What the player keeps doing

Pick a song → watch notes approach → hit them on the beat → build a streak → see the score → retry or try a harder version.

The fun is **feeling part of the music.**

## What it needs

**Must have**
- Music you have the right to use
- A chart for each song (the list of which note comes when)
- Timing taken from the audio's own clock
- Instant feedback, such as "Great", "Early" or "Late"
- A calibration screen (a setting that fixes delay between sound, screen and button)
- Retry and saved best scores

**Add later**
- Harder charts, held notes and more lanes
- A chart editor (a tool for placing notes)
- Practice with slower speed

**Skip at first**
- Famous songs
- Online play and leaderboards
- Charts made automatically from any song

## Getting the timing right

| Problem | What to do |
|---|---|
| "I hit it but it says miss" | Make the allowed window wider |
| Everything feels late | Calibrate sound and picture |
| Drifts during a long song | Keep following the audio clock, not screen frames |
| Too hard to read | Show notes earlier and space them well |

Wireless headphones can add delay, so test with them.

**From a real game:** Ryan Clark, maker of Crypt of the NecroDancer, first allowed about 20 percent leeway around each beat. He widened it and [found it felt best at 100 percent](https://gamedeveloper.com/audio/game-design-deep-dive-finding-the-beat-in-i-crypt-of-the-necrodancer-i-), saying that demanding accuracy was just frustrating.

## Starting numbers

These are estimates to test. Save strict timing for a harder mode.

| Thing | Start with |
|---|---|
| Lanes | 3 or 4 |
| "Great" window | Within 0.1 seconds either side |
| Note visible before the hit | 1.5 seconds |
| Songs | 3, each about 1.5 minutes |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want my favourite song" | Permission is usually needed. Use your own or properly licensed music | Ask first |
| "I want more songs" | Music, a chart and testing for each | Medium |
| "I want to add my own music" | Loading files is one job. Making a good chart from them is much harder | Medium to large |
| "I want harder levels" | New charts, not only faster notes | Medium |
| "I want to fight monsters too" | Actions tied to the beat, and two systems to balance | Large |
| "I want to battle friends" | Each device keeps its own music timing and they compare scores | Medium to large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do hits land when they sound right?** Fix delay and add calibration.
2. **Do notes follow the music?** Move them onto beats you can hear.
3. **Is each hit satisfying?** Add a flash, sound and clear judgement, with flashing that can be turned off.
4. **Can you read what's coming?** Calm the background and adjust note speed.
5. **Is there a fair climb?** Add an easy and a hard chart, plus practice.
6. **Is trying again instant?** One press to restart.

## What usually goes wrong

- **Lag throws timing off.** Some Rift of the NecroDancer players [reported having to keep adjusting it](https://steamcommunity.com/app/2073250/discussions/0/600769761663537716).
- **Calibration is fiddly.** One developer [made their calibration screen quick](https://ddrkirbyisq.medium.com/rhythm-quest-devlog-10-latency-calibration-fb6f1a56395c), and said audio delay is usually the biggest part.
- **Charts that ignore the song.** If notes don't match what you hear, it feels random.
- **Borrowed music.** Copying songs can get a game removed or cause legal trouble. Check the licence for every track, including for videos people make.
- **Flashing lights.** Avoid rapid flashes, give a warning and an off switch.

## Art, sound and technical needs

- **Art:** high contrast notes told apart by shape as well as colour.
- **Sound:** the game is the sound. Use clean tracks with a steady beat.
- **Technical:** read the time from the audio player, and keep charts in separate files. Test on real phones early.

## The smallest version worth making

One song you own, three lanes, tap notes, hit judgements, calibration and a score.

## Mixes well with

Dance game, 2D platformer, Action roguelite, Fitness game, Visual novel

## Copy and paste this

> Help me make a small rhythm game for [phone/computer/browser]. Three lanes, tap notes and one song I have the right to use. Time everything from the audio clock. Add a calibration screen, early and late feedback, a gentle timing window, and a switch to remove flashing. Give me an easy way to edit the chart, and tell me how to test the timing.

## Sources

- [Crypt of the NecroDancer's maker on finding the beat](https://gamedeveloper.com/audio/game-design-deep-dive-finding-the-beat-in-i-crypt-of-the-necrodancer-i-)
- [Rhythm Quest developer on calibration](https://ddrkirbyisq.medium.com/rhythm-quest-devlog-10-latency-calibration-fb6f1a56395c)
- [Players discuss timing in Rift of the NecroDancer](https://steamcommunity.com/app/2073250/discussions/0/600769761663537716)
- [Wikipedia: rhythm game](https://en.wikipedia.org/wiki/Rhythm_game)
