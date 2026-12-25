# MOBA

> **Also called:** multiplayer online battle arena, ARTS, action real-time strategy, hero brawler, team brawler, lane pusher, DotA-like
> **You might say:** "a game like League of Legends", "five against five, each with one hero", "little soldiers march down paths and we smash the enemy's base"
> **Games like this:** League of Legends, Dota 2, Honor of Kings, Pokémon Unite
> **Not quite this?** Commanding a whole army and building: *Real-time strategy*. Team shooting, mostly through the character's eyes: *Hero shooter*. Defences that fight while you watch: *Tower defence*. One against one on a small stage: *Platform fighter*.

**In one sentence:** two teams each control heroes, grow stronger during the match, and push along paths to destroy the enemy's base.

**How hard for one person:** 5 out of 5. Online team play, many heroes and endless balancing normally need a team. A small offline version against computer players is about 4.

## What the player keeps doing

Pick a hero → defeat weak minions (computer soldiers that march forward) → earn levels and items → fight the other team → knock down towers → win or lose → play again.

The fun is **working as a team and outwitting real people**.

## What it needs

**Must have**
- Simple movement, a basic attack and 3 or 4 abilities
- One lane (a path between the two bases), minions, towers and a base
- Clear warnings before strong attacks
- Computer players to fill empty places
- Respawning (coming back after being knocked out)

**Add later**
- More heroes, items and a second or third lane
- A jungle (side area with monsters between lanes)
- Online matching, ranking and replays

**Skip at first**
- A large set of heroes
- Ranked play
- Selling skins (different looks for heroes)

## Start offline and small

Online adds a server (a computer that runs the match for everyone), accounts, matching and cheat protection. A new game also has a **crowd problem**: with few players, people wait, leave, and make the wait longer. Test one lane with one hero each against a computer first.

The studio behind Supervive, a related arena game, [closed it](https://www.pcgamer.com/games/moba/another-moba-gives-up-supervive-developed-by-former-riot-devs-is-closing-in-february-just-7-months-after-it-launched) after saying it could not hold enough players, although many had tried it.

**From a real game:** DotA began as a fan-made map for Warcraft III. A contributor [recalls](https://www.gamedeveloper.com/design/postmortem-i-defense-of-the-ancients-i-) that with little testing, one update gave a hero's healing 400 points a second instead of 4. Check every number before sharing.

## Starting numbers

These are estimates for a small version.

| Thing | Start with |
|---|---|
| Team size | 3 |
| Heroes | 4 |
| Lanes | 1 |
| Match length | 10 minutes |
| Time to respawn | 5 seconds early, longer later |
| Minion wave | Every 30 seconds |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "I want more heroes" | Art, abilities and balance against every other hero | Large each |
| "I want to play online with friends" | Servers, lobbies (waiting rooms) and dropped connections | Large |
| "I want items" | A shop is simple. Items that create real choices need balance | Medium |
| "I want chat" | Muting, blocking, reporting and someone to act on reports | Large |
| "I want computer teammates" | Basic ones are manageable. Good ones are hard | Medium to large |
| "I want shorter games" | Faster gold, weaker towers or a time limit | Small |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Does the hero respond instantly?** Fix delay and odd movement.
2. **Can you read a team fight?** Cut clutter and colour friend and enemy effects differently.
3. **Can you dodge?** Strong attacks need a warning and a way to respond.
4. **Can a losing team recover?** Reward defeating a leading player more.
5. **Do matches drag?** Make towers weaker as time passes.
6. **Do new players know what to do?** Add a short lesson and suggested items.

## What usually goes wrong

- **Too hard to join.** Many rules and impatient teammates drive beginners away. League of Legends' makers once called DotA [needlessly hard to get into](https://www.pcgamer.com/dota-is-needlessly-inaccessible-says-league-of-legends-developer-at-gdc).
- **No players.** Plan computer opponents and private games with friends.
- **Abuse and quitting.** Give quick ways to mute and report. If children may play, avoid open chat and check current child safety rules.
- **One hero wins.** Watch results and change numbers in small steps.

## Art, sound and technical needs

- **Art:** each hero needs an outline you can recognise at a glance.
- **Sound:** a distinct sound for each major ability and clear announcements.
- **Technical:** the server must decide hits and money. Keep hero numbers in data files (lists outside the code).

## The smallest version worth making

One lane, two heroes, minions, one tower each, two bases and a computer opponent, with matches under 10 minutes.

## Mixes well with

Tower defence, Hero shooter, Real-time strategy, Auto-battler, Hero collector

## Copy and paste this

> Help me make a tiny MOBA-style game for [phone/computer] with my own characters. No online play yet. Start with one lane, one hero with 3 abilities against one computer hero, minions, a tower and a base each. Use plain shapes. Keep numbers in data files, give me a plan first, and explain what online play would add later.

## Sources

- [Multiplayer online battle arena, Wikipedia](https://en.wikipedia.org/wiki/Multiplayer_online_battle_arena)
- [Defense of the Ancients postmortem, Game Developer](https://www.gamedeveloper.com/design/postmortem-i-defense-of-the-ancients-i-)
- [Why Supervive closed, PC Gamer](https://www.pcgamer.com/games/moba/another-moba-gives-up-supervive-developed-by-former-riot-devs-is-closing-in-february-just-7-months-after-it-launched)
- [League of Legends makers on why DotA was hard to enter, PC Gamer](https://pcgamer.com/dota-is-needlessly-inaccessible-says-league-of-legends-developer-at-gdc)
