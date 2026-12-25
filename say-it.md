# Say it in your own words

For small problems and single features. If they want the whole game to be better, use [make-it-better.md](make-it-better.md).

Find the line closest to what you mean. The middle column is the proper name. The last column is what to tell the AI.

## Moving and jumping

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "My jump feels floaty" | Fall gravity | Make the character fall faster than they rise. |
| "I pressed jump at the edge and fell" | Coyote time | Let me still jump for about 0.1 seconds after leaving a ledge. |
| "I pressed jump just before landing and nothing happened" | Jump buffering | Remember a jump pressed up to 0.1 seconds before landing, and do it on landing. |
| "I want small hops and big jumps" | Variable jump height | Cut the jump short when I let go of the button. |
| "I bang my head on corners" | Corner correction | Nudge the character round a corner they only just clip. |
| "Moving feels stiff" | Acceleration and deceleration | Speed up and slow down over a moment instead of instantly. |
| "It feels like walking on ice" | Friction | Make the character stop faster when I let go. |
| "I slide off moving platforms" | Platform velocity | Carry the character along with the platform. |
| "I get stuck on tiny bumps" | Step offset | Step over small ledges automatically. |
| "I fall through the floor when it lags" | Tunnelling, continuous collision | Check the whole path moved, not only the end point. |
| "It runs faster on a better device" | Fixed timestep | Run the game rules at a steady rate, separate from the frame rate. |
| "I want a quick burst of movement" | Dash | Add a short dash with a cooldown. |
| "I want to swing on a rope" | Pendulum physics, grappling hook | Keep my speed when I grab and let go of the rope. |

## Fighting

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "Hits feel weak" | Hitstop, hit flash, knockback, screen shake | On a hit, freeze for a split second, flash the enemy, push them back and shake the screen slightly. |
| "Attacks hit when they clearly missed" | Hitboxes and hurtboxes | Show me the hit areas, then match them to what I can see. Make the player's slightly smaller than they look. |
| "I couldn't see that attack coming" | Telegraph | Give every enemy attack a clear warning before it lands. |
| "My button presses get ignored" | Input buffering | Remember a button pressed near the end of an attack and use it next. |
| "I'm stuck watching the attack finish" | Animation cancelling | Let a dodge interrupt the end of an attack. |
| "I want to roll through attacks" | Invincibility frames (i-frames) | Make me unhittable for part of the dodge. |
| "I want a perfectly timed block" | Parry | Reward a block made just before the hit. |
| "Enemies all attack at once" | Attack tokens | Only let one or two enemies attack at the same time. |
| "I can hit an enemy forever" | Hitstun decay, combo scaling | Make each extra hit in a combo weaker and shorter. |
| "Aiming at enemies is fiddly" | Lock-on, soft targeting | Turn attacks slightly towards the nearest enemy I'm facing. |
| "Enemies take forever to kill" | Time to kill (TTK) | Choose how many seconds each enemy should last, then work out its health. |
| "Big enemies should not flinch" | Poise, super armour | Only stagger them after enough damage. |

## Shooting

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "The gun feels weak" | Recoil, muzzle flash, layered sound | Add kick, a flash, a deeper sound and marks where bullets land. |
| "I can't tell if I hit them" | Hit marker | Show a small mark and play a sound when I hit. |
| "Aiming with my thumb is hard" | Aim assist | Slow the aim slightly when it passes over an enemy. |
| "Bullets should drop over distance" | Projectile | Use real moving bullets with gravity. |
| "Bullets should hit instantly" | Hitscan | Check a straight line the moment I fire. |
| "I don't know who shot me" | Damage direction indicator | Show which direction the damage came from. |
| "There are too many bullets and it lags" | Object pooling | Reuse bullets instead of creating new ones. |

