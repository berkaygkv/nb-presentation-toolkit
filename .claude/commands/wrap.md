# Session Wrap Protocol

You are ending a session. This is MANDATORY — never skip.

---

## Step 1: Summarize Session

What happened this session? 2-3 bullets max.

---

## Step 2: Update GitHub Issues

For each issue worked on:
- Progress made → comment on issue
- Done → close issue
- Blocked → add `blocked` label, comment why

---

## Step 3: Update state.md

**Replace entirely** — never append.

```markdown
# State

## Focus
[Current objective — one line]

## Threads
| Thread | Status | Notes |
|--------|--------|-------|
| ... | active/pending/blocked | ... |

## Last Session
[Today's date]
- [bullet 1]
- [bullet 2]

## Next
1. [Specific next step]

## Parking Lot
| Item | Context |
|------|---------|
| ... | ... |
```

---

## Step 4: Commit Changes

If uncommitted changes exist:

1. `git status` — review what changed
2. `git diff` — verify changes
3. Commit with rich message:

```
<type>(<scope>): <summary>

- <key change 1>
- <key change 2>

Relates to #<issue> (if applicable)
```

Types: feat, fix, refactor, docs, chore

---

## Step 5: Clean Up

- Truncate canvas.md if used
- Clear completed TodoWrite items

---

## Output

Confirm wrap completed:

```
## Session Wrapped

**Summary**: [1-2 sentences]
**Issues Updated**: [list or "none"]
**Committed**: [hash] or "no changes"
**Next Focus**: [specific suggestion]
```
