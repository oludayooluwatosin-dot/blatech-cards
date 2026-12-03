# Careers series generator

HTML templates rendered with Playwright and Google Chrome to 1080x1350 PNGs (and a combined PDF for carousels).

- build.py: the 8-slide carousel template (2026-12-03, "39% of your core skills"). It holds the shared CSS and footer (personal O.O. monogram, or the Blatech logo on a white chip).
- formats.py: samples of the other five formats (stat card, one-page explainer, comparison table, checklist, myth vs evidence).
- palettes.py: the six approved palettes, with a contrast check.

LOGO in build.py points at a local path. In a cloud run, set it to the repo file assets/ (Blatech logo PNG) instead.
Fonts: Inter / Inter Display (apt or pip fonts; fallback sans-serif).
