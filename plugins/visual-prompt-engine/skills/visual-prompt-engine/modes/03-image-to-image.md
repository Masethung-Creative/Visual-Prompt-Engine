# Mode 03 — Image-to-Image / Edit / Relight (`modes/03-image-to-image.md`)

> **Use When:** Modifying an existing image—**Inpainting**, **Outpainting / Aspect Expansion**, **AI Relighting (IC-Light)**, **Product Placement**, **Wardrobe/Background Swap**, or **Style Transfer**.

## Required Library Reads
* `library/05-lighting/quality-volumetrics-relight.md` (for relighting)
* `library/15-consistency-continuity/locks-and-controlnet.md` (for ControlNet / denoise calibration)
* `adapters/platform-adapters.md`

## Execution Workflow
1. **Classify Edit Type:** Polish (`denoise 0.15–0.30`), Relight (`IC-Light` / lighting rewrite), Swap/Inpaint (localized mask), Outpaint (canvas expansion), or Re-Angle/Restyle (`denoise 0.55–0.75`).
2. **Split Prompt into Two Explicit Contracts:**
   * **IMMUTABLE LOCK (What Must NOT Change):** Exact subject identity, pose, product shape/logo, typography, and camera angle to preserve.
   * **TARGET DELTA (What Changes):** Precise physical description of the new light direction/Kelvin, new background material, new contact shadows, and edge bounce matching the new environment.
3. **Contact-Shadow & Spill Physics Check:** Whenever moving an object or changing lighting, explicitly specify **ground contact shadow direction/softness** and **colored edge rim bounce** so the edit never looks pasted on!
4. **Output:** Deliver a paste-ready Edit Prompt (works for Flux Kontext / GPT-Image / Imagen Edit / Gemini) + optional ComfyUI/SD denoise & ControlNet stack.
