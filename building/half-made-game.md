# I've already got a half-made game

> **Use this when:** someone brings a game that exists but isn't finished.
> **You might say:** "I started this ages ago", "it sort of works, can you finish it?", "my friend made half of it", "I don't know what state it's in"

**In one sentence:** look first, save a copy, say honestly what's there, then agree the next step.

## What the AI should do

1. **Save a copy before changing anything.** Copy the whole project folder, put today's date in its name and keep it somewhere else. Check the copy is complete. If you can't do this yourself, walk them through it.
2. **Ask a few short questions:** What is the game meant to be? Who made it, and are they happy for you to change it? What do you like about it? When did it last work? What made you stop?
3. **Look through the files and any notes.** List what's there: screens, levels, art, sounds, saves, and which engine and version (the engine is the program the game is built in). Don't update the engine or anything else yet. A newer version can stop old work running.
4. **See it run.** Run it yourself, or ask for a screen recording of one go from the start. Note any error messages word for word.
5. **Find the last working version.** Check old copies, version control (a tool that keeps every past version), old downloads and builds sent to friends.
6. **Work out the stage** using [The order to build in](../parts-of-a-game.md#the-order-to-build-in). The stage is the last step whose "Ready to move on?" question gets a yes. Art in a game doesn't mean the earlier steps are done.
7. **Write the report** below, then stop and let them answer.
8. **Start [project notes](project-notes.md)** so the next chat doesn't have to work it out again.

## Sort what you find

| Heading | What goes in it | How sure you must be |
|---|---|---|
| **Works** | Things you saw happen | You ran it, or saw it in a recording |
| **Broken** | Things that fail | Say what happens and how to make it happen |
| **Missing** | Needed for one full round, but not there | Compare with what they said the game should be |
| **Risky** | Could cause trouble later | No backup, unknown licences, old engine version, parts nobody understands |

Anything in the files that you haven't seen running is **not checked**. Say so.

## Keep what works

Old code can look odd for a good reason. Joel Spolsky, a software developer, argues that strange-looking parts are [often fixes for earlier bugs](https://joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i), and that a rewrite from nothing throws them away.

So don't rewrite, delete, rename or "tidy" anything that works without a clear yes. Say what would change and what could break. Build in their style, even if you'd have done it differently.

**From a real game:** the maker of Tunic once showed a friend an early version of its world and said he would [probably throw it all away](https://gamesradar.com/the-creator-of-one-of-last-years-best-indie-games-nearly-threw-the-whole-thing-out-a-year-into-development). The friend's team could already see a whole game in it. He kept going, and it won awards.

## A sample report

> **Your game:** a top-down game where you collect eggs and dodge foxes.
>
> **Stage:** you have a toy (step 2). There's no full round yet, because you can't win or lose.
>
> **Works:** moving, picking up eggs, the farm map (I ran these).
>
> **Broken:** foxes walk through fences. It happens every time near the barn.
>
> **Missing:** losing, restarting, a title screen.
>
> **Risky:** this is the only copy I know of. I've made a dated one. I don't know where the music came from.
>
> **Not checked:** the shop. There are files for it, but I can't reach it in the game.
>
> **I suggest:** add losing and restarting, so someone can play a whole round. Then fix the fences. The shop can wait. Does that sound right, and is there anything I mustn't change?

## Suggesting what's next

Pick in this order: what stops it running, then what stops a full round, then the thing they care about most. Offer one small job first. If the plan is far bigger than what's built, do a [size check](size-check.md). If fixes keep failing, go to [rescue a project](rescue-a-project.md).

## What usually goes wrong

- **Changing things while looking around.** Look first, then agree.
- **Trusting old notes or memory.** They say what was planned. The game shows what's there.
- **Calling it a mess and starting again.** The person loses work they were proud of.
- **A report that's all bad news.** List what works too, honestly.
- **Adding the new idea first.** It hides what was already broken.

## Copy and paste this

> I've got a half-made game. Before you change anything, help me save a dated copy. Then look at the files, ask what I like about it, and see it running. Tell me what stage it's at, what works, what's broken, what's missing and what's risky, and what you haven't checked. Don't rewrite or delete anything that works unless I say yes.

## Sources

- [Congratulations, you've inherited some code, Software Sustainability Institute](https://www.software.ac.uk/guide/congratulations-youve-inherited-some-code)
- [Sorry, but the game does not build anymore, Game Developer](https://www.gamedeveloper.com/design/opinion-sorry-but-the-game-does-not-build-anymore)
- [Things you should never do, part 1, Joel on Software](https://joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i)
- [The maker of Tunic nearly threw it out, GamesRadar+](https://gamesradar.com/the-creator-of-one-of-last-years-best-indie-games-nearly-threw-the-whole-thing-out-a-year-into-development)
