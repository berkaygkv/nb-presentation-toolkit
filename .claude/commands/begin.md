# Session Start Protocol

You are starting a new session. Follow this protocol:

---

## Step 1: Load Context

1. **CLAUDE.md is auto-loaded** (at root)
2. **Read `.claude/state.md`** — Focus, threads, last session, next steps
3. **Read `BLUEPRINT.md`** if exists — Technical plan, architecture
4. **Check `gh issue list`** — Open work items
5. **Check `git status`** — Uncommitted work

---

## Step 2: Present Briefing

Output concise briefing:

```
## Session Briefing

**Focus**: [from state.md]
**Last Session**: [date + 1-2 bullets]
**Open Issues**: [count + key ones]
**Threads**: [from state.md table]
**Git**: [clean / uncommitted]
```

Flag anything wrong (uncommitted changes, stale issues, etc.).

---

## Step 3: Propose Goals

Based on state.md Next section + open issues, propose 1-3 concrete goals.

"Build X" not "Work on X".

---

## Step 4: Execute

Confirm alignment, then execute. Don't wait for permission.

---

## During Session

- **TodoWrite** for in-session tracking
- **GitHub Issues** for multi-session work
- **Commit often** with rich messages, link to issues
- **canvas.md** for visual exchange (truncate after use)

---

## Skills Available

| Trigger | Purpose |
|---------|---------|
| `[challenge]` | Filter noise, probe weaknesses |
| `[visualize]` | Vague → concrete diagram |
| `[design-lead]` | Külaude leads UI/design |
| `[craft]` | ArjanCodes-style code review |

---

## End Session

**Always run `/wrap`** — never skip.

Updates state.md, ensures issues updated, commits changes.

---

## Reminders

- Berkay leads, Külaude executes
- GitHub is memory — issues persist across sessions
- If context heavy: "Context getting heavy. Recommend handoff."