## Enemies

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "Enemies just run at me" | State machine, enemy roles | Give enemies clear steps: notice, approach, warn, attack, recover. Add different kinds. |
| "Enemies stand inside each other" | Separation | Make enemies keep some space between them. |
| "Enemies get stuck on walls" | Pathfinding, navigation mesh | Make enemies find a route around obstacles. |
| "Enemies always know where I am" | Perception | Make them see, hear, and remember where they last saw me. |
| "I want smarter enemies" | Behaviour tree, utility AI | Let enemies choose between several actions based on the situation. |
| "I want hundreds of enemies" | Flow field, spatial grid | Share one route map between all enemies instead of working out each path. |
| "I want birds or fish moving as a group" | Flocking (boids) | Make them stay close, avoid bumping and face the same way. |
| "The game should build up and calm down" | AI director, pacing | Send fewer enemies after a hard fight, then build up again. |

## Camera

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "The camera is jerky" | Smooth follow, interpolation | Make the camera catch up smoothly. |
| "I can't see what's ahead" | Look-ahead | Shift the camera towards where I'm going. |
| "The camera moves with every tiny step" | Dead zone | Let me move a little before the camera follows. |
| "The camera goes through walls" | Spring arm | Pull the camera in when something is behind it. |
| "The camera makes me feel sick" | Motion comfort options | Add settings to turn off shake and bobbing and to widen the view. |
| "Going fast doesn't feel fast" | Field of view kick, speed lines | Widen the view slightly as I speed up. |

## How it looks

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "I can't see my character" | Contrast, readability | Make the background duller and darker than the character. Check it in black and white. |
| "The colours clash" | Colour palette, 60-30-10 | Pick one small set of colours: 60% main, 30% second, 10% bright for important things. |
| "It looks flat" | Depth, layers, lighting | Add light, shadows and separate near, middle and far layers. |
| "The background should move slower" | Parallax | Scroll far layers slower than near ones. |
| "Things look like they're floating" | Contact shadow | Put a soft shadow under everything that stands on the ground. |
| "Everything looks like plastic" | Materials, roughness (PBR) | Give wood, metal and cloth different shine and texture. |
| "I want it to look like a cartoon" | Cel shading, outlines | Use flat bands of light and dark outlines. |
| "I want it to look like an old game" | Pixel art, palette limits, CRT effect | Use one pixel size everywhere, few colours and no blurring. |
| "My pixel art looks blurry" | Nearest-neighbour filtering, integer scaling | Turn off smoothing and only scale by whole numbers. |
| "The art doesn't match" | Style guide | Write down the size, outline, colours and light direction, and check every piece against it. |
| "I want lights to glow" | Bloom | Add a soft glow to bright things, but keep it subtle. |
| "I want light beams through trees" | Volumetric light, god rays | Show beams where light passes through dust or mist. |
| "Far away should look hazy" | Fog, atmospheric perspective | Fade distant things towards the sky colour. |
| "The ground pattern repeats too obviously" | Anti-tiling | Mix and rotate the ground texture so repeats don't show. |

## Water, weather and nature

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "The sea is a flat blue sheet" | Gerstner waves | Shape the water into moving waves with sharper tops. |
| "Shallow water should be clear" | Depth-based water colour | Make shallow water clear and deep water darker. |
| "Waves need white tops" | Foam | Add foam on wave tops and along the shore. |
| "The boat should rock" | Buoyancy | Float the boat at several points so it tilts with the waves. |
| "I want wobbly light on the sea floor" | Caustics | Add moving light patterns under the water. |
| "The river should flow round rocks" | Flow map | Bend the direction of the flow around obstacles. |
| "I want a proper storm" | Weather system | Change sky, wind, rain, wet surfaces, thunder and sound together. |
| "Trees and grass are frozen" | Wind animation | Sway plants gently, all from the same wind. |
| "I want footprints in the snow" | Surface deformation, decals | Leave marks that fade after a while. |
| "I want day and night" | Day-night cycle | Move the sun and change light, sky and sound over time. |

