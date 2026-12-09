# Second brain (Claude Code)

A small, working second brain run by Claude Code, built the way Nate Herk recommends:
use the **lowest level that works**. Here that's a `CLAUDE.md` router (Level 1) plus a
markdown wiki with an index (Level 2), organised by his **Four C's**.

```
CLAUDE.md                  ← router: who I am, where things live, filing rules
context/                   ← Context: about me, priorities, cadence (routines)
decisions/decision-log.md  ← Context: dated decisions
raw/                       ← Connections: untouched sources (web pages, briefs, research)
wiki/index.md              ← Level 2 wiki: start here
wiki/wylth/…  wiki/content/…  wiki/meta/…
.claude/skills/reel-script ← Capabilities: reusable skill
prompts/log.md             ← every prompt used, kept for review
projects/wylth-reel/       ← the deliverable: brief, script, shot list, render code, reel
```

**How it works:** a source goes into `raw/` untouched → it's distilled into a `wiki/` page that
cites it → a line is added to `index.md` → a skill reads the wiki → the deliverable lands in `projects/`.
Every product claim in the output traces back to a raw source.

**First use:** the Wylth reel. `projects/wylth-reel/script.md` explains the three aligned hooks.
`wylth-reel-draft.mp4` is the rendered reel (39.8 s). `prompts/log.md` has every prompt.

Open the folder in Claude Code (or as an Obsidian vault) and ask anything. Claude reads `CLAUDE.md` first.
