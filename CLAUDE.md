# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

---

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run Jupyter with RISE
jupyter notebook

# Preview presentation (within notebook)
# Click "Enter/Exit RISE Slideshow" button or press Alt+R
```

## Tech Stack

- **RISE**: Jupyter extension for slideshows (reveal.js under the hood)
- **ipywidgets**: Interactive UI components
- **Custom CSS**: Theme and component library in `assets/css/`

## Architecture

(To be filled as codebase develops)

Expected structure:
```
rise-kit/
├── templates/          # Reusable notebook templates
├── assets/
│   ├── css/           # Theme + component styles
│   └── js/            # Custom interactions
├── components/         # Python helpers for widgets
└── examples/          # Demo presentations
```

## Working with RISE

- Slides are Jupyter cells with `slideshow` metadata
- Use `slide`, `subslide`, `fragment` cell types
- Custom CSS classes go in cell metadata
- ipywidgets for interactivity, not JavaScript

---

# rise-kit

A reusable Jupyter+RISE presentation template with modern visuals, interactive components, and easy theming. Makes Python presentations not suck.

---

## Context

**Created**: 2025-12-15
**Tech Stack**: Python, Jupyter, RISE, HTML/CSS/JS, ipywidgets
**Status**: New — first session pending

---

## This Project

A presentation framework that transforms boring RISE slideshows into polished, interactive experiences. Key differentiators:

- **Modern CSS component library** — cards, grids, callouts, stats, quotes
- **Interactive widgets** — buttons, sliders, text inputs that DO things
- **Live code execution** — run model inference, show real outputs
- **Easy theming** — swap colors/fonts in one place
- **Copy-paste ready** — use as template for any topic

The LLM-workshop folder has existing work (CSS, components) to migrate.

---

## Document Hierarchy

| Document | Answers | Update |
|----------|---------|--------|
| `NORTH_STAR.md` | What is this when done? | Rarely — only when vision shifts |
| `BLUEPRINT.md` | How do we build it? | When architecture changes |
| `.claude/state.md` | Where are we? What's next? | Every session |
| `.claude/canvas.md` | Visual idea exchange | Ephemeral — truncate after use |

When lost: zoom up to North Star or Blueprint.

---

## Skills

| Skill | Purpose | Trigger |
|-------|---------|---------|
| `[challenge]` | Filter noise, force elaboration, expose weak thinking | Complex decisions, need critical eye |
| `[visualize]` | Vague feelings → concrete diagrams | Need to see something |
| `[design-lead]` | Külaude leads UI/design | Frontend/UI work |
| `[craft]` | ArjanCodes-style code review | Want elegance review |

---

## Gates

### Research Gate

Before implementing with unfamiliar tech:
1. Check `.claude/references/` — do we have knowledge?
2. If gap exists → `knowledge-curator` agent or `gemini` skill
3. Design only after research complete

---

## Session Flow

**Start**: `/begin` — load state, check issues, briefing, scope session
**During**: TodoWrite for progress, GitHub Issues for multi-session work, commit often
**End**: `/wrap` — update state.md, ensure issues updated, commit changes

---

## GitHub as Memory

| Need | Tool |
|------|------|
| Multi-session work | GitHub Issue |
| In-session tasks | TodoWrite |
| Ideas/sparks | Issue + `idea` label |
| Completed work | Commit (link to issue) |

---

## Quick Reference

```
/begin              Start session
/wrap               End session (required)
[challenge]         Want critical filtering
[visualize]         Turn vague → concrete diagram
[design-lead]       Külaude leads UI/design
[craft]             Code elegance review
"context check?"    Query context health
```

---

*Bootstrapped from kulaude-home on 2025-12-15*
