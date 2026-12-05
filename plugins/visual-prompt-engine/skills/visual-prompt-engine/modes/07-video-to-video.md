# Mode 07 — Video-to-Video / Recam / Restyle (`modes/07-video-to-video.md`)

> **Use When:** Transforming an **existing video clip**—**Style Transfer / Restyle**, **Camera Re-Framing (Recam)**, **Relighting Video**, or **Motion Transfer** (driving a new character/product using source clip motion).

## Required Library Reads
* `library/10-styles-mediums/visual-mediums-styles.md`
* `library/05-lighting/quality-volumetrics-relight.md`
* `library/06-color-grading/color-sensor-film-lut.md`

## Execution Workflow
1. **Lock Temporal Motion Preservation:** Explicitly lock timing, pose choreography, and frame-to-frame rhythm from the source clip (`"preserving exact subject motion, timing, and camera blocking from the source video"`).
2. **Define the Single Transformation Axis:**
   * *Restyle:* Swap live-action → stylized 3D / theatrical anime / stop-motion clay / Kodak Double-X monochrome while locking edge contours.
   * *Video Relight:* Keep actor/action identical; replace flat office daylight with `8:1` cyan-amber nocturnal neon or golden hour.
   * *Motion Transfer:* Bind a new Character Lock String (`library/15-consistency-continuity/locks-and-controlnet.md`) onto the source movement.
3. **Anti-Flicker Stability Clause:** Explicitly request `"consistent temporal surface texture, stable lighting, zero frame-to-frame color flicker or style popping"`.
4. **Output:** Paste-ready **V2V Transformation Prompt + Recommended Denoise / Reference Strength**.
