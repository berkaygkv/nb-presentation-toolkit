# Blueprint — rise-kit

Technical construction plan. How we build it.

---

## Architecture

```
rise-kit/
├── templates/              # Starter notebooks (copy to begin)
│   └── basic.ipynb         # Minimal working template
├── assets/
│   ├── css/
│   │   ├── theme.css       # Core theme (colors, typography)
│   │   └── components.css  # Cards, callouts, badges, etc.
│   └── js/                 # Future: custom interactions
├── components/             # Python helpers
│   └── widgets.py          # ipywidgets wrappers
├── examples/               # Complete demo presentations
└── docs/
    └── design-vision.md    # Visual spec (reference)
```

**Flow**: User copies a template → edits content → runs notebook → enters RISE slideshow.

CSS loaded via notebook metadata or RISE custom.css config.

---

## Components

| Component | Purpose | Status |
|-----------|---------|--------|
| theme.css | Core colors, typography, slide backgrounds | done |
| components.css | Cards, callouts, badges, stats, quotes | done |
| widgets.py | Python helpers for interactive elements | done |
| basic.ipynb | Minimal starter template | done |
| demo.ipynb | Full example with all components | done |

---

## Data Flow

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│  Notebook   │────▶│    RISE      │────▶│  reveal.js  │
│  (cells)    │     │  (converts)  │     │  (renders)  │
└─────────────┘     └──────────────┘     └─────────────┘
       │                                        │
       ▼                                        ▼
┌─────────────┐                         ┌─────────────┐
│  ipywidgets │                         │  CSS Theme  │
│  (Python)   │                         │  (styling)  │
└─────────────┘                         └─────────────┘
```

- Cells with `slideshow` metadata become slides
- Cell types: `slide`, `subslide`, `fragment`, `skip`, `notes`
- CSS classes applied via cell metadata
- ipywidgets render in cells, survive slideshow mode

---

## Key Decisions

| Decision | Rationale | Date |
|----------|-----------|------|
| Dark theme default | Modern, reduces eye strain, matches tech aesthetic | 2025-12-15 |
| ipywidgets over JS | Stay in Python, simpler for users, no build step | 2025-12-15 |
| CSS-only components | No JS dependencies, works with RISE out of box | 2025-12-15 |
| Gradient accents | Visual interest without complexity | 2025-12-15 |

---

## Dependencies

| Dependency | Purpose | Version |
|------------|---------|---------|
| notebook | Classic notebook (RISE incompatible with 7+) | >=6.0,<7.0 |
| rise | Slideshow extension (deprecated, stable) | ==5.7.1 |
| ipywidgets | Interactive widgets | >=7.6,<8.0 |

**Note:** RISE is officially deprecated for classic notebook. Future migration path: `jupyterlab-rise` for JupyterLab 3+.

---

## Theme Spec (from design-vision)

```
Colors:
  --bg-dark: #0f0f1a
  --bg-card: #1e1e2e
  --accent-indigo: #6366f1
  --accent-purple: #a855f7
  --accent-pink: #ec4899
  --text-primary: #f8fafc
  --text-muted: #94a3b8

Typography:
  Headings: Inter
  Code: JetBrains Mono

Spacing:
  Card radius: 12px
  Button radius: 8px
```

---

## Open Questions

- CSS injection: custom.css vs notebook metadata vs HTML in markdown cells?
- Widget styling: pure CSS or custom ipywidgets subclasses?

---

## Implementation Order

1. Git init + directory structure + requirements.txt
2. theme.css (core styles)
3. components.css (cards, callouts, etc.)
4. basic.ipynb template with CSS loading
5. Test in RISE slideshow
6. widgets.py helpers
7. Full example notebook

---

*Created: 2025-12-15*
