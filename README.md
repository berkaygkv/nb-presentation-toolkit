# rise-kit

A presentation framework for Jupyter notebooks using RISE. Modern visuals, interactive components, clean slides.

---

## Before You Start

**RISE only works with classic Jupyter Notebook (<7.0).** It does NOT work with:
- JupyterLab
- Notebook 7+
- VS Code notebooks
- Google Colab

If you have a newer Jupyter installation, you'll need a separate environment with the classic notebook.

Check your current version:
```bash
jupyter --version
# Look for "notebook" line — must be <7.0
```

---

## Requirements

| Package | Version | Notes |
|---------|---------|-------|
| Python | 3.8+ | |
| notebook | >=6.0, <7.0 | Classic Jupyter Notebook |
| rise | 5.7.1 | Slideshow extension |
| ipywidgets | >=7.6, <8.0 | Interactive widgets (optional) |

---

## Installation

### Step 1: Create Environment

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/rise-kit.git
cd rise-kit

# Create virtual environment (recommended — isolates from system Jupyter)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Enable Extensions

This step is required — pip install alone is not enough.

```bash
# Enable RISE slideshow extension
jupyter nbextension install rise --py --sys-prefix
jupyter nbextension enable rise --py --sys-prefix

# Enable ipywidgets (if using interactive widgets)
jupyter nbextension enable --py widgetsnbextension --sys-prefix
```

### Step 4: Verify Installation

```bash
# Check RISE is enabled
jupyter nbextension list | grep -i rise
# Should show: rise/main  enabled

# Check notebook version
jupyter --version | grep notebook
# Should show: notebook <7.0
```

---

## Quick Start

### 1. Copy the starter template

```bash
cp templates/basic.ipynb my-presentation.ipynb
cp templates/rise.css rise.css  # CSS must be alongside notebook
```

### 2. Open in Jupyter

```bash
jupyter notebook my-presentation.ipynb
```

### 3. Run the setup cell

The first code cell loads CSS and enables features. Run it before presenting.

### 4. Enter slideshow mode

Press `Alt+R` or click the bar chart icon in the toolbar.

### 5. Navigate

- `Space` or `→` — Next slide/fragment
- `Shift+Space` or `←` — Previous
- `↓` — Next vertical slide (sub-slide)
- `Esc` — Exit slideshow
- `F` — Fullscreen
- `O` — Overview mode

---

## Project Structure

```
rise-kit/
├── assets/css/
│   └── rise-only.css      # Master CSS (source of truth)
├── templates/
│   ├── basic.ipynb        # Starter template — copy this
│   └── rise.css           # CSS for templates
├── examples/
│   ├── demo.ipynb         # Full showcase of all components
│   └── rise.css           # CSS for examples
├── components/
│   ├── __init__.py
│   └── widgets.py         # Python helpers for ipywidgets
└── requirements.txt
```

**Important**: The CSS file must be in the same directory as your notebook, or adjust the path in the setup cell.

---

## How It Works

### Architecture

```
┌─────────────┐     ┌──────────────┐     ┌─────────────┐
│  Notebook   │────▶│    RISE      │────▶│  reveal.js  │
│  (cells)    │     │  (converts)  │     │  (renders)  │
└─────────────┘     └──────────────┘     └─────────────┘
       │                                        │
       ▼                                        ▼
┌─────────────┐                         ┌─────────────┐
│  ipywidgets │                         │  rise.css   │
│  (Python)   │                         │  (styles)   │
└─────────────┘                         └─────────────┘
```

1. Each Jupyter cell becomes a slide (configured via cell metadata)
2. RISE converts the notebook to a reveal.js presentation
3. Custom CSS overrides reveal.js defaults with modern styling
4. Markdown cells use HTML with CSS classes for components
5. Code cells can display interactive widgets

### Setup Cell

Every presentation needs this setup cell as the first code cell. Set its slide type to "Skip" so it's hidden from the slideshow.

