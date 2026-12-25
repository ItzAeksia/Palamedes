# Rescuing a broken project

> **Use this when:** fixes keep failing, new bugs appear as old ones go, or nobody dares touch the code.
> **You might say:** "we're going in circles", "it was working yesterday", "you've broken it again", "should I just start over?"

**In one sentence:** stop, save a copy, get back to something that works, then find the cause one step at a time.

For a single complaint about your AI, try the table in [say it](../say-it.md#problems-with-the-ai-itself) first. This page is for when that hasn't worked.

## What the AI should do

1. **Stop changing things.** Say plainly that you're stuck. After two failed fixes for the same problem, don't try a third guess.
2. **Save the broken version** in a dated copy. It may hold good work.
3. **Find the last version that worked.** Run that copy and check it really does. Keep playing it from a separate copy.
4. **List what changed since**, including settings, new art, add-ons and engine updates.
5. **Make the problem happen on purpose.** Write the exact steps. If it involves luck, fix the random seed (the number that sets what "random" gives), so it happens the same way each time.
6. **Narrow it down.** Try the version halfway between working and broken, then halve again. If you use Git, a tool that saves past versions, [git bisect](https://git-scm.com/docs/git-bisect) does the halving. Without saved versions, switch off half of the suspect parts in a copy.
7. **Guess the cause, say what you expect, then test it** by changing one thing. If it doesn't help, undo that change before the next.
8. **Prove the fix.** Repeat the same steps, then check saving and one full round.
9. **Write it in the [project notes](project-notes.md):** the cause, the fix and what didn't work.

## Breaking out of the circle

An O'Reilly writer calls it a **rehash loop**: the AI [offers the same wrong answer in new clothes](https://www.oreilly.com/radar/understanding-the-rehash-loop/), and it usually means something it needs is missing. So don't reword the request. Instead:

- **AI:** list what you're assuming, and ask the person to check each one.
- **Add evidence:** the exact error, a recording, what should happen, or the engine version.
- **Start a new chat** with the notes, the steps and the failed attempts. Leave the old argument behind.

## Go back, tidy up or start again?

| Choose | When | Watch out for |
|---|---|---|
| **Go back** | It worked recently and little good work came after | Add the good changes again one at a time, testing each |
| **Fix forward** | You know the cause, or there's no working copy | One change at a time |
| **Tidy up** | It runs, but every change is slow and risky | Do it after the bug is fixed, never in the same step |
| **Rebuild one part** | One system keeps failing and the rest is fine | Keep the old one until the new one passes the same checks |
| **Start again** | The foundation is wrong for the game, such as online play never planned for | You'll lose old fixes. Try a tiny test of the new way first |

"Messy" alone isn't a reason to start again. Before suggesting it, say what would be kept (ideas, art, sounds, numbers, levels), what would be lost and how you know the new way will work. Then wait for a yes.

**From a real game:** after their publisher deal ended, the team behind Guns of Icarus Online [started over in large part](https://www.gamedeveloper.com/business/guns-of-icarus-online-post-mortem-part-ii-starting-over). They threw away five months of art work, cut features added for the publisher and rebuilt the networking. They had clear reasons and knew what game they wanted.

## A sample reply

> "I've tried twice and the door still won't open after loading a save, so I'm stopping. I've kept today's version. Monday's copy works, can you confirm? Three things changed since: new save code, two levels and the sound settings. I'll test with only the save code added. If the door sticks, the fault is there. If not, we try the levels next."

## What usually goes wrong

- **Going back and losing the good work**, because the broken version wasn't saved.
- **Old saves failing.** A newer save may not load in an older version. Test with a new one.
- **Fixing the sign, not the cause.** Forcing the door open leaves the save still wrong.
- **Changing three things at once.** Then nobody knows what helped.
- **Starting again with the same habits.** No saved versions and huge changes will end the same way.

## Copy and paste this

> We're going in circles. Stop fixing. Save a dated copy of what we have, then help me find the last version that worked. Write the steps that make the problem happen, list what changed, and test one possible cause at a time. Undo anything that doesn't help. Before suggesting we start again, tell me what we'd keep and lose, and wait for my answer.

## Sources

- [Understanding the rehash loop, O'Reilly](https://www.oreilly.com/radar/understanding-the-rehash-loop/)
- [Debugging lecture, University of British Columbia game course](https://www.cs.ubc.ca/~rhodin/2023_2024_CPSC_427/lectures/13_debugging.pdf)
- [git bisect, official Git documentation](https://git-scm.com/docs/git-bisect)
- [Guns of Icarus Online post-mortem, part 2, Game Developer](https://www.gamedeveloper.com/business/guns-of-icarus-online-post-mortem-part-ii-starting-over)
- [Things you should never do, part 1, Joel on Software](https://joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i)
