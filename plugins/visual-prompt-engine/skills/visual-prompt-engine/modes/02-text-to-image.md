# Mode 02 — Text-to-Image (`modes/02-text-to-image.md`)

> **Use When:** Generating a brand-new still image from text (cinema still, product packshot, editorial portrait, UI/UX hero, 3D icon, illustration, poster).

## Required Library Reads
* Always: `rules/optical-translation-dict.md`, `rules/compatibility.md`, `rules/prompt-grammar.md`, `adapters/universal.md`
* Selective Pillars (Progressive Disclosure): Load ONLY the pillars matching the brief (`01-shots`, `02-angles`, `03-camera-lens`, `04-composition`, `05-lighting`, `06-color-grading`, `09-art-direction`, `10-styles-mediums`, `11-typography-graphics`, `12-ui-ux-digital`, `13-ad-domains`).

## Execution Workflow
1. **Parse Brief & Infer Defaults:** Subject, medium, emotional/commercial intent, format/aspect ratio, platform.
2. **Translate Intent → Measurable Telemetry:** Replace mood adjectives with concrete values from `rules/optical-translation-dict.md`.
3. **Lock the 8-Slot Matrix:**
   * `1. Container & Framing` • `2. Camera Geometry` • `3. Subject & Material` • `4. Z-Depth & Negative Space` • `5. Lighting` • `6. Atmosphere` • `7. Optics / Medium Craft` • `8. Capture, Grade & Palette`.
4. **Run Conflict Check (`rules/compatibility.md`):** Eliminate optical, tonal, geometric, cut-line, and UI copy-zone clashes.
5. **Assemble in 5-Zone Token-Decay Order:** Deliver **Telemetry Table + Universal Prompt** (plus requested platform adapters from `adapters/platform-adapters.md` + 2–3 one-line slot-swap Variations).
