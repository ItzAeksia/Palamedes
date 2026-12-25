# Location-based game

> **Also called:** GPS game, geolocation game, geo game, real-world game, location-enabled game, urban game, street game, pervasive game
> **You might say:** "a game like Pokémon GO", "you have to actually walk there to get it", "a treasure hunt round our town", "the game knows where you are"
> **Games like this:** Pokémon GO, Ingress, Dragon Quest Walk
> **Not quite this?** Adding things to the camera view: *Augmented reality*. Mainly about exercise: *Fitness game*. A puzzle hunt in one room: *Escape room*. Solving a story's clues without going anywhere: *Detective / mystery*.

**In one sentence:** where you really are changes what happens, so you play by going to places.

**How hard for one person:** 4 out of 5 for a shared world, which needs maps, a server (a computer that keeps the game running) and fair-play checks. A treasure hunt with a few fixed spots, for friends, can be 2.

## What the player keeps doing

Check the map → pick a place → go there safely → do a short task → get a reward.

The fun is **having a reason to go somewhere.**

## What it needs

**Must have**
- Permission to use location, with a plain reason why
- A few places that are public, safe and reachable
- Room for error, because phone positions wander
- A warning never to play while driving
- A way to report or remove a bad place
- Saving

**Add later**
- A version of each task for people who can't get there
- Collections, teams or weekly events
- Places suggested by players, checked before they appear

**Skip at first**
- A worldwide map
- Trading between strangers
- Time-limited rushes

## Safety and privacy

- **Never while driving.** Don't reward speed. Pause play at driving speeds. An "I'm a passenger" button helps but can't prove it.
- **No trespassing or unsafe places.** Avoid private land, roads, water edges, cliffs, schools and places of mourning. Visit or check each spot.
- **Location is private data.** It can show where someone lives. Collect the least you can, say why, don't keep a travel history you don't need, and let players delete it. Check the current privacy law.
- **Children need extra care.** A grown-up should be involved. The UK regulator says location settings for children should [be off by default](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/10-geolocation/), unless there is a compelling reason. Check the rules where you publish.
- **Never show live positions to strangers.** Also avoid anything that lets someone work them out, such as a timed list of places visited.

## Where places come from

| Way | Good side | Harder part |
|---|---|---|
| You pick them by hand | Safe and checked | Only covers where you've been |
| Public map data | Covers wide areas | Gaps, mistakes and licence terms |
| Players suggest them | Grows with the game | Every one needs checking |

**From a real game:** DreamWorks Dragons Adventure built missions from real map and venue data. Pete Mauro, writing about making it, described a ferry listed as a venue, which sent a mission onto open water. They [turned the bug into a feature by adding boats](https://gamedeveloper.com/design/dragons-fly-over-china-vikings-land-in-rural-michigan-they-re-forging-new-mobile-location-based-games-territory).

## Starting numbers

Estimates to test outdoors.

| Thing | Start with |
|---|---|
| Distance that counts as "there" | 30 to 50 metres |
| Places in the first test | 5 to 10 |
| One task | Under 1 minute |
| Whole trip | 15 to 30 minutes |

## Things people will ask for

| They say | What it really means | Size |
|---|---|---|
| "Put monsters everywhere" | Placing things by map data and filtering unsafe spots | Large |
| "I want to see my friends" | Opt-in, friends only, easy to switch off. Never strangers | Medium to large |
| "It should work in the countryside" | Fewer public places, so another way to fill the map | Medium |
| "Stop people cheating" | Fake locations are hard to block completely | Large |

## If they say "make it better"

Check these in order, and offer the first one that's weak:

1. **Is every place safe and allowed?** Remove doubtful ones.
2. **Does it know you've arrived?** Widen the circle and add a "try again".
3. **Is there something nearby?** Test in a village as well as a town.
4. **Is the walk worth it?** Give each place its own surprise or piece of story.
5. **Can people who walk less play?** Add longer reach or another route.

## What usually goes wrong

- **Testing only at your desk.** Fake positions are handy, but walk it too.
- **Empty areas.** Town players get plenty and rural players get little.
- **Crowds at one spot.** Neighbours suffer. Be ready to move or remove it.
- **Sensitive places.** Some Pokémon GO spots drew players to [memorials that asked for removal](https://en.wikipedia.org/wiki/Location-based_video_game).

## Art, sound and technical needs

- **Art:** clear icons readable in sunlight.
- **Sound:** an arrival sound, so eyes can stay up.
- **Technical:** location, maps and a server for shared play. Map services have their own limits and [credit rules](https://www.openstreetmap.org/copyright).

## The smallest version worth making

Five hand-picked public places, one clue or task each, and a finish message. Play it with people you know.

## Mixes well with

Augmented reality, Creature collector, Fitness game, Detective / mystery, Trivia and quiz

## Copy and paste this

> Help me make a small location-based game for [phone]. Five places I choose, one task at each. Ask for location only while playing, keep no travel history, never show anyone's position, and warn against driving and private land. Let me fake my position for testing. Plan first.

## Sources

- [Location-based video games, Wikipedia](https://en.wikipedia.org/wiki/Location-based_video_game)
- [Developers on real-world map data](https://gamedeveloper.com/design/dragons-fly-over-china-vikings-land-in-rural-michigan-they-re-forging-new-mobile-location-based-games-territory)
- [UK children's code on location](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/10-geolocation/)
- [Pokémon GO driving warning](https://www.engadget.com/2016/08/08/pokemon-go-update-warns-against-driving)
- [OpenStreetMap copyright and licence](https://www.openstreetmap.org/copyright)
