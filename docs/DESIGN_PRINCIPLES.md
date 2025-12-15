# rise-kit Design Principles

Visual narrative framework for technical Python/ML presentations.

---

## 1. Visual Narrative Arc

A presentation is a journey, not a document. The visual treatment should evolve to match the cognitive and emotional stages.

### The Five-Act Structure

| Act | Slides | Visual Treatment | Goal | Components |
|-----|--------|------------------|------|------------|
| **HOOK** | 1-2 | High contrast, bold typography, minimal elements | Grab attention | Title slide, provocative stat |
| **CONTEXT** | 3-5 | Calmer, more informational, introduce color palette | Set the stage | Problem cards, context callouts |
| **JOURNEY** | 6-N | Rich, varied, full component library | Walk through content | Code, visualizations, widgets |
| **SYNTHESIS** | N+1 to N+3 | Consolidating, comparative | Connect the dots | Comparison cards, summary grids |
| **RESOLUTION** | Final 1-2 | Return to simplicity | Drive home takeaway | Big statement, call to action |

**Key insight**: Early slides should feel sparse and dramatic. Middle slides can be dense. Final slides return to purposeful emptiness.

---

## 2. Emphasis Hierarchy

### Component Weight Scale

| Weight | Component | Use When |
|--------|-----------|----------|
| 5 | Hero stat / Big number | Single most important takeaway |
| 4 | Highlighted callout | Key insight that must be remembered |
| 3 | Card | Grouped information deserving attention |
| 2 | Plain content | Supporting detail, explanatory text |
| 1 | Subtle caption | Attribution, footnotes |

### The Squint Test

Squint at your slide. The most important element should still be identifiable. If everything looks the same, you have a hierarchy problem.

---

## 3. Code Presentation

Code slides feel jarring because they break visual rhythm. Goal: integration, not separation.

### The Code Sandwich Pattern

```
[SETUP SLIDE]     -> Explain what the code will do
[CODE SLIDE]      -> Show the code
[EXPLANATION]     -> Annotate or break down what happened
```

### Code Visual Treatment

- **Background**: Darker than content slides (creates "mode shift")
- **Font size**: Minimum 18px, ideally 20-24px
- **Line limit**: Never more than 15 lines per slide
- **Progressive reveal**: Show code in fragments, not all at once

---

## 4. Data Visualization Framing

Every visualization needs three elements:

```
+------------------------------------------+
| HEADLINE: Insight, not description       |
| "Northern region grew 3x faster"         |
+------------------------------------------+
|                                          |
|         [VISUALIZATION]                  |
|         60-70% of slide area             |
|                                          |
+------------------------------------------+
| TAKEAWAY: What to conclude               |
+------------------------------------------+
```

### Headlines: Insight, Not Description

- BAD: "Monthly Revenue by Region"
- GOOD: "Northern region grew 3x faster than all others combined"

---

## 5. Content Type Transitions

| From | To | Strategy |
|------|-----|----------|
| Text | Code | Setup slide explaining what code will do |
| Code | Output | Keep code visible (half-slide) while showing output |
| Output | Explanation | Annotate output or callout key parts |
| Explanation | Visualization | Pose question that viz answers |

### Pacing Rhythm

```
Dense -> Sparse -> Dense -> Sparse -> Dense -> Sparse
(info)   (rest)   (info)   (rest)    (info)   (close)
```

After every 3-4 information-heavy slides, include a "breathing" slide.

---

## 6. Visual Anchors

### Color Coding by Content Type

| Content Type | Color |
|--------------|-------|
| Conceptual/Theory | Blue tones |
| Practical/Code | Dark grays |
| Results/Output | Green tones |
| Warnings/Gotchas | Orange/amber |
| Interactive | Brand accent |

---

## Component Usage Quick Reference

| Component | Best For | Avoid When |
|-----------|----------|------------|
| `card` | Grouped info, feature lists | Single sentences, code |
| `callout-info` | Tips, helpful context | Critical warnings |
| `callout-warning` | Gotchas, mistakes | Positive outcomes |
| `stat-card` | Single impressive number | Multiple metrics |
| `code-block` | Executable code | Pseudocode |
| `quote` | Expert opinions | Your own statements |

### Density Guidelines

| Slide Type | Max Components |
|------------|----------------|
| Title | 1-2 |
| Content | 2-3 |
| Comparison | 2-4 |
| Summary | 3-5 |
| Interactive | 1-2 |

---

## Anti-Patterns

1. **Wall of Bullets**: More than 4 bullet points? Split the slide.
2. **Floating Charts**: Visualizations without headlines/takeaways
3. **Code Dump**: More than 15 lines of code on one slide
4. **Monotone Density**: Every slide looks the same
5. **Decorative Components**: Using cards for visual flair, not meaning

---

## Quick Reference Card

```
START:       Sparse, bold visual
TOPIC INTRO: Context cards, callouts
CODE:        Dark background, setup before, explain after
DATA:        Headline with insight, chart, takeaway
KEY INSIGHT: Callout component, high visual weight
DEMO:        Clear focus, minimal surroundings
SECTION:     Bridge slide, mental reset
SUMMARY:     Grid of key points
END:         Sparse, bold closer
```

---

*Created: 2025-12-15*
*Based on research from: PitchWorx, BrightCarbon, MIT CommLab, NN/g, reveal.js*
