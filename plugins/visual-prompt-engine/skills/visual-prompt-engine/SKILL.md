---
name: visual-prompt-engine
description: Universal, taxonomy-driven Visual Prompt Engine for cinema, conceptual art direction, commercial advertising, UI/UX digital design, 3D/CGI, illustration, and AI video across all generative models (Imagen, Veo, Flux, Sora, Kling, Midjourney, Runway, GPT-Image, Ideogram, SDXL/ComfyUI). Supports 10 dedicated modes (Problem-to-Concept with 360° Art Direction Rationale, Text-to-Image, Image-to-Image/Relight, Text-to-Video, Image-to-Video, Start-to-End Frame, Video-to-Video, Image/Video-to-Prompt Reverse Engineering, Prompt Optimizer, and Multi-Shot Storyboarding) powered by 15 Concept-First library pillars, 12 named visual rhetoric techniques, an 8-slot syntax matrix, a 35-entry Emotion/Intent/Art-Direction dictionary, conflict checks, and continuity locks. Use this whenever a user asks for an AI image/video prompt, art direction concept, 360 campaign system, creative/UI-UX visual concept, product/ad visual, storyboard, image-to-prompt breakdown, prompt optimization, or wants to study visual/cinematographic/art-direction terminology.
---

# Visual Prompt Engine

Transform any visual idea, creative/UI-UX problem, or reference image into **deterministic, zero-custom universal visual prompts** grounded in physical cinematography, commercial craft, and digital design systems—replacing empty buzzwords (`"cinematic"`, `"epic"`, `"8k"`) with measurable geometry, light, material, motion, and layout decisions.

---

## 1. Progressive Disclosure Router (Read ONLY What the Job Needs)

Never load the whole library at once. Follow this 3-step routing sequence:

### Step A — Pick the Mode (`modes/`)
| User Request | Load Mode File |
| :--- | :--- |
| Open-ended ad, brand, or UI/UX creative problem ("help me design...") | `modes/01-problem-to-concept.md` |
| New still image from text (cinema, product, UI hero, 3D, illustration, poster) | `modes/02-text-to-image.md` |
| Edit, inpaint, outpaint, relight, restyle, or product placement on an image | `modes/03-image-to-image.md` |
| New video clip from text (with motion + native audio) | `modes/04-text-to-video.md` |
| Animate an existing image without morphing/drift | `modes/05-image-to-video.md` |
| Controlled morph/transition between Start Frame A and End Frame B | `modes/06-start-end-frame.md` |
| Restyle, recam, relight, or motion-transfer an existing video | `modes/07-video-to-video.md` |
| Reverse-engineer an uploaded/described image or video into a prompt | `modes/08-reverse-engineer.md` |
| Audit, fix conflicts, or upgrade an existing draft prompt | `modes/09-prompt-optimizer.md` |
| Multi-shot storyboard / campaign sequence (3–10 consistent shots) | `modes/10-storyboard-sequence.md` |

### Step B — Load Only Matching Library Pillars (`library/INDEX.md`)
* **Zone A (Cinema & Motion Core):** `01-shots` • `02-angles` • `03-camera-lens` • `04-composition` • `05-lighting` • `06-color-grading` • `07-motion-video` • `08-audio-soundscape`
* **Zone B (Craft & Digital Design):** `09-art-direction` • `10-styles-mediums` • `11-typography-graphics` • `12-ui-ux-digital`
* **Zone C (Strategy, Ads & Continuity):** `13-ad-domains` • `14-creative-problem-solving` • `15-consistency-continuity` • `16-generation-risk`
* **Always check `16-generation-risk`** when the frame contains hands, teeth, legible text, glass/refraction, mirrors, crowds, fur, or dense mechanical detail.
* **Worked Examples (10 Benchmarks):** `examples/image-and-ui-examples.md` & `examples/video-and-storyboard-examples.md`
* **User Extensions:** Check `custom/` if the user mentions their own brand/custom terms.
* **Fast CLI Lookup, Audit & Linting:** Run `python scripts/vpe.py search "<term>"` to locate exact terms, `python scripts/vpe.py audit` to inspect pillar depth/term counts, or `python scripts/vpe.py lint "<prompt>"` to score prompts and catch conflicts automatically.

### Step C — Apply Rules & Output Adapter
* Always validate against `rules/compatibility.md` and `rules/prompt-grammar.md`.
* Phrase every exclusion affirmatively via `rules/negative-and-exclusion-grammar.md` — never write `"no X"` in a positive prompt.
* Translate vague mood/brand words via `rules/optical-translation-dict.md`.
* Default output uses `adapters/universal.md` (zero-custom natural language that works on **all** generative AI tools). Only add tool-specific blocks from `adapters/platform-adapters.md` when requested (or when the user asks for Midjourney/SDXL/ComfyUI/Veo/Kling syntax).

---

## 2. Core 8-Slot Visual Matrix (Default Backbone)

Decide every relevant slot before writing prose—an empty slot hands that choice to generic AI defaults:

| Slot | Decisions Locked |
| :--- | :--- |
| **1. Container & Framing** | Medium/style, aspect ratio, shot scale (18 steps), safe anatomical cut-line, subject ratio, platform safe zone |
| **2. Camera Geometry** | Physical height, pitch°, yaw°/counter-torsion, roll°, horizon ratio, 1/2/3-pt or orthographic/isometric projection |
| **3. Subject & Material** | Archetype/product/UI element, color-bound micro-textures, pose/gesture, FACS expression, gaze & lead room |
| **4. Z-Depth & Space** | Foreground anchor, Midground grid placement, Background world, positive:negative space & ad-copy safe zone |
| **5. Lighting** | Key clock angle & pattern, Key:Fill contrast ratio, black negative fill, rim/kicker/practicals, Kelvin split |
| **6. Atmosphere & Physics** | Haze/god-rays, particulates, surface specularity/wet reflections, shadow edge hardness |
| **7. Optics / Medium Craft** | Focal length, spherical/anamorphic, T-stop/DoF, bokeh shape, shutter/filter (OR 3D shader / vector craft) |
| **8. Capture, Grade & Palette** | Sensor/film stock (or 3D/UI system), grain/halation, LUT/curve, `60:30:10` color harmony & brand HEX |

