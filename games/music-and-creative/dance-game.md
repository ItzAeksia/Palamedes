# Dance game

> **Also called:** dancing game, dance video game, dance mat game, dance pad game, motion dance game, dance-along game
> **You might say:** "a game like Just Dance", "copy the moves on the screen", "stepping on arrows in time with the song", "a game where my body is the controller and we dance"
> **Games like this:** Just Dance, Dance Dance Revolution, Dance Central
> **Not quite this?** Pressing buttons or tapping notes to music: *Rhythm game*. Exercise is the main aim: *Fitness game*. Making your own tunes: *Music-making game*. A board or group night of quick silly contests: *Party minigames*.

**In one sentence:** you move your feet or whole body in time with music, and the game scores how well you keep up.

**How hard for one person:** 3 out of 5 for arrows on a screen or a mat. 5 out of 5 if a camera or phone judges real moves. Online play adds more.

## What the player keeps doing

Pick a song and level → watch the next move coming → do it on the beat → see a rating → finish the song → try to beat it.

The fun is **feeling that you're dancing well**, even if you aren't a dancer.

## What it needs

**Must have**
- Music you're allowed to use
- A clear picture of each move, shown before it's due
- Timing that matches the sound on the player's device, with a setting to adjust it
- Easy routines that a non-dancer can finish
- Pause, and a warning to clear the floor

**Add later**
- More songs and levels
- Two or more dancers
- A slow practice mode

**Skip at first**
- Camera body tracking
- Player-made routines and online rankings

## Music needs permission

**You can't use other people's songs without permission.** Buying a song doesn't give you this. There are usually two sets of rights: one for the [recording and one for the song itself](https://gamedeveloper.com/audio/what-is-royalty-free-music-for-video-games-and-how-does-it-actually-work-). "Royalty-free" doesn't mean free of rules, so read the licence (the written permission). Safer starts are music you made, or a library whose licence covers games. Ask before copying someone's dance routine too, and check current rules.

## Choose how it reads the dancer

| Way | Harder part |
|---|---|
| Arrow keys or screen taps | It isn't really dancing, but it tests your timing |
| Dance mat | Players need to own one |
| Held phone or controller | It only knows what that hand does |
| Camera | Light, room size, privacy and different bodies |

In one Just Dance mode the controller [follows only the right hand](https://gamesbeat.com/just-dance-2026s-camera-controller-mode-is-keeping-players-honest/), so players can skip the footwork.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Song length | 60 to 90 seconds |
| Different moves in a routine | 4 to 6 |
| Warning before a move | 1 to 2 seconds |
| Levels | Easy and normal |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more songs" | Permission, a routine, timing and testing for each | Medium each |
| "I want to use my own music" | Finding the beat automatically and inventing moves to fit | Large |
| "I want it to watch me" | Camera tracking, privacy care and tests with many people | Large |
| "I want to dance with friends" | One screen is simpler. Online needs a server and timing fixes | Medium to large |
| "I want to sit down" | A separate seated routine | Medium |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is it in time?** Fix sound delay before anything else.
2. **Can you read the next move?** Use big shapes, one at a time.
3. **Is a good move counted?** Be forgiving, especially on easy.
4. **Do moves fit the music?** Big moves for big moments, repeats for choruses.
5. **Does it cheer you on?** Add ratings, lights and a strong ending pose.

## What usually goes wrong

- **Detection takes far longer than planned.** Harmonix, maker of Dance Central, [underestimated the tuning needed for each song](https://gamedeveloper.com/production/postmortem-harmonix-s-dance-central-2010-), which led to a three-week rush and worn-out testers.
- **Easy isn't easy.** Test with people who say they can't dance.
- **Dull routines.** One reviewer found some [easy and medium Just Dance routines too simple](https://gamingtrend.com/reviews/just-dance-2026-review-lost-groove/) at times.
- **Injury and accidents.** Dancing is exercise. This isn't medical advice: players should stop if it hurts, and ask a health professional if unsure. Children need space and a grown-up nearby.

**From a real game:** to build Dance Central's easy level, choreographers taught very simple moves to [staff who called themselves bad dancers](https://gamedeveloper.com/production/postmortem-harmonix-s-dance-central-2010-). What they learned there became four new easy songs.

## Art, sound and technical needs

- **Art:** a clear dancer or move icons. Say whether the player should mirror them.
- **Sound:** music with a steady beat, plus gentle count-in clicks.
- **Technical:** store each routine as a list of moves and times in a data file (a list you can edit). Test timing with wireless speakers, which can lag.

## The smallest version worth making

One short song you're allowed to use, one easy routine of four moves played with arrow keys or taps, ratings and a timing setting.

## Mixes well with

Rhythm game, Fitness game, Party minigames

## Copy and paste this

> Help me make a small dance game for [phone/computer/browser]. Start with taps, one easy routine and a plain dancer. Add a sound delay setting. Only use music I made or have a licence for. Give me a plan first.

## Sources

- [Postmortem of Dance Central, by its makers](https://gamedeveloper.com/production/postmortem-harmonix-s-dance-central-2010-)
- [Just Dance camera mode, GamesBeat](https://gamesbeat.com/just-dance-2026s-camera-controller-mode-is-keeping-players-honest/)
- [Just Dance 2026 review, GamingTrend](https://gamingtrend.com/reviews/just-dance-2026-review-lost-groove/)
- [What royalty-free music means, Game Developer](https://gamedeveloper.com/audio/what-is-royalty-free-music-for-video-games-and-how-does-it-actually-work-)
