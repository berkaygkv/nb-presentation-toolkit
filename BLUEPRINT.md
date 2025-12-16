# Blueprint — rise-kit

Technical construction plan. How we build it.

---

## Architecture

```
rise-kit/
├── assets/
│   └── css/
│       └── rise-only.css      # Single source of truth for presentation styles
├── templates/
│   ├── basic.ipynb            # Minimal starter (copy to begin)
│   └── rise.css               # Template-local CSS (for isolation)
├── examples/
│   └── llm-intro.ipynb        # Full demo with all components
├── components/
│   └── widgets.py             # Python helpers for styled ipywidgets
├── docs/
│   ├── design-vision.md       # Original visual spec (reference)
│   └── NEOVA_DESIGN_SYSTEM.md # Comprehensive design system docs
└── NORTH_STAR.md              # What "done" looks like
```

**Flow**: Copy template → edit content → run notebook → enter RISE (Alt+R)

---

## CSS Architecture

### Single File Strategy

All presentation styles live in `rise-only.css`:

```css
/* Structure (top to bottom): */
1. Google Fonts import
2. Fullscreen slide rules
3. Design tokens (CSS variables) ← CUSTOMIZE HERE
4. Base reveal styles
5. Typography
6. Slide backgrounds (5 types × 2 modes)
7. Components (cards, badges, callouts, etc.)
8. Glassmorphism effects
9. Animations
10. Utility classes
11. Code blocks
12. Jupyter element overrides
13. Reveal.js controls
```

### Customization Points

Change these variables at the top of `.reveal {}`:

```css
/* Primary brand */
--neova-teal: #007575;      /* ← Change this */

/* Secondary accent */
--neova-gold: #c9a227;      /* ← Change this */

/* Tertiary/energy */
--coral: #e86452;           /* ← Change this */

/* Background base (light mode) */
--bg-base: #f0f4f4;         /* ← Change this */

/* Dark mode colors are derived but can be overridden */
```

### Theme Switching

Currently: Light mode only
Needed: Add dark mode toggle

```css
/* Planned approach */
.reveal.dark-mode {
  --bg-base: var(--dark-base);
  --text-primary: var(--dark-text-primary);
  /* ... other overrides */
}
```

Toggle via class on `.reveal` element or notebook metadata.

---

## Component Status

| Component | Status | Location | Notes |
|-----------|--------|----------|-------|
| Slide backgrounds | Working | rise-only.css | 5 types, light mode only |
| Cards | Working | rise-only.css | Glass variants available |
| Badges | Working | rise-only.css | primary, accent variants |
| Callouts | Working | rise-only.css | info, warning, success |
| Stats | Working | rise-only.css | stat-card, stat-value |
| Quotes | Working | rise-only.css | Left-bar accent style |
| Grids | Working | rise-only.css | 2, 3, 4 column |
| Animations | Working | rise-only.css | Fragment + hover effects |
| **Dark mode** | **TODO** | — | Need to implement toggle |
| **Widgets** | **TODO** | widgets.py | Need styled ipywidgets |

---

## Dead Code Inventory

Files that exist but are NOT loaded by notebooks:

| File | Contents | Decision |
|------|----------|----------|
| `assets/css/tokens.css` | Design tokens | Merged into rise-only.css |
| `assets/css/backgrounds.css` | Background effects | Merged into rise-only.css |
| `assets/css/components.css` | Component styles | Merged into rise-only.css |
| `assets/css/animations.css` | Keyframes | Merged into rise-only.css |
| `assets/css/theme.css` | Theme variables | Merged into rise-only.css |
| `assets/css/jupyter-ui.css` | Jupyter overrides | Not needed (scoped to .reveal) |
| `templates/rise.css` | Template CSS | May be stale copy |
| `examples/rise.css` | Example CSS | May be stale copy |

**Action**: After confirming rise-only.css is complete, archive or delete these.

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
│  ipywidgets │                         │ rise-only   │
│  (Python)   │                         │    .css     │
└─────────────┘                         └─────────────┘
```

- Cell 0 loads CSS via `display(HTML('<link ...>'))`
- Markdown cells with `<div class="slide-*">` get styled
- `:has()` selectors apply backgrounds to parent RISE sections
- ipywidgets render in cells, need custom styling (TODO)

---

## Key Decisions

| Decision | Rationale | Date |
|----------|-----------|------|
| Single CSS file | Simpler loading, easier to maintain | 2025-12-16 |
| Light mode default | Safer for varied contexts | 2025-12-16 |
| :has() selectors | Apply backgrounds to RISE sections | 2025-12-16 |
| Scoped to .reveal | Jupyter UI stays vanilla | 2025-12-16 |
| No CSS preprocessor | Keep it simple, no build step | 2025-12-16 |

---

## Dependencies

| Dependency | Purpose | Version |
|------------|---------|---------|
| notebook | Classic notebook | >=6.0,<7.0 |
| rise | Slideshow extension | ==5.7.1 |
| ipywidgets | Interactive widgets | >=7.6,<8.0 |

**Note**: RISE requires classic notebook (not JupyterLab).

---

## Implementation Roadmap

### Phase 1: Stabilize (Current)
- [x] Single CSS file consolidation
- [x] Fluid backgrounds
- [ ] Fix any remaining visual bugs
- [ ] Verify all 5 slide types work

### Phase 2: Dark Mode
- [ ] Add dark mode variables
- [ ] Create `.reveal.dark-mode` overrides
- [ ] Test all components in dark mode
- [ ] Document theme switching

### Phase 3: Widgets
- [ ] Style text input
- [ ] Style button (primary, secondary)
- [ ] Style output area
- [ ] Style dropdown
- [ ] Create widget demo notebook

### Phase 4: Cleanup
- [ ] Remove dead CSS files
- [ ] Update templates with latest CSS
- [ ] Write setup instructions in README
- [ ] Final visual QA

---

*Last updated: 2025-12-16*