## Characters and animation

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "My character looks different in every frame" | Consistency, skeletal animation or 3D-to-sprite | Stop generating each frame separately. Use one drawing or model and animate that. |
| "The feet slide when they walk" | Foot sliding, root motion | Match the walking speed to the animation. |
| "The movement snaps between actions" | Blending | Fade smoothly from one animation to the next. |
| "It looks robotic" | Easing, anticipation, follow-through | Wind up before a move, and overshoot a little after it. |
| "I want it bouncy and cartoony" | Squash and stretch | Stretch on the way up and squash on landing. |
| "Hair and capes don't move" | Secondary motion | Make loose parts lag behind and settle. |
| "Feet float on slopes" | Inverse kinematics (IK) | Bend the legs so both feet touch the ground. |
| "They should fall over properly" | Ragdoll | Let physics take over the body when they're knocked out. |
| "I want to change clothes and weapons" | Layers, attachment points | Split the character into gear slots that share the same animation. |
| "They need to look alive standing still" | Idle animation | Add breathing, blinking and small movements. |

## Effects and breaking things

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "I want sparks, smoke or magic" | Particle system | Create lots of small pieces that move, fade and disappear. |
| "Swords need a trail" | Trail, ribbon | Draw a fading streak behind the blade. |
| "Effects cover up the fight" | Visual priority | Keep my effects fainter and enemy attacks bright and clear. |
| "I want things to shatter" | Fracture | Break the object into pieces cut beforehand. |
| "I want to dig or blow holes in the ground" | Voxels, destructible terrain | Store the ground as small blocks that can be removed. |
| "I want an explosion that feels big" | Shockwave, blast force | Add a flash, ring, debris, a deep sound and a push outwards. |
| "Show how much damage I did" | Damage numbers | Pop up the number, bigger for critical hits. |
| "I want someone to vanish in a cool way" | Dissolve effect | Burn the character away with a glowing edge. |

## Sound

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "The sounds are thin" | Layered sound | Build each big sound from several: a swing, a hit, a low boom and a fading tail. |
| "The same sound gets annoying" | Sound variation | Use several versions and change the pitch slightly each time. |
| "Music should change in a fight" | Adaptive music | Fade extra music layers in and out with the action. |
| "I can't hear people talking" | Ducking | Lower the music when someone speaks. |
| "I want to hear where things are" | Spatial audio | Make sounds come from their place in the world. |
| "Footsteps should match the floor" | Surface sounds | Play different steps for grass, metal and water. |
| "There's no sound in the web version" | Autoplay blocking | Start the audio after the player's first tap or key press. |

## Levels and worlds

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "Players get lost" | Landmarks, leading lines | Add one big thing to aim for and use light to show the way. |
| "The level is boring" | Pacing | Alternate hard parts, quiet parts and surprises. |
| "I want random levels" | Procedural generation | Build levels from rules, using a seed so they can be repeated. |
| "Random levels are sometimes impossible" | Reachability check | Check every level can be finished before showing it. |
| "Drawing every tile takes ages" | Auto-tiling | Choose the correct edges and corners automatically. |
| "I want a huge world without loading" | World streaming, chunks | Load only the area around the player. |
| "The world feels empty" | Set dressing, ambient life | Add small details, animals, people and movement. |
| "Things shake when I travel far from the start" | Floating origin | Keep the player near the centre and move the world instead. |

## Menus and learning to play

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "New players don't know what to do" | Onboarding | Teach one thing at a time, by doing it, in the first minute. |
| "The screen is too busy" | HUD, progressive disclosure | Hide anything I don't need right now. |
| "Menus feel cheap" | Easing, button states | Animate menus quickly and make buttons react to touch. |
| "Buttons are hard to press on a phone" | Touch targets, safe area | Make buttons bigger, spread out, and away from the screen edges. |
| "It should work with a controller" | Input mapping | Let every action work with touch, keyboard and controller. |
| "Text is hard to read" | Contrast, text scaling | Use bigger, clearer text and add a text size setting. |

## Rewards and keeping people playing

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "There's no reason to keep playing" | Core loop, progression | Give a clear cycle: do something, get a reward, become stronger, try something harder. |
| "It gets too easy" | Difficulty curve | Add new kinds of challenge, not only bigger numbers. |
| "It suddenly gets too hard" | Difficulty spike | Find where players fail most and smooth that part out. |
| "Players have too much money" | Sinks and faucets | List where money comes from and goes, then add worthwhile things to spend it on. |
| "Everyone picks the same thing" | Dominant strategy | Make each choice best in a different situation. |
| "Rare items never drop for me" | Pity timer | Guarantee one after enough bad luck. |
| "Upgrades add up in strange ways" | Modifier order | Always apply flat bonuses first, then percentages, in one fixed order. |
| "I want 'just one more go'" | Short restarts, near goals | Restart in a second and show how close I was to the next reward. |

