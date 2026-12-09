# Cadence: routines that keep this brain useful

| When | Routine | Prompt / trigger |
|---|---|---|
| Every new source | Drop it in `raw/`, then: "File this into the wiki and update the index." | manual |
| End of each work session | "Append today's decisions to the decision log and any prompts I used to prompts/log.md." | manual |
| Weekly (Sunday) | "Read wiki/index.md. List stale or duplicate pages, unverified claims, and gaps for my current priorities." | scheduled |
| When Claude is confidently wrong | Fix the rule in `CLAUDE.md` or the skill, not just the answer. | event |

Security note: a prompt is not a permission layer. Any live connection (email, CRM) gets a
read-only, minimum-scope key. Sensitive client data stays out of this repo.
