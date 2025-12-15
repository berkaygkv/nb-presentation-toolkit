# State

## Focus
Neova Sigorta branded presentation kit — light mode, code hidden, outputs/widgets visible.

## Threads
| Thread | Status | Notes |
|--------|--------|-------|
| Brand theming | done | Neova teal + gold palette, light mode |
| Code hiding | done | Code inputs hidden, show-code class for exceptions |
| Testing | next | Need live RISE testing to validate appearance |

## Last Session
2025-12-16
- Rebranded entire theme from tech-flashy to Neova Sigorta corporate
- Switched from dark mode to light mode (light gray-teal backgrounds, dark text)
- Added CSS to hide code blocks by default, keeping only outputs/widgets
- Added `.show-code` escape hatch for cells that need visible code

## Next
1. **Test in RISE slideshow** — verify light mode renders correctly
2. **Test widget visibility** — confirm ipywidgets display properly without code
3. **Gather feedback** on new Neova palette

## Known Issues
- None — awaiting live testing

## Parking Lot
| Item | Context |
|------|---------|
| jupyterlab-rise migration | Future path for modern Jupyter stack |
| Widget styling | CSS for ipywidgets specifics |
