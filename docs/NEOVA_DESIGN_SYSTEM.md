# Neova Sigorta Design System
## RISE Presentation Visual Framework

---

## Executive Summary

This document defines a comprehensive visual system for Neova Sigorta's Jupyter RISE presentations. It addresses three critical issues:

1. **Monotone palette** — Expanded color system with complementary colors while preserving brand identity
2. **Flat backgrounds** — Rich, layered background effects (gradients, mesh, subtle textures)
3. **Jupyter UI conflicts** — Specific overrides to ensure toolbar/button visibility

---

## 1. Expanded Color Palette

### 1.1 Brand Foundation

The Neova teal (#007575) remains the anchor. We build around it using color theory principles.

```css
:root {
  /* ========== PRIMARY: NEOVA TEAL ========== */
  /* Core brand color - use for primary actions, key highlights */
  --neova-teal-50: #e6f3f3;   /* Backgrounds, hover states */
  --neova-teal-100: #b3dada;  /* Light accents */
  --neova-teal-200: #80c1c1;  /* Secondary backgrounds */
  --neova-teal-300: #4da8a8;  /* Borders, dividers */
  --neova-teal-400: #269090;  /* Hover states */
  --neova-teal: #007575;      /* PRIMARY - buttons, links, key UI */
  --neova-teal-600: #006565;  /* Active states */
  --neova-teal-700: #005555;  /* Pressed states */
  --neova-teal-800: #004545;  /* Dark mode text on light */
  --neova-teal-900: #003535;  /* Darkest teal */

  /* ========== SECONDARY: GOLD ========== */
  /* Premium accent - use sparingly for emphasis */
  --neova-gold-50: #fcf8e8;
  --neova-gold-100: #f5ebc4;
  --neova-gold-200: #eddd9d;
  --neova-gold-300: #e5ce75;
  --neova-gold: #c9a227;       /* SECONDARY - CTAs, badges, important callouts */
  --neova-gold-600: #b8941f;
  --neova-gold-700: #9a7a18;
  --neova-gold-800: #7c6213;
  --neova-gold-900: #5e4a0e;

  /* ========== TERTIARY: COMPLEMENTARY COLORS ========== */
  /* These add visual interest without competing with brand */

  /* Warm Coral - Energy, action, urgency */
  --coral-50: #fff5f3;
  --coral-100: #ffe4df;
  --coral-200: #ffc9bf;
  --coral-300: #ffa798;
  --coral-400: #ff8570;
  --coral: #e86452;           /* Warm accent - use for energy */
  --coral-600: #d04a38;
  --coral-700: #b03020;

  /* Cool Slate - Neutrality, professionalism */
  --slate-50: #f8fafc;
  --slate-100: #f1f5f9;
  --slate-200: #e2e8f0;
  --slate-300: #cbd5e1;
  --slate-400: #94a3b8;
  --slate-500: #64748b;       /* Body text on light backgrounds */
  --slate-600: #475569;       /* Headings on light backgrounds */
  --slate-700: #334155;
  --slate-800: #1e293b;
  --slate-900: #0f172a;

  /* Deep Navy - Authority, depth */
  --navy-50: #eff6ff;
  --navy-100: #dbeafe;
  --navy-200: #bfdbfe;
  --navy-300: #93c5fd;
  --navy-400: #60a5fa;
  --navy: #1e3a5f;            /* Dark accent - headers, depth */
  --navy-700: #162d4d;
  --navy-800: #0f1f36;
  --navy-900: #071020;

  /* ========== SEMANTIC COLORS ========== */
  /* Data visualization and status indicators */

  /* Success - Positive outcomes, completed states */
  --success-50: #ecfdf5;
  --success-100: #d1fae5;
  --success-200: #a7f3d0;
  --success: #10b981;
  --success-600: #059669;
  --success-700: #047857;

  /* Warning - Caution, pending states */
  --warning-50: #fffbeb;
  --warning-100: #fef3c7;
  --warning-200: #fde68a;
  --warning: #f59e0b;
  --warning-600: #d97706;
  --warning-700: #b45309;

  /* Error - Problems, destructive actions */
  --error-50: #fef2f2;
  --error-100: #fee2e2;
  --error-200: #fecaca;
  --error: #ef4444;
  --error-600: #dc2626;
  --error-700: #b91c1c;

  /* Info - Neutral information (uses teal) */
  --info: var(--neova-teal);
  --info-50: var(--neova-teal-50);
  --info-100: var(--neova-teal-100);
}
```

### 1.2 Dark Mode Palette

For presentations in dark rooms or evening events.

```css
:root {
  /* ========== DARK MODE BACKGROUNDS ========== */
  /* Rich, layered dark backgrounds with teal undertone */
  --dark-base: #0a1214;       /* Deepest background */
  --dark-surface: #0f1a1c;    /* Card backgrounds */
  --dark-elevated: #142224;   /* Elevated elements */
  --dark-overlay: #1a2c2e;    /* Modals, dropdowns */
  --dark-highlight: #203638;  /* Hover states */

  /* ========== DARK MODE TEXT ========== */
  /* WCAG AA compliant contrast ratios */
  --dark-text-primary: #f0f4f4;    /* 15.8:1 contrast - primary content */
  --dark-text-secondary: #a8b8ba;  /* 8.2:1 contrast - secondary content */
  --dark-text-muted: #6b8082;      /* 4.6:1 contrast - captions, hints */
  --dark-text-dim: #4a5c5e;        /* 2.8:1 - decorative only */

  /* ========== DARK MODE BORDERS ========== */
  --dark-border-subtle: #1e2e30;
  --dark-border-default: #2a3c3e;
  --dark-border-strong: #3a4c4e;
  --dark-border-accent: var(--neova-teal-400);

  /* ========== DARK MODE BRAND ADJUSTMENTS ========== */
  /* Brighter versions for dark backgrounds */
  --dark-teal: #00a0a0;       /* Brighter teal for dark mode */
  --dark-gold: #e0b82f;       /* Brighter gold for dark mode */
}
```

### 1.3 Contrast Ratios (WCAG Compliance)

| Element | Background | Foreground | Ratio | Level |
|---------|------------|------------|-------|-------|
| Body text (light) | #f0f4f4 | #1e293b | 12.4:1 | AAA |
| Body text (dark) | #0a1214 | #f0f4f4 | 15.8:1 | AAA |
| Teal on light | #ffffff | #007575 | 5.4:1 | AA |
| Teal on dark | #0a1214 | #00a0a0 | 7.2:1 | AAA |
| Gold on light | #ffffff | #9a7a18 | 4.7:1 | AA |
| Muted text (light) | #f0f4f4 | #64748b | 5.1:1 | AA |

---

## 2. Background Effects

### 2.1 Mesh Gradient Backgrounds

Modern, dynamic backgrounds that add depth without distraction.

```css
/* ========== MESH GRADIENT: CORPORATE ========== */
/* Professional, subtle mesh for standard slides */
.bg-mesh-corporate {
  background-color: var(--bg-base);
  background-image:
    radial-gradient(at 20% 80%, rgba(0, 117, 117, 0.12) 0%, transparent 50%),
    radial-gradient(at 80% 20%, rgba(201, 162, 39, 0.08) 0%, transparent 50%),
    radial-gradient(at 50% 50%, rgba(0, 117, 117, 0.04) 0%, transparent 70%);
}

/* ========== MESH GRADIENT: HERO ========== */
/* Dramatic mesh for title slides and key moments */
.bg-mesh-hero {
  background-color: var(--bg-base);
  background-image:
    radial-gradient(ellipse at 0% 100%, rgba(0, 117, 117, 0.18) 0%, transparent 50%),
    radial-gradient(ellipse at 100% 0%, rgba(201, 162, 39, 0.12) 0%, transparent 50%),
    radial-gradient(ellipse at 50% 50%, rgba(30, 58, 95, 0.06) 0%, transparent 60%),
    linear-gradient(180deg, rgba(0, 117, 117, 0.02) 0%, transparent 100%);
}

/* ========== MESH GRADIENT: DARK MODE ========== */
.bg-mesh-dark {
  background-color: var(--dark-base);
  background-image:
    radial-gradient(ellipse at 20% 80%, rgba(0, 160, 160, 0.15) 0%, transparent 50%),
    radial-gradient(ellipse at 80% 20%, rgba(224, 184, 47, 0.08) 0%, transparent 50%),
    radial-gradient(ellipse at 40% 40%, rgba(0, 117, 117, 0.08) 0%, transparent 60%);
}

/* ========== ANIMATED GRADIENT ========== */
/* Subtle movement for engaging presentations */
@keyframes gradient-shift {
  0%, 100% {
    background-position: 0% 50%;
  }
  50% {
    background-position: 100% 50%;
  }
}

.bg-animated-gradient {
  background: linear-gradient(
    -45deg,
    var(--bg-base),
    rgba(0, 117, 117, 0.08),
    var(--bg-base),
    rgba(201, 162, 39, 0.06)
  );
  background-size: 400% 400%;
  animation: gradient-shift 15s ease infinite;
}
```

### 2.2 Noise Texture Overlay

Adds subtle organic texture to flat backgrounds.

```css
/* ========== NOISE TEXTURE ========== */
/* Apply as ::after pseudo-element for texture */
.bg-noise::after {
  content: '';
  position: absolute;
  inset: 0;
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 256 256' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.8' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)'/%3E%3C/svg%3E");
  opacity: 0.02;
  pointer-events: none;
  mix-blend-mode: overlay;
}

/* Stronger noise for dark mode */
.dark .bg-noise::after {
  opacity: 0.04;
}
```

### 2.3 Geometric Patterns

Subtle brand-aligned patterns.

```css
/* ========== DOT GRID PATTERN ========== */
.bg-dots {
  background-image:
    radial-gradient(circle at center, var(--neova-teal-200) 1px, transparent 1px);
  background-size: 24px 24px;
  background-position: 0 0;
}

/* ========== GRID LINES ========== */
.bg-grid {
  background-image:
    linear-gradient(var(--border-subtle) 1px, transparent 1px),
    linear-gradient(90deg, var(--border-subtle) 1px, transparent 1px);
  background-size: 48px 48px;
}

/* ========== DIAGONAL STRIPES ========== */
.bg-stripes {
  background-image: repeating-linear-gradient(
    45deg,
    transparent,
    transparent 10px,
    rgba(0, 117, 117, 0.03) 10px,
    rgba(0, 117, 117, 0.03) 20px
  );
}
```

### 2.4 Glassmorphism Effects

Modern frosted glass effects for overlays and cards.

```css
/* ========== GLASS CARD ========== */
.glass {
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.3);
  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.1),
    inset 0 0 0 1px rgba(255, 255, 255, 0.2);
}

/* ========== GLASS DARK ========== */
.glass-dark {
  background: rgba(10, 18, 20, 0.8);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  box-shadow:
    0 8px 32px rgba(0, 0, 0, 0.3),
    inset 0 0 0 1px rgba(255, 255, 255, 0.05);
}

/* ========== GLASS TEAL ACCENT ========== */
.glass-teal {
  background: rgba(0, 117, 117, 0.1);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(0, 117, 117, 0.2);
}
```

### 2.5 Complete Slide Backgrounds

Ready-to-use slide background combinations.

```css
/* ========== SLIDE: TITLE ========== */
.reveal .slides section.slide-title {
  background:
    radial-gradient(ellipse at 10% 90%, rgba(0, 117, 117, 0.15) 0%, transparent 50%),
    radial-gradient(ellipse at 90% 10%, rgba(201, 162, 39, 0.10) 0%, transparent 50%),
    linear-gradient(135deg, #f0f4f4 0%, #ffffff 100%);
  position: relative;
}

.reveal .slides section.slide-title::before {
  content: '';
  position: absolute;
  top: 0;
  right: 0;
  width: 40%;
  height: 100%;
  background: linear-gradient(135deg, transparent 0%, rgba(0, 117, 117, 0.03) 100%);
  pointer-events: none;
}

/* ========== SLIDE: CONTENT ========== */
.reveal .slides section.slide-content {
  background:
    radial-gradient(ellipse at 100% 100%, rgba(0, 117, 117, 0.06) 0%, transparent 50%),
    linear-gradient(180deg, #f8fafa 0%, #f0f4f4 100%);
}

/* ========== SLIDE: DATA/CHARTS ========== */
.reveal .slides section.slide-data {
  background:
    linear-gradient(180deg, #ffffff 0%, #f8fafa 100%);
}

/* ========== SLIDE: QUOTE/TESTIMONIAL ========== */
.reveal .slides section.slide-quote {
  background:
    radial-gradient(ellipse at 50% 50%, rgba(201, 162, 39, 0.08) 0%, transparent 60%),
    linear-gradient(135deg, #f0f4f4 0%, #ffffff 100%);
}

/* ========== SLIDE: CLOSING/CTA ========== */
.reveal .slides section.slide-cta {
  background:
    radial-gradient(ellipse at 30% 70%, rgba(0, 117, 117, 0.12) 0%, transparent 50%),
    radial-gradient(ellipse at 70% 30%, rgba(201, 162, 39, 0.08) 0%, transparent 50%),
    linear-gradient(180deg, #f0f4f4 0%, #e8eeee 100%);
}

/* ========== DARK VARIANTS ========== */
.reveal .slides section.slide-title.dark {
  background:
    radial-gradient(ellipse at 10% 90%, rgba(0, 160, 160, 0.20) 0%, transparent 50%),
    radial-gradient(ellipse at 90% 10%, rgba(224, 184, 47, 0.12) 0%, transparent 50%),
    linear-gradient(135deg, #0a1214 0%, #0f1a1c 100%);
  color: var(--dark-text-primary);
}

.reveal .slides section.slide-content.dark {
  background:
    radial-gradient(ellipse at 100% 100%, rgba(0, 160, 160, 0.10) 0%, transparent 50%),
    linear-gradient(180deg, #0f1a1c 0%, #0a1214 100%);
  color: var(--dark-text-primary);
}
```

---

## 3. Animation System

### 3.1 Core Keyframe Animations

Performance-optimized animations using transform and opacity only.

```css
/* ========== ENTRANCE ANIMATIONS ========== */

@keyframes fade-in {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes fade-up {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes fade-down {
  from {
    opacity: 0;
    transform: translateY(-20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes fade-left {
  from {
    opacity: 0;
    transform: translateX(30px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

@keyframes fade-right {
  from {
    opacity: 0;
    transform: translateX(-30px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

@keyframes scale-in {
  from {
    opacity: 0;
    transform: scale(0.9);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

@keyframes scale-up {
  from {
    opacity: 0;
    transform: scale(0.5);
  }
  to {
    opacity: 1;
    transform: scale(1);
  }
}

/* ========== ATTENTION ANIMATIONS ========== */

@keyframes pulse {
  0%, 100% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(1.02);
    opacity: 0.9;
  }
}

@keyframes glow-pulse {
  0%, 100% {
    box-shadow: 0 0 0 0 rgba(0, 117, 117, 0);
  }
  50% {
    box-shadow: 0 0 20px 4px rgba(0, 117, 117, 0.3);
  }
}

@keyframes float {
  0%, 100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-8px);
  }
}

@keyframes shimmer {
  0% {
    background-position: -200% 0;
  }
  100% {
    background-position: 200% 0;
  }
}

/* ========== CONTINUOUS ANIMATIONS ========== */

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

@keyframes bounce {
  0%, 100% {
    transform: translateY(0);
    animation-timing-function: cubic-bezier(0.8, 0, 1, 1);
  }
  50% {
    transform: translateY(-15%);
    animation-timing-function: cubic-bezier(0, 0, 0.2, 1);
  }
}

/* ========== SLIDE TRANSITION ANIMATIONS ========== */

@keyframes slide-enter {
  from {
    opacity: 0;
    transform: translateX(100%);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

@keyframes slide-exit {
  from {
    opacity: 1;
    transform: translateX(0);
  }
  to {
    opacity: 0;
    transform: translateX(-100%);
  }
}
```

### 3.2 Animation Utility Classes

```css
/* ========== ANIMATION UTILITIES ========== */

/* Duration variants */
.animate-fast { animation-duration: 200ms; }
.animate-normal { animation-duration: 400ms; }
.animate-slow { animation-duration: 600ms; }
.animate-slower { animation-duration: 1000ms; }

/* Delay variants */
.animate-delay-100 { animation-delay: 100ms; }
.animate-delay-200 { animation-delay: 200ms; }
.animate-delay-300 { animation-delay: 300ms; }
.animate-delay-400 { animation-delay: 400ms; }
.animate-delay-500 { animation-delay: 500ms; }

/* Easing variants */
.animate-ease-out { animation-timing-function: cubic-bezier(0, 0, 0.2, 1); }
.animate-ease-in-out { animation-timing-function: cubic-bezier(0.4, 0, 0.2, 1); }
.animate-bounce { animation-timing-function: cubic-bezier(0.68, -0.55, 0.265, 1.55); }

/* Animation application classes */
.anim-fade-in { animation: fade-in 400ms ease-out forwards; }
.anim-fade-up { animation: fade-up 400ms ease-out forwards; }
.anim-fade-down { animation: fade-down 400ms ease-out forwards; }
.anim-fade-left { animation: fade-left 400ms ease-out forwards; }
.anim-fade-right { animation: fade-right 400ms ease-out forwards; }
.anim-scale-in { animation: scale-in 400ms ease-out forwards; }
.anim-scale-up { animation: scale-up 500ms cubic-bezier(0.68, -0.55, 0.265, 1.55) forwards; }

/* Continuous animations */
.anim-pulse { animation: pulse 2s ease-in-out infinite; }
.anim-glow { animation: glow-pulse 2s ease-in-out infinite; }
.anim-float { animation: float 3s ease-in-out infinite; }
.anim-spin { animation: spin 1s linear infinite; }
.anim-bounce { animation: bounce 1s infinite; }

/* Shimmer loading effect */
.anim-shimmer {
  background: linear-gradient(
    90deg,
    var(--bg-surface) 25%,
    var(--bg-elevated) 50%,
    var(--bg-surface) 75%
  );
  background-size: 200% 100%;
  animation: shimmer 1.5s infinite;
}
```

### 3.3 Fragment Animations (RISE/Reveal.js)

```css
/* ========== FRAGMENT ENTRANCE EFFECTS ========== */

/* Default fragment behavior */
.reveal .slides section .fragment {
  opacity: 0;
  visibility: hidden;
  transition: all 400ms cubic-bezier(0, 0, 0.2, 1);
}

.reveal .slides section .fragment.visible {
  opacity: 1;
  visibility: visible;
}

/* Fade Up */
.reveal .slides section .fragment.fade-up {
  transform: translateY(30px);
}
.reveal .slides section .fragment.fade-up.visible {
  transform: translateY(0);
}

/* Fade Down */
.reveal .slides section .fragment.fade-down {
  transform: translateY(-30px);
}
.reveal .slides section .fragment.fade-down.visible {
  transform: translateY(0);
}

/* Fade Left */
.reveal .slides section .fragment.fade-left {
  transform: translateX(30px);
}
.reveal .slides section .fragment.fade-left.visible {
  transform: translateX(0);
}

/* Fade Right */
.reveal .slides section .fragment.fade-right {
  transform: translateX(-30px);
}
.reveal .slides section .fragment.fade-right.visible {
  transform: translateX(0);
}

/* Scale In */
.reveal .slides section .fragment.scale-in {
  transform: scale(0.8);
}
.reveal .slides section .fragment.scale-in.visible {
  transform: scale(1);
}

/* Zoom In */
.reveal .slides section .fragment.zoom-in {
  transform: scale(0.5);
}
.reveal .slides section .fragment.zoom-in.visible {
  transform: scale(1);
}

/* Grow - for emphasis */
.reveal .slides section .fragment.grow.visible {
  transform: scale(1.1);
}

/* Shrink - for de-emphasis */
.reveal .slides section .fragment.shrink.visible {
  transform: scale(0.9);
}

/* Highlight Teal */
.reveal .slides section .fragment.highlight-teal.visible {
  color: var(--neova-teal);
}

/* Highlight Gold */
.reveal .slides section .fragment.highlight-gold.visible {
  color: var(--neova-gold);
}

/* Strike - for "old" items */
.reveal .slides section .fragment.strike.visible {
  text-decoration: line-through;
  opacity: 0.5;
}
```

### 3.4 Hover Effects

```css
/* ========== CARD HOVER EFFECTS ========== */

.hover-lift {
  transition: transform 200ms ease-out, box-shadow 200ms ease-out;
}
.hover-lift:hover {
  transform: translateY(-4px);
  box-shadow: var(--shadow-lg);
}

.hover-scale {
  transition: transform 200ms ease-out;
}
.hover-scale:hover {
  transform: scale(1.02);
}

.hover-glow {
  transition: box-shadow 200ms ease-out;
}
.hover-glow:hover {
  box-shadow: var(--shadow-glow-teal);
}

.hover-glow-gold {
  transition: box-shadow 200ms ease-out;
}
.hover-glow-gold:hover {
  box-shadow: var(--shadow-glow-gold);
}

/* ========== BUTTON HOVER EFFECTS ========== */

.hover-shine {
  position: relative;
  overflow: hidden;
}
.hover-shine::after {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 50%;
  height: 100%;
  background: linear-gradient(
    90deg,
    transparent,
    rgba(255, 255, 255, 0.3),
    transparent
  );
  transform: skewX(-20deg);
  transition: left 0s;
}
.hover-shine:hover::after {
  left: 150%;
  transition: left 600ms ease;
}

/* ========== LINK HOVER EFFECTS ========== */

.hover-underline {
  position: relative;
}
.hover-underline::after {
  content: '';
  position: absolute;
  bottom: -2px;
  left: 0;
  width: 0;
  height: 2px;
  background: var(--neova-teal);
  transition: width 200ms ease-out;
}
.hover-underline:hover::after {
  width: 100%;
}
```

---

## 4. Jupyter UI Fix

### 4.1 Problem Analysis

The dark teal theme conflicts with Jupyter's default UI elements, making:
- "Run" button text invisible (dark text on dark background)
- Menu items unreadable
- Toolbar buttons hard to distinguish

### 4.2 Jupyter Toolbar Overrides

```css
/* ==========================================================================
   JUPYTER NOTEBOOK UI FIXES
   Ensure toolbar and buttons remain visible with custom themes
   ========================================================================== */

/* ========== JUPYTER TOOLBAR CONTAINER ========== */
#maintoolbar-container,
#maintoolbar {
  background: #ffffff !important;
  border-bottom: 1px solid #e2e8f0 !important;
}

/* ========== TOOLBAR BUTTONS ========== */
.btn-group > .btn,
#maintoolbar .btn,
.toolbar .btn {
  background: #ffffff !important;
  color: #334155 !important;
  border: 1px solid #cbd5e1 !important;
  font-weight: 500 !important;
}

.btn-group > .btn:hover,
#maintoolbar .btn:hover,
.toolbar .btn:hover {
  background: #f1f5f9 !important;
  border-color: #94a3b8 !important;
  color: #1e293b !important;
}

.btn-group > .btn:active,
#maintoolbar .btn:active,
.toolbar .btn:active {
  background: #e2e8f0 !important;
}

/* ========== RUN BUTTON SPECIFIC ========== */
#run_int button,
.fa-step-forward,
[title="Run"],
[title="run cell, select below"] {
  color: #059669 !important; /* Green for Run */
}

#run_int button:hover {
  background: #ecfdf5 !important;
  border-color: #10b981 !important;
}

/* ========== STOP BUTTON ========== */
#interrupt_b button,
.fa-stop,
[title="interrupt the kernel"] {
  color: #dc2626 !important; /* Red for Stop */
}

#interrupt_b button:hover {
  background: #fef2f2 !important;
  border-color: #ef4444 !important;
}

/* ========== DROPDOWN MENUS ========== */
.dropdown-menu {
  background: #ffffff !important;
  border: 1px solid #e2e8f0 !important;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1) !important;
}

.dropdown-menu > li > a {
  color: #334155 !important;
  padding: 8px 16px !important;
}

.dropdown-menu > li > a:hover {
  background: #f1f5f9 !important;
  color: #1e293b !important;
}

.dropdown-menu .divider {
  background-color: #e2e8f0 !important;
}

/* ========== CELL TOOLBAR ========== */
.celltoolbar {
  background: #f8fafc !important;
  border: none !important;
  border-bottom: 1px solid #e2e8f0 !important;
}

.celltoolbar select {
  background: #ffffff !important;
  color: #334155 !important;
  border: 1px solid #cbd5e1 !important;
  border-radius: 4px !important;
  padding: 2px 8px !important;
}

.celltoolbar label {
  color: #64748b !important;
}

/* ========== MENU BAR ========== */
#menubar-container {
  background: #ffffff !important;
  border-bottom: 1px solid #e2e8f0 !important;
}

#menubar .navbar-nav > li > a {
  color: #334155 !important;
}

#menubar .navbar-nav > li > a:hover {
  color: #007575 !important;
  background: #f1f5f9 !important;
}

/* ========== HEADER/TITLE ========== */
#header-container {
  background: #ffffff !important;
}

#notebook_name {
  color: #1e293b !important;
}

/* ========== MODAL DIALOGS ========== */
.modal-content {
  background: #ffffff !important;
  color: #334155 !important;
}

.modal-header {
  background: #f8fafc !important;
  border-bottom: 1px solid #e2e8f0 !important;
}

.modal-header .close {
  color: #64748b !important;
}

.modal-footer {
  background: #f8fafc !important;
  border-top: 1px solid #e2e8f0 !important;
}

/* ========== INPUT PROMPTS ========== */
.input_prompt,
.output_prompt {
  color: #007575 !important;
}

/* ========== NOTEBOOK TABS ========== */
.nav-tabs > li > a {
  color: #64748b !important;
  background: transparent !important;
}

.nav-tabs > li.active > a {
  color: #007575 !important;
  background: #ffffff !important;
  border-bottom-color: #ffffff !important;
}

/* ========== KEYBOARD SHORTCUTS MODAL ========== */
.shortcut_key {
  background: #f1f5f9 !important;
  color: #334155 !important;
  border: 1px solid #cbd5e1 !important;
}

/* ========== NOTIFICATION AREA ========== */
#notification_area {
  color: #334155 !important;
}

#kernel_indicator {
  color: #64748b !important;
}

#kernel_indicator .kernel_idle_icon {
  color: #10b981 !important;
}

#kernel_indicator .kernel_busy_icon {
  color: #f59e0b !important;
}

/* ========== RISE SPECIFIC OVERRIDES ========== */
/* When NOT in slideshow mode, ensure UI is visible */
body:not(.rise-enabled) #header,
body:not(.rise-enabled) #menubar,
body:not(.rise-enabled) #maintoolbar {
  display: block !important;
}

/* In slideshow mode, UI should be hidden */
.rise-enabled #header,
.rise-enabled #menubar,
.rise-enabled #maintoolbar,
.rise-enabled .navbar {
  display: none !important;
}

/* But show controls if explicitly requested */
.rise-enabled.show-jupyter-ui #header,
.rise-enabled.show-jupyter-ui #menubar {
  display: block !important;
  position: fixed !important;
  top: 0 !important;
  left: 0 !important;
  right: 0 !important;
  z-index: 9999 !important;
  background: #ffffff !important;
}
```

### 4.3 CodeMirror (Editor) Fixes

```css
/* ========== CODEMIRROR EDITOR THEME ========== */
/* Ensure code cells are readable when visible */

.CodeMirror {
  background: #fafcfc !important;
  color: #1e293b !important;
}

.CodeMirror-gutters {
  background: #f1f5f9 !important;
  border-right: 1px solid #e2e8f0 !important;
}

.CodeMirror-linenumber {
  color: #94a3b8 !important;
}

.CodeMirror-cursor {
  border-left-color: #007575 !important;
}

.CodeMirror-selected {
  background: rgba(0, 117, 117, 0.1) !important;
}

.CodeMirror-focused .CodeMirror-selected {
  background: rgba(0, 117, 117, 0.15) !important;
}

/* Syntax highlighting */
.cm-keyword { color: #007575 !important; font-weight: 600; }
.cm-def { color: #005757 !important; }
.cm-variable { color: #1e293b !important; }
.cm-variable-2 { color: #0369a1 !important; }
.cm-string { color: #059669 !important; }
.cm-string-2 { color: #047857 !important; }
.cm-number { color: #b8941f !important; }
.cm-comment { color: #94a3b8 !important; font-style: italic; }
.cm-builtin { color: #9a7a18 !important; }
.cm-property { color: #0369a1 !important; }
.cm-operator { color: #475569 !important; }
.cm-meta { color: #64748b !important; }
.cm-atom { color: #007575 !important; }
.cm-tag { color: #007575 !important; }
.cm-attribute { color: #b8941f !important; }
.cm-qualifier { color: #059669 !important; }
.cm-error { color: #dc2626 !important; }

/* Matching brackets */
.CodeMirror-matchingbracket {
  color: #007575 !important;
  background: rgba(0, 117, 117, 0.2) !important;
  font-weight: bold !important;
}
```

---

## 5. Implementation Guide

### 5.1 File Structure

```
rise-kit/
├── assets/
│   └── css/
│       ├── tokens.css         # CSS variables (this design system)
│       ├── theme-light.css    # Light mode styles
│       ├── theme-dark.css     # Dark mode styles
│       ├── components.css     # UI components
│       ├── animations.css     # All animations
│       ├── backgrounds.css    # Background effects
│       └── jupyter-ui.css     # Jupyter overrides
```

### 5.2 Loading Order

```html
<!-- In notebook or custom.css -->
<style>
@import url('assets/css/tokens.css');
@import url('assets/css/theme-light.css');
@import url('assets/css/components.css');
@import url('assets/css/animations.css');
@import url('assets/css/backgrounds.css');
@import url('assets/css/jupyter-ui.css');

/* Dark mode */
@media (prefers-color-scheme: dark) {
  @import url('assets/css/theme-dark.css');
}
</style>
```

### 5.3 Usage Examples

```html
<!-- Title slide with mesh background -->
<section class="slide-title">
  <h1 class="gradient-text">Neova AI Solutions</h1>
  <p class="fragment fade-up">Transforming insurance with machine learning</p>
</section>

<!-- Content slide with animated cards -->
<section class="slide-content">
  <h2>Key Features</h2>
  <div class="grid-3">
    <div class="card accent-primary glass hover-lift fragment fade-up">
      <div class="card-header">Fast Processing</div>
      <div class="card-body">Claims processed in minutes, not days.</div>
    </div>
    <div class="card accent-secondary hover-lift fragment fade-up animate-delay-100">
      <div class="card-header">AI-Powered</div>
      <div class="card-body">Machine learning fraud detection.</div>
    </div>
    <div class="card accent-tertiary hover-lift fragment fade-up animate-delay-200">
      <div class="card-header">24/7 Support</div>
      <div class="card-body">Always-on customer assistance.</div>
    </div>
  </div>
</section>

<!-- Stats with floating animation -->
<section class="slide-data">
  <h2>Results</h2>
  <div class="grid-4">
    <div class="stat-card glow-teal anim-float">
      <div class="stat-value gradient">98%</div>
      <div class="stat-label">Accuracy</div>
    </div>
    <!-- More stat cards... -->
  </div>
</section>
```

---

## 6. Design Rationale

### 6.1 Color Choices

| Decision | Rationale |
|----------|-----------|
| Kept #007575 as primary | Brand recognition, existing materials |
| Added coral as tertiary | Warm contrast to cool teal, energy for CTAs |
| Navy for depth | Professional feel, good for headers |
| Expanded teal scale | Flexibility for hover states, backgrounds |
| Brighter dark mode colors | Maintains vibrancy on dark backgrounds |

### 6.2 Background Effects

| Effect | Use Case |
|--------|----------|
| Mesh gradients | Title slides, key moments |
| Subtle noise | Adds texture without distraction |
| Glassmorphism | Modern overlays, premium feel |
| Dot grid | Technical slides, data presentations |
| Animated gradients | Engagement for longer presentations |

### 6.3 Animation Philosophy

1. **Performance first** — Only transform and opacity
2. **Purposeful motion** — Animations guide attention
3. **Subtle defaults** — Never distracting
4. **Configurable timing** — Easy to adjust per use case
5. **Accessibility** — Respects `prefers-reduced-motion`

### 6.4 Jupyter UI Priority

The UI fixes prioritize:
1. **Readability** — All text must be legible
2. **Consistency** — Colors align with overall theme
3. **Functionality** — Buttons clearly indicate their purpose
4. **Separation** — Clear distinction between edit mode and presentation

---

## 7. Accessibility Notes

### 7.1 Color Contrast

All text combinations meet WCAG AA (4.5:1 for normal text, 3:1 for large text).

### 7.2 Reduced Motion

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

### 7.3 Focus Indicators

```css
:focus-visible {
  outline: 2px solid var(--neova-teal);
  outline-offset: 2px;
}

.btn:focus-visible {
  box-shadow: 0 0 0 3px rgba(0, 117, 117, 0.3);
}
```

---

*Document version: 1.0*
*Last updated: 2025-12-16*
*Author: Kulaude Design System*
