# Every part of a game

Each section says what to decide, what to ask for and what to avoid.

### The main idea

- **Decide the cycle the player repeats.** For example: explore, fight, collect, upgrade, explore somewhere harder. This is the **core loop**.
- **Write down three feelings** you want, such as "tense, clever, cosy". Drop features that don't help any of them.
- **Give real choices.** If one option is always best, it isn't a choice.
- **Avoid** planning everything at once. Make the smallest version that is fun.

### Controls

- List every action, then keep the most-used ones easiest to reach.
- Ask for **input mapping**, so touch, keyboard and controller all trigger the same actions.
- Let players change the buttons and sensitivity.
- **Avoid** more than about four on-screen buttons on a phone, plus movement.

### Camera

- Choose a view: side, top-down, tilted (isometric), first-person or behind the character.
- Ask for smooth following, look-ahead and a way to turn off shake.
- **Avoid** changing the view late. It affects the art, levels and controls.

### Combat

- Every attack has three stages: **wind-up**, **hit** and **recovery**. Changing their lengths changes the whole feel.
- Decide how long each enemy should survive, then work out its health (see [Starting numbers](#starting-numbers)).
- Ask for feedback you can see, hear and, on some devices, feel.
- **Avoid** making fights harder only by giving enemies more health.

### Enemies and bosses

- Give each enemy one job: rush, shoot, block, heal, surprise. Mix the jobs for variety.
- Bosses need a pattern to learn, two or three stages, and safe moments to attack.
- **Avoid** attacks from off-screen without a warning.

### Levels

- Build with plain blocks first (**greyboxing**) and play it before adding art.
- Teach a new idea safely, use it, twist it, then test it.
- Use light, colour and landmarks to show the way.
- **Avoid** dead ends with no reward, and long walks back.

### Progress and balance

- Give early rewards quickly, then slow down.
- Offer new options, not only bigger numbers.
- Ask the AI to **simulate hundreds of fights** with simple bots to find unfair ones. Then check with real people, because bots can't tell you what's fun.
- Keep all the numbers in one place (**data tables**) so they're easy to change.

### Money and items in the game

- Write two lists: where money comes from (**faucets**) and where it goes (**sinks**). Plan the spending first.
- Watch for loops that make endless money.
- For online games, every purchase and trade must be decided by the server.

### Story and dialogue

- Know what the player wants, what's in the way and why they should care.
- Keep text short, and let players skip and replay it.
- Store dialogue separately from the code so it's easy to edit and translate.
- Ask for **story flags**, which remember what the player has done.
- **Avoid** long text before the player can do anything.

### Making 2D art

- Write a one-page **style guide** first: character height, outline, colours, light direction and level of detail.
- **AI image tools redraw everything each time**, so a character changes between pictures. To keep them the same:
  - use one approved picture as the reference for everything;
  - animate one drawing with a skeleton instead of generating every frame; or
  - make one 3D model and turn it into 2D frames.
- Use **one size of pixel** in pixel art. Never mix sizes.
- Pack pictures into **atlases** (one big sheet) to save memory.

### Making 3D art

- Choose a look: realistic, cartoon, low-poly or blocky. Simple styles are much easier to keep consistent.
- Check each model for its number of triangles, a sensible texture size, and a skeleton if it moves.
- AI-made models are often messy, so expect clean-up. Moving parts, hands and thin objects need the closest look.
- **Avoid** mixing models from different packs without matching colours, lighting and detail.

### Animation

- The basics are idle, move, jump, attack, hurt and die. Get those right before adding more.
- **Frame-by-frame** has the most charm and the most work. **Skeletal** is less work and easy to reuse. **3D** reuses best of all.
- Tie sounds and hits to exact moments in the animation (**animation events**).

### Changing clothes and weapons

- List the gear slots early: hair, hat, top, bottom, gloves, boots, cape, weapon.
- Two ways to do it: draw gear **over** the body, or **swap** that part of the body.
- Decide what hides what. For example, a helmet hides hair, and a robe hides trousers.
- Test one item in **every** animation before making more.
- **Avoid** making outfits before the body shape and animations are final.

### Effects and lighting

- Give enemy danger its own colour and shape, and never use it for anything else.
- Light from one main direction, with softer light in the shadows.
- In 3D, start with one sun, soft fill light, fog and shadows. Add costly lighting only if there's room for it.
- **Avoid** strong glow, blur and shake all at once.

### Sound and music

- Every important action needs a sound. Add quiet background sound to each place.
- Give separate volume controls for music, effects and voices.
- Test with the phone speaker, headphones and no sound at all. The game must still make sense.
- **Avoid** music you don't have the right to use.

### Menus and screens

- Most games need: title, settings, pause, game over or results, and a way back from every screen.
- Show only what matters during play.
- Test on a small phone, a wide phone and a tablet, including the area around the camera hole.
- **Avoid** tiny text and important buttons at the very edge.

### Making it playable for more people

- Never use colour alone. Add shapes, icons or text.
- Add subtitles, text size, shake and flash settings, and hold-or-tap options.
- **Avoid rapid flashing.** It can cause seizures in some people.
- Keep text separate from code so the game can be translated.

### Saving

- Decide what to save and when. Save when the app goes into the background, especially on phones.
- Give each save a **version number** so updates can convert old saves.
- Write a new save fully before replacing the old one, and keep a backup.
- **Avoid** trusting a save stored on the player's device in a competitive or paid game.

### Playing online

- Decide this **at the start**. Adding it later often means rebuilding the game.
- Choose the type:

| Type | Good for | Cost and effort |
|---|---|---|
| Same device or same Wi-Fi | Party games | Low |
| Turn-based online | Board, card and word games | Low to medium |
| One player hosts | Small co-op games | Medium |
| Dedicated server | Competitive games, MMOs | High, with monthly bills |

- The server should decide anything that matters: damage, money, items, winning.
- Plan for lost connections, updates, bans, backups and abuse reports.
- Test with fake delay and lost data. Everything feels fine on your own Wi-Fi.
- **Avoid** needing lots of players at the same moment. Use bots or play that doesn't need people online together.

### Random worlds and levels

- Always use a **seed**, so the same level can be made again when you're fixing a bug.
- Mix hand-made pieces with random placement. It usually looks better than pure randomness.
- Check every level can be finished, and make another if not.

| You want | Ask for |
|---|---|
| Hills, islands, landscapes | Noise-based terrain |
| Caves | Cellular automata |
| Dungeon rooms and corridors | BSP or room-and-corridor generation |
| Pieces that always fit together | Wave function collapse |
| Trees and rocks spread naturally | Poisson disk sampling |
| Locked doors that always have a key | Lock-and-key graph |
| Fair random loot | Weighted loot table with a pity timer |

### Keeping it fast

- Measure on the **weakest device** you want to support.
- Common causes, in the order to check: too many separate things being drawn, large images, see-through effects stacked up, work repeated every frame, and new objects created during play.
- Set limits early: enemies on screen, effects, image sizes and total app size.
- **Avoid** guessing. Ask for a measurement before and after every fix.

### Phones, computers, consoles and browsers

- **Phones:** touch controls, short sessions, battery, heat, interruptions, many screen shapes, small downloads.
- **Computers:** keyboard, mouse and controller, many screen sizes, graphics settings, key changes.
- **Consoles:** you need approval and development tools from the maker, and must pass their checks.
- **Browsers:** small downloads, limited memory, sound only after a tap, and pausing when the tab is hidden.

### Testing

- Watch someone new play **without helping them**. Where they get stuck is what to fix.
- Ask what happened, not whether they liked it.
- Keep a bug list with the steps, what you expected and what happened.
- Ask the AI for automatic tests on the rules: damage, money, saving, level generation.
- After each change, check the things nearby still work.

### Making money

| Way | Suits | Watch out for |
|---|---|---|
| Pay once | Complete single-player games | You have to convince people before they try it |
| Free with adverts | Short casual games | Needs lots of players, and annoys people if overdone |
| Cosmetic items | Online games with visible characters | Needs regular new items |
| Expansions | Games people finished and loved | Don't sell what should have been in the game |
| Subscription or season pass | Games updated often | You must keep delivering |
| Donations or crowdfunding | Projects with fans already | You owe people what you promised |

- Avoid selling power in competitive games.
- Paid random rewards have special rules in some countries and stores. Check them, and show the odds.
- Be extra careful if children will play.

### Releasing it

- Check each store's current fees, test requirements, age ratings and privacy rules **early**. Some need a testing period with real people.
- You'll need an icon, screenshots, a short video, a description, a privacy policy if you collect data, and a support contact.
- Start showing the game before it's finished. A demo helps.
- Search for the name first, including trade marks.
- Keep a list of every font, sound, picture and code library with its licence. Some require credit, and some don't allow selling.
- Keep signing keys and passwords backed up and out of the project folder. Losing a signing key can stop you updating your game.

---

## Choosing your tools

Prices, licences and features change, so **the AI should check them before you commit**.

### Game engines

| Tool | Best for | Good to know |
|---|---|---|
| **Godot** | 2D games and small to medium 3D games | Free and open source. Works well with AI because its files are mostly text. |
| **Unity** | Phone games, 3D, wide support | Huge amount of help and assets. Check its current licence terms. |
| **Unreal Engine** | High-end realistic 3D | Powerful but heavy. Needs a strong computer. |
| **GameMaker** | 2D games | Friendly for beginners. |
| **Construct or GDevelop** | 2D games without much code | Built from events instead of code. GDevelop is open source. |
| **RPG Maker** | Classic top-down RPGs | Quick to start, harder to make look different. |
| **Ren'Py** | Visual novels | Free, simple and made for exactly this. |
| **Twine** | Text stories with choices | Free, and runs in a browser. |
| **Phaser** | 2D browser games | Free JavaScript library. |
| **Three.js or Babylon.js** | 3D in a browser | Three.js draws the graphics. Babylon.js includes more game features. |
| **Roblox Studio** | Games for Roblox players | Players and online play are built in, but you follow its rules. |
| **Python or JavaScript with a Discord library** | Chat-bot games | You also need a database and somewhere to run it. |

**Not sure?** Use Godot for most 2D games, Phaser for a quick browser game, and Ren'Py for a visual novel.

### Making things

| You need | Look at |
|---|---|
| 3D models and animation | Blender |
| Blocky or low-poly models | Blockbench |
| Pixel art | Pixelorama, LibreSprite, Aseprite (paid) |
| Drawing and painting | Krita |
| Surfaces and materials | Material Maker |
| 3D models from a picture | TRELLIS.2 |
| Particle effects | Effekseer, or the engine's own |
| Editing sound | Audacity |
| Quick retro sounds | jsfxr |
| Building levels | Tiled, LDtk |
| 3D physics | Jolt, Rapier, or the engine's own |
| Free art and sound | Kenney, OpenGameArt, Freesound (check each licence) |

### Always use version control

Ask the AI to set up **Git**. It keeps every old version, so you can go back when something breaks. Keep a second copy online.

---

## The order to build in

Don't move on until you can answer yes to the question.

| Step | What to do | Ready to move on? |
|---|---|---|
| **1. Idea** | One paragraph, the core loop, where it's played, what's **not** included | Can you explain it in two sentences? |
| **2. Toy** | Plain shapes, main action only | Is the main action fun with no art? |
| **3. One full round** | Start, play, win or lose, restart | Can someone play it through without help? |
| **4. One finished slice** | One level with real art, sound and menus | Does it look and feel like the real game? |
| **5. Size check** | See how long the slice took and multiply | Can you really finish this, or should it be smaller? |
| **6. The rest** | More levels, enemies, items and story | Is it all playable from start to end? |
| **7. Polish** | Fix, balance, speed up, make it easier to use | Do new players finish without getting stuck? |
| **8. Release** | Store page, final checks, launch, fixes | Have the final checks below been done? |

**Settle these at step 1 or 2, because they're painful to change later:** online or not, 2D or 3D, camera view, screen direction, character size, how gear works, and how saving works.

---

## Signs of a rushed game, and the fixes

| Sign | Fix |
|---|---|
| Plain boxes and balls as final art | Give everything a clear, recognisable outline |
| Harsh pure red, green and blue | Choose a small matching set of colours |
| Pure black shadows and empty backgrounds | Add coloured shadows, a sky and distance haze |
| Stiff movement at one speed | Add speeding up, slowing down and jump forgiveness |
| Camera glued to the player | Smooth it and look ahead |
| Damage with no reaction | Add a flash, a pause, a push and a sound |
| Silence, or the same beep every time | Add layered sounds with small changes |
| Enemies that only walk at you | Add warnings, different jobs and spacing |
| Hits that look like misses | Match the hit areas to the art |
| Objects that seem to float | Add shadows |
| Default grey buttons | Design buttons that suit the game and react when pressed |
| No title, pause or restart | Add all of them |
| A wall of instructions | Teach by playing |
| Character blends into the background | Lower the background's contrast |
| Nothing moves until you do | Add wind, breathing, dust and small life |
| Different art styles mixed together | Follow one style guide |
| Difficulty that's flat or suddenly impossible | Add new challenges in small steps |
| Effects that hide danger | Make enemy danger the clearest thing on screen |
| Random levels that can't be finished | Check each one before showing it |
| Slows down after a few minutes | Reuse objects and remove finished ones |
| Slow restart after losing | Restart in about a second |
| No goal | Add a win, a score, an unlock or a story reason |
| One giant code file | Split it by job |
| Numbers hidden all over the code | Put them in one settings file |
| Text cut off on some screens | Test small, wide and tall screens |
| Features that do nothing | Finish them or remove them |

---

## Starting numbers

These are places to begin, not rules. Change them by playing.

### Feel

| Thing | Start with |
|---|---|
| Coyote time (late jump) | 0.08 to 0.15 seconds |
| Jump buffer (early jump) | 0.1 to 0.15 seconds |
| Extra gravity when falling | 1.5 to 2.2 times normal |
| Freeze on a hit | 0.03 to 0.08 seconds, up to 0.12 for huge hits |
| Hit flash | 0.05 to 0.1 seconds |
| Enemy attack warning | 0.25 to 0.6 seconds, longer for big attacks |
| Parry window | 0.1 to 0.2 seconds |
| Menu animation | 0.15 to 0.3 seconds |
| Restart after losing | about 1 second |

### How long enemies should last

| Enemy | Time to beat |
|---|---|
| Small | 0.5 to 1.2 seconds |
| Normal | 2 to 4 seconds |
| Tough | 8 to 15 seconds |
| Boss in a fast game | 1 to 3 minutes |
| Group boss in an online RPG | 5 to 15 minutes |

### Simple sums the AI can use

- **Jump:** choose the height `H` and the time to reach the top `T`.
  - gravity = 2 × H ÷ T²
  - jump speed = 2 × H ÷ T
  - *Example: 3 metres in 0.4 seconds needs gravity 37.5 and jump speed 15.*
- **Enemy health** = player's damage per second × seconds it should last.
  - *Example: 50 damage per second × 3 seconds = 150 health.*
- **Time allowed per frame** = 1000 ÷ frames per second.
  - *Example: 60 frames per second leaves 16.7 milliseconds.*
- **Chance of at least one drop** = 1 − (1 − chance) ^ tries.
  - *Example: a 1% drop tried 100 times gives about 63%, not 100%. That's why pity timers help.*
- **Bonuses:** (base + flat bonuses) × (1 + added percentages) × multipliers.
  - *Example: (100 + 20) × (1 + 0.10 + 0.15) × 1.5 = 225.*

---

## Final checks

### Must be true before anyone else plays

- [ ] You can start, play, finish and restart without a crash.
- [ ] A new player understands the first minute without help.
- [ ] Controls work on every device you say it supports.
- [ ] Nothing can trap the player with no way out.
- [ ] Progress is saved, and still works after an update.
- [ ] It runs smoothly on the weakest device you support.
- [ ] You can see the player, enemies and danger clearly.
- [ ] You have the right to use every picture, sound, font and piece of code.

### Should be true

- [ ] Sound, music and vibration can be turned down or off.
- [ ] The game pauses when a call comes in or the app is hidden.
- [ ] Every button reacts, and every screen has a way back.
- [ ] No information depends only on colour or only on sound.
- [ ] Text fits on small and large screens.
- [ ] Shake and flashing can be reduced.
- [ ] There's a reason to play again.

### If it's online

- [ ] The server decides damage, money, items and results.
- [ ] It has been tested with delay and lost connections.
- [ ] Pressing a button twice quickly can't duplicate anything.
- [ ] Backups are made, and you have tried restoring one.
- [ ] Players can mute, block and report.
- [ ] You know what it costs each month if more people join.

### If you're selling it

- [ ] Store rules, age rating and privacy needs are checked.
- [ ] Buying, refunds and restoring purchases have been tested.
- [ ] Random paid rewards show their odds and follow local rules.
- [ ] Passwords and secret keys are not in the game or the public code.
