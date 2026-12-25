# Project notes

> **Use this when:** a game will take more than one chat, which is nearly always.
> **You might say:** "it forgot what we decided", "I have to explain everything again", "where were we?", "I'm starting a new chat"

**In one sentence:** one short file says what the game is, what works and what's next, so any new chat can carry on.

## Why it matters

An AI doesn't reliably remember an old chat, and a very long chat can lose details from earlier on. One O'Reilly writer explains that a growing chat gets squeezed down, and the AI [won't tell you what it has forgotten](https://www.oreilly.com/radar/your-ai-agent-already-forgot-half-of-what-you-told-it/). Notes in a file don't fade.

They also help you. After two weeks away, you won't remember either.

## What the AI should do

1. **Make the file on day one.** Copy [project-notes-template.md](project-notes-template.md) into the game's folder and fill in what you know. If you can't save files, write it in the chat and ask the person to keep a copy.
2. **Read it at the start of every chat**, then say in two sentences where things stand. Ask if that's right.
3. **Update it when something changes:** a decision, a finished part, a new bug or something that didn't work.
4. **Update it before the chat ends**, and show what you changed.
5. **Keep it short.** Replace old news instead of adding to it. A file nobody reads is no use.
6. **Don't write "works" unless it was run.** Use "built but not tested".

## The two parts people forget

**Decisions, with the reason.** "No online play, because it's one person and the game must finish by summer." Without the reason, a new chat will suggest it again.

**What didn't work.** This stops the AI trying the same failed fix every time it starts fresh.

## Starting a new chat

Start one when you change to a different job, or when the AI repeats itself, forgets things or slows down. First have the notes updated. Then say:

> Read the project notes first. Tell me where we are in two sentences, then we'll work on [one thing].

If your AI can't open your files, attach the notes and only the files that job needs.

## Keep three things apart

| What | Where | Why |
|---|---|---|
| **Notes** | One file in the game's folder | What's true now |
| **Old versions** | version history, or dated copies of the folder | So you can go back when something breaks |
| **Ideas** | The later list in the notes | So they don't creep into this week's work |

The notes describe the game. They aren't a backup of it.

## What usually goes wrong

- **It grows into a diary.** Remove what's finished and no longer matters.
- **It says what was planned, not what's there.** If the notes and the game disagree, check the game, then fix the notes.
- **It's updated "later".** Do it before closing the chat, every time.
- **Secrets end up in it.** Never write passwords, secret keys or people's personal details in the notes, especially if the project is public.

## Copy and paste this

> Set up a project notes file for my game using the template at building/project-notes-template.md in Palamedes. Fill in what we've decided so far and ask me about any gaps. From now on, read it at the start of each chat, update it when something changes, and never mark anything as working unless you ran it.

## Sources

- [Your AI agent already forgot half of what you told it, O'Reilly](https://www.oreilly.com/radar/your-ai-agent-already-forgot-half-of-what-you-told-it/)
- [Why doesn't anyone teach developers about context management? O'Reilly](https://www.oreilly.com/radar/why-doesnt-anyone-teach-developers-about-context-management/)
- [Game design document, Wikipedia](https://en.wikipedia.org/wiki/Game_design_document)
