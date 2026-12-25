# Dictionary

Terms you may hear from an AI, explained simply. Problems and their fixes are in [say-it.md](say-it.md). Names for types of game are in [names.md](names.md).

## General

- **Alpha / beta:** early test versions. Alpha is rough. Beta is nearly finished.
- **Asset:** any picture, sound, model or other file used in the game.
- **Build:** a version of the game you can install and run.
- **Collision:** working out when things touch.
- **Data file:** a simple list the game reads, such as every item and its price. You can change it without touching the code.
- **Delta time:** the time since the last frame, used to keep speeds even.
- **Chunk:** a ready-made piece of a level or world, loaded or joined as needed.
- **Engine:** the software that runs the basics of your game.
- **Entity:** anything in the game world, such as a player, enemy or bullet.
- **Frame rate (FPS):** how many pictures are shown each second.
- **Game design document:** a written description of the game.
- **Mechanic:** a rule or action, such as jumping or trading.
- **MVP:** the smallest version worth playing.
- **Prototype:** a quick test to see if an idea is fun.
- **Scope:** how much there is to make.
- **Seed:** a number that makes the same random result happen again.
- **Vertical slice:** one small part finished to full quality.

## Code

- **API:** a way for two pieces of software to talk.
- **Client / server:** the player's device, and the computer that runs the shared game.
- **Component:** a reusable piece of behaviour added to an object.
- **Database:** where online games keep accounts and progress.
- **Debug:** find and fix a problem.
- **ECS (entity component system):** a way to organise code so thousands of things run quickly.
- **Event:** a message such as "enemy died" that other parts can react to.
- **Fixed timestep:** running the rules at a steady rate, whatever the frame rate.
- **Refactor:** tidy code without changing what it does.
- **State machine:** a list of modes, such as idle, chase and attack, with rules for switching between them.
- **Transaction:** a change that happens completely or not at all.

## 2D graphics

- **Atlas / sprite sheet:** many small pictures in one file.
- **Nine-slice:** a way to stretch a box without stretching its corners.
- **Pivot:** the point a picture turns around or stands on.
- **Sprite:** a 2D picture used in a game.
- **Tilemap:** a level made from a grid of small squares.
- **Z-order:** which picture is drawn in front.

## 3D graphics

- **Ambient occlusion:** soft darkening in corners and gaps.
- **Baked lighting:** light worked out in advance to save power.
- **Billboard:** a flat picture that always faces the camera.
- **Draw call:** one instruction to draw something. Fewer is faster.
- **Fresnel:** surfaces reflecting more at shallow angles, such as water in the distance.
- **Global illumination:** light bouncing between surfaces.
- **Impostor:** a flat picture that stands in for a far-away 3D object.
- **Mesh:** the shape of a 3D object, made of triangles.
- **Normal map:** a picture that makes a flat surface look bumpy.
- **Ray tracing:** following paths of light for realistic shadows and reflections. Costly.
- **Rigging:** adding a skeleton to a model.
- **Shader:** a small program that decides how something looks.
- **Subsurface scattering:** light glowing through skin, wax or leaves.
- **Texture:** a picture wrapped around a 3D object.
- **Tone mapping:** fitting very bright and dark light onto a normal screen.
- **UV map:** instructions for wrapping a flat picture around a model.
- **Voxel:** a 3D pixel, or small cube.

## Physics

- **Collider:** the simple invisible shape used to detect touching.
- **Impulse:** a sudden push.
- **Joint:** a connection between objects, such as a hinge.
- **Raycast:** checking what an invisible line hits.
- **Rigid body:** a solid object moved by physics.
- **Soft body:** a squashy object.
- **Verlet:** a simple way to simulate rope and cloth.

## Enemies and routes

- **A\* ("A star"):** a common way to find the shortest route.
- **Aggro / threat:** how an enemy chooses whom to attack.
- **Behaviour tree:** a set of choices an enemy works through.
- **Healer, tank, damage:** team jobs. One heals, one takes the hits and one attacks.
- **Cooldown:** the wait before something can be used again.
- **GOAP:** enemies that plan several steps to reach a goal.
- **NavMesh:** a map of where characters can walk.
- **NPC:** a character the player doesn't control.

## Design and balance

- **AFK:** away from keyboard, so not playing right now.
- **AoE:** an effect that hits an area.
- **Buff / debuff:** a temporary help or harm.
- **DPS:** damage per second.
- **DoT:** damage that ticks over time, such as poison.
- **Meta:** the strategies players think are best.
- **Nerf:** make something weaker.
- **Proc:** an effect that sometimes triggers, such as a chance to burn.
- **PvE / PvP:** players against the game, or against each other.
- **RNG:** randomness.

## Online

- **Authoritative server:** the server has the final say.
- **Instance:** a private copy of an area for one group.
- **Latency / ping:** the delay between you and the server.
- **Lockstep:** every player's device runs the same steps together.
- **Matchmaking:** choosing who plays whom.
- **Netcode:** all the code that handles online play.
- **Packet loss:** messages that never arrive.
- **Shard:** a separate copy of the whole world.
- **Tick rate:** how often the server updates.

## Going deeper

If you need advanced graphics, physics or animation, ask the AI:

> I want [the look or behaviour]. Give me a cheap version and an expensive version. Explain each in plain words, what device it needs and what could go wrong.
