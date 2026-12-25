# Medical sim

> **Also called:** medical simulator, medical game, doctor game, surgery simulator, hospital sim, operation game, surgery game, hospital management game
> **You might say:** "a game like Surgeon Simulator", "be a doctor and fix people up", "run my own hospital", "cut someone open and put them right before time runs out"
> **Games like this:** Trauma Center, Surgeon Simulator, Theme Hospital, Two Point Hospital, Project Hospital
> **Not quite this?** Doing any other job step by step: *Job simulator*. Running a business that isn't about patients: *Tycoon / business sim*. Teaching real staff real skills: *Training and serious games*. Helping the player's own health: *Health and therapy game*.

**In one sentence:** you treat patients, or run the place that treats them, by spotting what's wrong and doing the right thing in time.

**This page is about making games. It is not medical advice, and nothing in such a game should be relied on to treat anyone.**

**How hard for one person:** 2 out of 5 for a few simple operations or cases. A walking-about hospital you manage is 4. Online play pushes either one up.

## What the player keeps doing

A patient arrives → look for clues → decide what's wrong → treat it → see the result → get paid or scored → face a harder or busier case.

The pull is **"I worked it out, and I saved them."**

## What it needs

**Must have**
- Patients with a clear problem and clear signs
- A few tools or choices, each with an obvious use
- Feedback that shows if the patient is getting better or worse
- A fair time limit or a calm mode
- A result at the end of each case, with the reason

**Add later**
- More illnesses and tools
- Staff, rooms and money
- A story with returning characters

**Skip at first**
- Realistic anatomy in 3D
- Hundreds of real illnesses
- A full hospital and hands-on surgery in the same game

## Pick your kind

| Kind | What you do | Effort |
|---|---|---|
| Case solving | Ask, test and name the illness | Smallest |
| Hands-on operation | Use tools with the mouse or a finger | Medium |
| Hospital manager | Build rooms, hire staff and keep queues moving | Large |

**From a real game:** the people behind Theme Hospital visited real hospitals for research. One of them, Mark Webley, later said [the team voted against strict realism](https://gamesradar.com/the-making-of-theme-hospital-the-legendary-sim-that-paved-the-way-for-two-point-hospital) because illness is grim. They invented silly diseases instead, such as bloaty head.

## Starting numbers

These are estimates to test.

| Thing | Start with |
|---|---|
| Illnesses | 3 |
| Tools | 4 |
| One case | 1 to 3 minutes |
| Patients waiting at once | 1, then 2 or 3 |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more illnesses" | Each needs its own signs, treatment and a way to tell it apart | Medium |
| "I want it realistic" | Lots of research, and it can quickly get confusing or upsetting | Large |
| "I want wobbly silly hands" | Physics controls that are funny, but need much testing | Medium |
| "I want to build my hospital" | Placing rooms, people finding their way round, and money | Large |
| "I want animals instead" | A vet version is mostly new art and cases | Medium |
| "I want to play with friends" | Sharing one patient means keeping everyone's screen matched | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Do tools do what the player meant?** Fix aiming and grabbing, unless clumsiness is the joke.
2. **Can they see how the patient is?** Use faces, a heart line and clear sounds.
3. **Do they know why they failed?** Show the missed clue or wrong step.
4. **Do cases feel different?** Add a twist, not just a shorter timer.
5. **Is there a dull routine?** Let staff or buttons handle repeated chores.
6. **Is there a reason to care?** Give patients names, a line or two and a thank-you.

## What usually goes wrong

- **Realism crowds out fun.** Project Hospital's lead programmer said [play should come first](https://gamedeveloper.com/design/making-i-project-hospital-i-a-realistic-approach-to-medical-simulation), and that detailed vital signs were left out so people without medical knowledge could play.
- **Starting over feels like a chore.** A Game Informer review of Two Point Hospital [found rebuilding each new hospital repetitive](https://www.gameinformer.com/review/two-point-hospital/a-bittersweet-pill).
- **Confusing screens.** The Project Hospital programmer named the menus and panels as one of the two biggest challenges.
- **Upsetting content.** Blood, death and sick children can hurt. Warn players, offer a gentle option and check age ratings.
- **Children playing doctor.** Keep it kind, avoid copying dangerous acts, and never ask for anyone's real health details.

## Art, sound and technical needs

- **Art:** clear tools and a patient whose state can be read at a glance. Cartoon art softens gore.
- **Sound:** a heartbeat, tool noises, a warning tone and a cheerful success sound.
- **Technical:** keep illnesses, signs and treatments in separate data files (plain lists the game reads), so new cases need no new code.

## The smallest version worth making

One examination screen, three made-up illnesses, four tools, ten patients, a score and a short note explaining each mistake.

## Mixes well with

Tycoon / business sim, Visual novel, Time management, Educational game

## Copy and paste this

> Help me make a small medical game for [phone/computer/browser] where I [solve cases/do operations/run a hospital]. Use made-up illnesses, three of them, with four tools and simple cartoon art. Explain every mistake. Keep illnesses in data files. This is entertainment, not medical advice, so put that on the title screen. Give me a plan first.

## Sources

- [Making Project Hospital, Game Developer](https://gamedeveloper.com/design/making-i-project-hospital-i-a-realistic-approach-to-medical-simulation)
- [The making of Theme Hospital, GamesRadar](https://gamesradar.com/the-making-of-theme-hospital-the-legendary-sim-that-paved-the-way-for-two-point-hospital)
- [Trauma Center series, Wikipedia](https://en.wikipedia.org/wiki/Trauma_Center_(video_game_series))
- [Surgeon Simulator, Wikipedia](https://en.wikipedia.org/wiki/Surgeon_Simulator)
- [Medical Game, TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/Main/MedicalGame)
- [Two Point Hospital review, Game Informer](https://www.gameinformer.com/review/two-point-hospital/a-bittersweet-pill)