## Playing online

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "Moving feels delayed online" | Client-side prediction | Move me straight away, then correct it if the server disagrees. |
| "Other players jump about" | Interpolation | Show others slightly in the past so they move smoothly. |
| "I hit them but it didn't count" | Lag compensation | Check the hit against where they were on my screen. |
| "People are cheating" | Server authority | Let the server decide damage, money and items. Never trust the player's device. |
| "Fighting online feels unfair" | Rollback | Guess the other player's input and quietly correct it. |
| "It breaks with lots of players" | Interest management | Only send each player what is near them. |
| "Matches are one-sided" | Matchmaking rating | Match people by skill, and widen the search if they wait too long. |
| "Players copied items" | Duplication, transactions | Make every trade happen completely or not at all, on the server. |
| "People are being abusive" | Moderation tools | Add mute, block, report and a filter before opening chat. |

## Slow, broken or losing progress

| What you might say | What it's called | Tell the AI |
|---|---|---|
| "It's laggy" | Profiling | Ask whether it stutters or reacts late. Measure what is slow first, then fix the biggest cause. |
| "It stutters every few seconds" | Garbage collection, shader compiling | Stop creating things during play, and prepare effects while loading. |
| "Lots of trees make it slow" | Instancing, batching | Draw all copies of the same thing in one go. |
| "Big scenes are slow" | Culling, level of detail (LOD) | Don't draw what I can't see, and use simpler versions far away. |
| "It crashes after a few rounds" | Memory leak | Find what isn't being removed when a round ends. |
| "My phone gets hot" | Thermal limits, frame cap | Add a battery-saving mode and cap the frame rate. |
| "The app is too big" | Compression, atlases | Compress art and sound, and show me what takes up the most space. |
| "An update broke my save" | Save versions, migration | Number every save and convert old ones when they load. |
| "I lost progress when it closed" | Autosave | Save at key moments and when the app goes into the background. |

## Problems with the AI itself

| What you might say | What to do | Tell the AI |
|---|---|---|
| "It fixes one thing and breaks another" | Smaller changes, tests | Change only this. List what else could be affected, then check those. |
| "It says it's done but it isn't" | Proof | Run it and show me the result. List what you did not test. |
| "It built something I didn't ask for" | Plan first | Show me a short plan and wait for my yes. |
| "It forgot what we decided" | Project notes | Read the notes file first, and update it when we finish. |
| "It keeps trying the same failed fix" | Find the cause | Stop guessing. Tell me three possible causes and test each one. |
| "The code is a mess" | Refactoring | Split the big files by job without changing how the game behaves. |
| "It looks like every other AI game" | Art direction | Go through [make-it-better.md](make-it-better.md) and tell me the three biggest problems. |

## How to find out why it's slow

"Slow" can mean the picture stutters, the game reacts late or the internet is delayed. Find out which first.

1. Show the **frame rate**, which is how many pictures appear each second. Most engines have a built-in counter. 60 is smooth, and under 30 looks jerky.
2. Play the worst moment, such as the biggest crowd, on the slowest device you care about.
3. Turn things off one at a time: enemies, effects, shadows, then sounds. When the number jumps up, you've found the cause.
4. Fix only that, then measure again.

For big crowds, the usual fixes are reusing enemies and bullets instead of making new ones, working out only what's near, and showing fewer effects and numbers.

## How big a job is "online"?

| What they want | Size |
|---|---|
| Share a score or a picture | Small to medium |
| Visit a friend's saved house or base, without them there | Medium |
| Take turns, like chess | Medium |
| Play live with a few friends | Large |
| Play live with strangers, with accounts, trading and chat | Very large |

Offer the smallest one that gives them what they want. "Visit your friend's house" often doesn't need both people online at once.