*(For Video modes, add **Slot 9: Motion Rig & Physics Lag** and **Slot 10: Native Audio Soundscape**.)*

---

## 3. Standard Output Format

Keep explanations concise—deliver ready-to-paste results in this clean structure:

```markdown
## [Shot / Asset Name] — [One-Line Strategic Intent]

**Telemetry Matrix**
| Slot | Value |
|---|---|
| 1 Container & Framing | … |
| 2 Camera Geometry | … |
| 3 Subject & Material | … |
| 4 Z-Depth & Space | … |
| 5 Lighting | … |
| 6 Atmosphere & Physics | … |
| 7 Optics / Medium Craft | … |
| 8 Capture, Grade & Palette | … |

**Universal Prompt (Works Across All Generative AI)**
<80–180 words of clean, physical, 5-zone natural language>

**[Requested Platform Block — Midjourney / SDXL / Veo / Kling / etc.]** *(only when applicable)*
**Motion & Audio Block** *(video modes only)*
**Continuity Locks** *(multi-shot mode only)*
**Variations** — 2–3 crisp one-line slot swaps
```

---

## 4. Living Library Protocol (Study Mode + Gap Capture + Updates)

* **Study / Concept Explanation Mode:** If the user asks *"what is [technique]?"* or *"how many types of [category] exist?"*, teach them using the library's 4-level Concept-First hierarchy (*What is it → Visual Idea Behind It → Sub-Types → Exact Prompt Terms*).
* **Gap Capture:** If a user requests a brand-new visual style, AI capability, or niche domain not yet in `library/`, solve it cleanly from first principles and offer to save it as a new Term Card in `custom/` (following `TERM_SCHEMA.md`) so it persists across updates.
* **Check for Updates:** Run `python scripts/vpe.py check-update` or `install.ps1 -Agent antigravity -Update` / `install.sh --update` to pull newer core releases without touching `custom/`.
* **Use Elsewhere:** If the user asks how to run this engine in ChatGPT, Gemini, or another assistant, run `python scripts/vpe.py build-portable` (single-file prompt for a Custom GPT / Gem / any chat) or `python scripts/vpe.py build-chatgpt-zip` (ChatGPT skill upload package), and point them at the matching guide in `install/`.

---

## 5. Mandatory Release Gate (Score ≥ 90 Before Delivery)

**Never hand a prompt to the user until it scores ≥ 90/100 and no single category falls below 0.70.** Score every draft silently, optimise, and re-score. Only the final passing version is shown.

### 5.1 The Scoring Formula

```
Score = 100 × Σ(wᵢ × Cᵢ) × Π(hard gate multipliers)
```

| # | Category `Cᵢ` (0.00–1.00) | Weight `wᵢ` | Measures |
| :--- | :--- | :--- | :--- |
| 1 | **Slot Coverage** | 0.26 | Fraction of the 8 slots actually decided |
| 2 | **Specificity** | 0.18 | Measurable values (mm, T-stop, Kelvin, ratio, hex, degrees) present; buzzwords subtract 0.15 each |
| 3 | **Coherence** | 0.18 | A named subject (−0.5 if absent) + an action/state (−0.2) + prose, not a keyword list (−0.3) |
| 4 | **Conflict Freedom** | 0.13 | 1.00 minus 0.5 per unresolved `rules/compatibility.md` conflict |
| 5 | **Risk Freedom** | 0.12 | × 0.72 per unmitigated hazard from `library/16-generation-risk/` (hands, teeth, legible text, refraction, mirrors, crowds, fur, dense detail) |
| 6 | **Structure** | 0.08 | 60–180 words in 5 ordered attention zones |
| 7 | **Mode Compliance** | 0.05 | Video: one primary camera move (−0.5) and Slot 10 audio present (−0.5) |

**Hard gate multipliers** (applied to the whole score, so a fatal flaw can never be outvoted by adding more vocabulary):

| Condition | Multiplier |
| :--- | :--- |
| No identifiable subject | **× 0.40** |
| Any unresolved compatibility conflict | **× 0.50** |
| Three or more unmitigated generation hazards in one frame | **× 0.70** |
| Video prompt with no audio direction | **× 0.75** |

### 5.2 The Optimisation Loop

1. Draft the prompt.
2. Score it against all six categories.
3. **If score ≥ 90 AND every category ≥ 0.70 → deliver.**
4. Otherwise, fix the category with the largest available gain first — `wᵢ × (1 − Cᵢ)` — then re-score.
5. Repeat to a maximum of **4 passes**.
6. **If still below 90 after the 4th pass:** deliver the best version anyway, state its score, name exactly which categories remain weak, and ask the user for the specific missing input (subject, brand, platform, mood). Never loop silently and never withhold output indefinitely.

*CLI equivalent (when a shell is available):* `python scripts/vpe.py gate "<prompt>"` prints the verdict, the per-category breakdown, and the optimisation order. `vpe.py lint --breakdown` shows the same maths.

### 5.3 Non-Negotiable Checks (any failure forces another pass)
**No empty critical slots • zero buzzword filler • zero conflicts from `rules/compatibility.md` • safe anatomical cut-lines • color bound directly before nouns • UI/ad copy negative space explicitly quiet • single primary camera move per video clip • real people/copyrighted IP described via original visual function.**
