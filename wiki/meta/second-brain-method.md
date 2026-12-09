# How this second brain is built

Source: `raw/2026-12-09-nate-herk-second-brain.md`

- **Level chosen:** 1 + 2. A CLAUDE.md router plus a small markdown wiki with an index.
  Nate Herk's advice is to use the lowest level that answers your questions. This brain has
  fewer than 30 notes, so vector search or a knowledge graph would be overkill.
- **Four C's mapping:** Context = `context/`, `decisions/` · Connections = `raw/` ·
  Capabilities = `.claude/skills/` · Cadence = `context/cadence.md`.
- **Flow:** source → `raw/` (untouched) → distilled `wiki/` page → `index.md` line → skill uses wiki → deliverable in `projects/`.
- **Trust rule:** every product claim in a deliverable must trace to a `raw/` file.
