# CLAUDE.md: router for Kamalpreet's second brain

You are working inside my second brain. Read this file first, every session. It tells you
who I am, where things live, and how to file new knowledge. Don't load every folder. Follow
the routes below to the one file you need.

Structure follows Nate Herk's "lowest level that works" approach: **Level 1** (CLAUDE.md
router + organised markdown folders) plus **Level 2** (a small LLM wiki with an index).
The four layers are his "Four C's":

| Layer | What it is here | Where |
|---|---|---|
| **Context** | who I am, what I'm working on, decisions | `context/`, `decisions/` |
| **Connections** | raw sources I've pulled in (web pages, briefs, transcripts) | `raw/` |
| **Capabilities** | reusable skills / prompts that turn knowledge into output | `.claude/skills/` |
| **Cadence** | the routines that keep it alive | `context/cadence.md` |

## Routes: where to look

- About me, my skills, my goals → `context/about-me.md`
- What I'm focused on right now → `context/priorities.md`
- Any topic knowledge → start at `wiki/index.md`, then follow its links
- Original, unedited source material → `raw/` (never edit these, only add)
- Active work → `projects/<project-name>/` (each has a `brief.md`)
- Why I chose something → `decisions/decision-log.md`
- Prompts I've used (kept for review) → `prompts/log.md`

## Rules for filing

1. **New source?** Save it untouched in `raw/` as `YYYY-MM-DD-<slug>.md` with the URL at the top.
   Then distil it into a wiki page and add a line to `wiki/index.md`.
2. **Wiki pages** are short, factual, and cite the `raw/` file they came from.
   If a claim can't be traced to a source, mark it `(unverified)`.
3. **Never invent product facts, numbers or features.** If the wiki doesn't have it, say so.
4. **Major decisions** get one dated line appended to `decisions/decision-log.md`.
5. **Every prompt** used to produce a deliverable gets appended to `prompts/log.md`.
6. Keep things that will still be useful in a year. No transient chatter.

## Skills

- `/reel-script`: turns wiki knowledge into a 30–45 s reel script that opens with
  Kallaway's three aligned hooks (visual + spoken + text). See `.claude/skills/reel-script/SKILL.md`.
