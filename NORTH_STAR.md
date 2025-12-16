# rise-kit — North Star

*The destination. Check against this.*

---

## Soul

A personal presentation toolkit for ML/AI workshops and technical talks. Jupyter notebooks that look professional, run code live, and adapt to any context — from company boardrooms to YouTube tutorials. Copy, customize, present.

---

## When It's Working

*What can you do when this exists? User perspective, present tense.*

**You can:**
- Clone the repo, open a template, and have a polished presentation in minutes
- Switch between dark and light modes with one variable change
- Run live code demos (model inference, API calls) with styled widgets
- Customize colors/branding for different contexts without breaking anything
- Present confidently knowing the slides look consistent and professional

**The system:**
- Renders edge-to-edge backgrounds on all slide types
- Styles ipywidgets to match the presentation theme
- Works offline (no CDN dependencies that could fail)
- Maintains visual consistency across all components
- Survives minor design tweaks without structural collapse

---

## Proof (Done When)

- [ ] **Two theme modes** — Dark and light, switchable via single variable
- [ ] **5 slide types** — Title, content, data, quote, CTA — all with distinct backgrounds
- [ ] **Component library** — Cards, badges, callouts, stats, quotes render consistently
- [ ] **Styled widgets** — Text input, button, dropdown, output area match theme
- [ ] **Live code execution** — Code cells styled, output formatted cleanly
- [ ] **Zero visual bugs** — No container edges, no inconsistent spacing, no broken layouts
- [ ] **Easy customization** — Change primary/accent colors in one place, everything updates
- [ ] **Portable setup** — `pip install -r requirements.txt` + open notebook = working
- [ ] **Clean codebase** — No dead files, documented structure, maintainable

---

## Constraints

*What we commit to preserving when making changes.*

1. **Structure over style** — CSS architecture must survive design tweaks
2. **Scoped styles** — All presentation CSS under `.reveal`, Jupyter UI untouched
3. **Single source of truth** — One CSS file for presentations, variables at top
4. **No magic** — Clear, readable CSS; no preprocessors required
5. **Offline-first** — Fonts can be Google Fonts (cached), but no runtime dependencies

---

## Not This

*Explicit scope boundaries. What we're NOT building.*

- Not a full design system with 50+ components
- Not a JupyterLab extension (classic notebook + RISE only)
- Not supporting multiple notebooks open simultaneously
- Not building custom JavaScript interactions (ipywidgets only)
- Not creating an npm package or build pipeline

---

## Customization Model

When adapting for different contexts:

```
Quick swap (< 1 min):
├── Theme mode (dark/light)
├── Primary color
└── Accent color

Medium effort (< 10 min):
├── Typography (font family)
├── Logo/branding placement
└── Slide background intensity

Full rebrand (< 1 hour):
├── Complete color palette
├── Custom slide backgrounds
└── New component variants
```

---

## Widget Priority

| Widget | Priority | Use Case |
|--------|----------|----------|
| Text input | Must | Prompt entry for LLM demos |
| Button | Must | Trigger inference/actions |
| Output area | Must | Display model responses |
| Code cell | Must | Live coding in workshops |
| Dropdown | Should | Model/parameter selection |
| Slider | Could | Temperature, numeric params |
| Progress | Could | Long-running operations |

---

*Created: 2025-12-16*
*Owner: Berkay*