```python
from IPython.display import display, HTML

# Load CSS
display(HTML('<link rel="stylesheet" href="rise.css">'))

# Enable show-code tag support (for live coding demos)
display(HTML("""
<script>
setTimeout(() => {
  document.querySelectorAll('.cell-tag').forEach(tag => {
    if (tag.textContent.trim() === 'show-code') {
      tag.closest('.cell').classList.add('show-code');
    }
  });
}, 100);
</script>
"""))
```

**Note**: You must run this cell before entering slideshow mode. If CSS doesn't load, re-run this cell.

---

## Slide Types

Wrap your slide content in a `<div>` with one of these classes to apply background styling:

| Class | Purpose | Background |
|-------|---------|------------|
| `slide-title` | Opening/title slides | Gradient with decorative elements |
| `slide-content` | Standard content | Clean, subtle texture |
| `slide-data` | Data/stats heavy | Grid pattern overlay |
| `slide-minimal` | Text-focused | Plain, maximum readability |
| `slide-cta` | Call-to-action/closing | Accent gradient |

### Example

```markdown
<div class="slide-title">

<span class="badge primary">TOPIC</span>

<h1 class="gradient-text">Welcome to My Presentation</h1>

<p class="lead">Subtitle goes here</p>

</div>
```

**Note**: Leave blank lines between the opening `<div>` and your markdown content for proper rendering.

---

## Components Reference

### Cards

```html
<div class="card glass">
  <div class="card-header">Title</div>
  <div class="card-body">Content here</div>
</div>
```

Variants: `glass`, `glass-teal`, `hover-lift`, `hover-shine`

### Stat Cards

```html
<div class="stat-card glass">
  <div class="stat-value text-teal">42</div>
  <div class="stat-label">Description</div>
</div>
```

### Badges

```html
<span class="badge primary">PRIMARY</span>
<span class="badge accent">ACCENT</span>
<span class="badge outline">OUTLINE</span>
```

### Callouts

```html
<div class="callout info glass">
  <div class="callout-header">Title</div>
  <div class="callout-body">Message content</div>
</div>
```

Types: `info`, `warning`, `success`

### Quotes

```html
<div class="quote glass">
  <div class="quote-text">The quote text here.</div>
  <div class="quote-author">— Author Name</div>
</div>
```

### Steps

```html
<div class="steps">
  <div class="step">
    <div class="step-number">1</div>
    <div class="step-content">
      <div class="step-title">Step Title</div>
      <div class="step-description">Description</div>
    </div>
  </div>
  <!-- More steps... -->
</div>
```

### Grid Layouts

```html
<div class="grid-2">
  <div>Left column</div>
  <div>Right column</div>
</div>

<div class="grid-3">
  <div>One</div>
  <div>Two</div>
  <div>Three</div>
</div>
```

Also available: `grid-4`, `two-col`

---

## Typography

| Class | Effect |
|-------|--------|
| `gradient-text` | Animated gradient text |
| `text-teal` | Teal color |
| `text-gold` | Gold color |
| `text-coral` | Coral color |
| `lead` | Larger intro text |
| `caption` | Smaller caption text |
| `muted` | Dimmed text |

---

## Animations

### Fragments (Progressive Reveal)

Reveal content step-by-step with spacebar/arrow keys:

```html
<p class="fragment fade-up">Appears first</p>
<p class="fragment fade-up">Appears second</p>
<p class="fragment scale-in">Appears third with scale</p>
```

Fragment types: `fade-up`, `fade-down`, `fade-left`, `fade-right`, `scale-in`, `zoom-in`

### Hover Effects

Add to any element:
- `hover-lift` — Lifts on hover
- `hover-glow` — Glow effect on hover
- `hover-shine` — Shine sweep on hover
- `effect-float` — Gentle floating animation
- `effect-glow` — Pulsing glow

---

## Show Code for Live Demos

By default, code cell inputs are hidden — only outputs display. This keeps slides clean when using widgets.

For live coding demos where you need to show the code:

1. Select the code cell
2. View → Cell Toolbar → Tags
3. Add tag: `show-code`
4. Run the setup cell (or re-run if already run)

The tagged cell will show both input and output in slideshow mode.

---

## Cell Metadata (Slide Types)

Configure which cells become slides:

1. View → Cell Toolbar → Slideshow
2. For each cell, select:
   - **Slide**: New horizontal slide
   - **Sub-Slide**: Vertical slide (navigate with ↓)
   - **Fragment**: Appears progressively on current slide
   - **Skip**: Hidden from slideshow (use for setup cell)
   - **Notes**: Speaker notes (visible in speaker view)

---

## Customization

### Colors

Edit these CSS variables in `rise.css` (inside `.reveal {}`):

```css
/* Primary brand color */
--neova-teal: #007575;

/* Secondary accent */
--neova-gold: #c9a227;

/* Tertiary/energy color */
--coral: #e86452;

/* Background base */
--bg-base: #f0f4f4;
```

### Fonts

Default uses Inter from Google Fonts. To change:

```css
--font-heading: 'Your Font', sans-serif;
--font-body: 'Your Font', sans-serif;
```

Update the `@import` at the top of the CSS file to load your fonts.

### Creating New Themes

1. Copy `rise.css` to `my-theme.css`
2. Modify the CSS variables
3. Update the setup cell: `href="my-theme.css"`

---

## Utility Classes

| Class | Effect |
|-------|--------|
| `glass` | Glassmorphism (frosted glass) |
| `mt-4`, `mt-6`, `mt-8` | Margin top |
| `mb-4`, `mb-6` | Margin bottom |
| `gap-4`, `gap-6` | Grid/flex gap |
| `flex` | Display flex |
| `items-center` | Align items center |
| `justify-center` | Justify center |
| `text-center` | Center text |

---

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `Alt+R` | Enter/exit slideshow |
| `Space` | Next fragment/slide |
| `Shift+Space` | Previous |
| `→` `←` `↑` `↓` | Navigate |
| `Esc` | Exit slideshow |
| `F` | Fullscreen |
| `O` | Overview mode |
| `S` | Speaker notes (opens new window) |
| `B` | Blackout screen |
| `.` | Pause presentation |

---

## Troubleshooting

### RISE button not appearing in toolbar

```bash
jupyter nbextension install rise --py --sys-prefix
jupyter nbextension enable rise --py --sys-prefix
```

Then restart Jupyter and refresh the browser.

### Slides look unstyled / CSS not loading

1. Ensure `rise.css` is in the same directory as your notebook
2. Check the path in the setup cell matches your file location
3. Run the setup cell before entering slideshow mode
4. Hard refresh browser: `Ctrl+Shift+R` (Windows/Linux) or `Cmd+Shift+R` (Mac)

### "Notebook version not supported" or RISE doesn't work

You're likely using Notebook 7+ or JupyterLab. Check version:

```bash
jupyter --version | grep notebook
```

If >= 7.0, create a new environment with classic notebook:

```bash
python -m venv rise-env
source rise-env/bin/activate
pip install 'notebook>=6.0,<7.0' rise==5.7.1
```

### Show-code tag not working

- The JavaScript runs once when the setup cell executes
- If you add tags after running setup, re-run the setup cell
- Ensure the tag is exactly `show-code` (case-sensitive)

### Widgets not displaying

```bash
pip install 'ipywidgets>=7.6,<8.0'
jupyter nbextension enable --py widgetsnbextension --sys-prefix
```

Restart Jupyter after enabling.

### Slide backgrounds not applying

The CSS uses `:has()` selectors which require modern browsers:
- Chrome 105+ (Sept 2022)
- Safari 15.4+ (Mar 2022)
- Firefox 121+ (Dec 2023)

If using an older browser, slide backgrounds won't apply but components will still work.

---

## Known Limitations

- **No JupyterLab support**: RISE is built for classic notebook only
- **No Notebook 7 support**: The extension system changed in v7
- **Browser requirement**: CSS `:has()` selector needs modern browsers
- **Widget styling**: ipywidgets use default styling (custom styling planned)
- **No dark mode yet**: Light theme only currently

---

## Examples

See `examples/demo.ipynb` for a complete showcase of all components and features.

To run the example:

```bash
cd examples
jupyter notebook demo.ipynb
# Run all cells, then Alt+R
```

---

## License

MIT
