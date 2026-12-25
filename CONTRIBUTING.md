# Helping with Palamedes

Corrections, missing game types and clearer wording are all welcome. Open an issue, or send a pull request.

## Writing a game page

Copy the layout of [games/action/2d-platformer.md](games/action/2d-platformer.md) and keep every heading.

- Write for someone who has never made a game. Explain any technical word where you use it.
- Keep it short, about 650 to 1,000 words.
- Use your own words. Don't copy text from other guides.
- Give a source link for any fact about a real game or the people who made it.
- Research it first, and list at least three sources at the end.
- Include every other name people use for that type, including old and regional ones.
- Call numbers starting points, because they need testing.
- Don't write about prices or store rules as if they will never change.

Then run this. It checks every page and rebuilds the index and the `a-z` folder, so don't edit those by hand:

```
python3 tools/check.py
```
