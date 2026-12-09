# Prompt log

Every prompt used to build this brain and the Wylth reel, in order. Tool: Claude Code (Claude Opus), 9 Dec 2026.

---

### 1. Kick-off (me → Claude Code)
> [screenshot of the Wylth task message]
> then: "complete it now"

### 2. Research: Wylth (Claude → web-fetch sub-agent)
> Fetch https://wylth.com/ (and if linked, its features / product / about pages) and report: (1) what Wylth
> is and who it's for (mutual fund distributors / MFDs in India), (2) a concrete list of its features and
> modules exactly as the site names them, only what the site actually says, (3) any specific numbers/claims
> they make, (4) their tagline wording. Say clearly which items you could not verify.

→ saved as `raw/2026-12-09-wylth-homepage.md`

### 3. Research: Nate Herk's method (Claude → web search + web-fetch sub-agent)
> Search: "Nate Herk" "second brain" Claude
> Then: Read the summaries of his "Every Level of a Claude Second Brain" and "Ultimate Second Brain" videos.
> Report concretely how he structures it: (1) the Four C's (Context, Connections, Capabilities, Cadence) and
> what files implement each; (2) the 5 levels and what level 1/2 look like; (3) specific folder/file names and
> daily habits. Say what you could not verify.

→ saved as `raw/2026-12-09-nate-herk-second-brain.md`, `wiki/meta/second-brain-method.md`

### 4. Build the brain (Claude, working from the research)
> Build a Level 1 + Level 2 second brain: a CLAUDE.md router mapping the Four C's to folders, raw/ for
> untouched sources, a wiki/ with an index and one distilled page per topic that cites its raw source,
> a decision log, a cadence file, and a reusable /reel-script skill. Never put a product claim in the wiki
> that isn't in a raw source.

### 5. Wiki: MFD before/after (Claude)
> From wiki/wylth/product.md, map an independent MFD's daily pain points to the specific Wylth module that
> removes each one. Only use features listed on wylth.com; label general industry context as such.

### 6. Script (via `/reel-script` skill)
> /reel-script Wylth, for an independent mutual fund distributor in India who runs the business on Excel and
> WhatsApp. 30–45 seconds. One idea: Wylth turns admin time into advising time.

Skill steps it ran: read index → 3 hook options (visual/spoken/text) → alignment test → picked option A →
6 beats, ≤100 words → fact-check every claim against `wiki/wylth/product.md`.
→ `projects/wylth-reel/script.md`

### 7. Render (Claude)
> Render the script as a 1080×1920 30 fps draft reel: Windows TTS voiceover per beat, motion-graphics frames
> in Pillow, piped to ffmpeg. The visual hook, the text hook and the spoken hook must all be present on frame 0.
> Keep it under 45 s.

Review fixes: hook badges weren't visible on frame 0 → forced them visible; ✓ glyphs rendered as boxes →
replaced them with words; 44.7 s → raised the voice rate → 39.8 s.
→ `projects/wylth-reel/render_reel.py`, `wylth-reel-draft.mp4`
