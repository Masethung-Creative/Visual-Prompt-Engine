# Mode 08 — Reverse Engineer: Image-to-Prompt & Video-to-Prompt (`modes/08-reverse-engineer.md`)

> **Use When:** The user uploads or describes a **reference image or video** and asks *"how was this shot?"*, *"give me the prompt for this"*, or *"analyze this style so I can recreate it."*

## Required Library Reads
* `library/INDEX.md` + matching pillars (`01-shots`, `02-angles`, `03-camera-lens`, `04-composition`, `05-lighting`, `06-color-grading`, `07-motion-video`, `10-styles-mediums`, `12-ui-ux-digital`)
* `rules/prompt-grammar.md`, `adapters/universal.md`

## Execution Workflow
1. **Forensic Visual Deconstruction (8-Slot Reverse Read):** Inspect the reference and map **every visible visual trait back to exact Visual Prompt Engine library terminology**:
   * **Slot 1:** Exact container ratio & shot scale (from the 18-step scale + cut-line).
   * **Slot 2:** Exact lens elevation, pitch°, subject yaw/counter-torsion, roll°, perspective.
   * **Slot 3:** Subject/product anatomy, material micro-textures, color-bound wardrobe/surfaces.
   * **Slot 4:** FG/MG/BG depth planes, grid placement, positive:negative space ratio.
   * **Slot 5:** Key light clock position, contrast ratio (`2:1` vs `8:1` vs `16:1`), negative fill, rim/practicals, Kelvin split.
   * **Slot 6:** Atmosphere, haze, reflections, shadow penumbra edge.
   * **Slot 7:** Estimated focal length (`mm`), spherical vs. anamorphic, T-stop/DoF, bokeh shape, shutter/filter.
   * **Slot 8:** Medium craft (film stock, digital sensor, 3D Octane/Blender, vector, UI system) + color harmony (`60:30:10`) + LUT curve.
   * *(If Video):* Add **Camera Rig Trajectory + Cadence/FPS + Audio Profile**.
2. **Explain the "Concept Behind It" (2–3 crisp bullets):** Tell the user *why* this reference works visually so they learn the technique!
3. **Deliver Reusable Prompts:**
   * **Exact Recreation Prompt** (Universal Natural Language + requested platform syntax)
   * **Swappable Template Prompt** (with `[YOUR SUBJECT / PRODUCT]` placeholders so the user can apply the exact same look to their own project!).
