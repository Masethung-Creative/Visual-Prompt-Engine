# Pillar 15 — Multi-Shot Consistency, Brand Locking & ControlNet (`15-consistency-continuity/locks-and-controlnet.md`)

> **Level 1 Category — How Do You Keep Characters, Products & Sets Identical Across Shots?**
> Single-image generation is easy; **telling a multi-shot story or brand campaign where the face, outfit, product label, and lighting never drift** is what separates pros from amateurs.
> **The Visual Idea Behind It:** Never rely on the AI's memory. Freeze unchanging traits inside verbatim **Lock Strings** (Character Lock, Product Lock, Look Lock) and pair them with reference/structural conditioning.

---

## Part A — Verbatim Lock Strings (Paste Identically Across Every Shot)

### 1. Character Identity Lock String
Build once, paste verbatim into Slot 3 of every shot in the sequence:
* **Biometric Micro-Anchors:** Age, ethnicity, face shape, jawline, nose bridge, brow shape, eye color, **one memorable unique marker** (e.g., `"faint diagonal scar above left eyebrow"`, `"small mole below right cheekbone"`).
* **Hair Silhouette Lock:** Exact parting side, length, texture, color, and flyaway state.
* **Wardrobe & Hex Color Lock:** Exact fabric weave, collar/cut, explicit color-bound nouns + wear state (`"matte charcoal heavyweight wool overcoat (#2C2F33) with frayed brass cuffs, deep burgundy ribbed cashmere scarf (#6E1E2B)"`).
* **Proportion & Prop Lock:** Realistic `1:7.8` (or stylized `1:3.5` mascot) + hero prop + dominant hand.

### 2. Product / Brand Asset Lock String (Commercial & UI)
* Exact form factor, material finish (matte vs. anodized vs. frosted glass), exact **Brand HEX/Pantone palette**, exact label typography/logo placement, and cap/hardware finish.

### 3. Look & World Lock String
* Identical **lens family + sensor/film stock + LUT + grain + Kelvin palette + weather state** across every shot in the campaign or scene.

---

## Part B — Reference Sheets & Multi-Shot Continuity Workflows

1. **5-View Orthographic Turnaround Sheet (Start Here for Characters/Products):**
   * `0° Front • 45° Three-Quarter • 90° Profile • 135° Rear Three-Quarter • 180° Back` on neutral `18%` grey cyclorama, flat `1.5:1` `5600K` lighting, `50mm` zero distortion.
2. **Expression Matrix Sheet (FACS Consistency):** Neutral, subtle smile, focused resolve, shock, anger under identical light.
3. **2×2 or 3×3 Single-Canvas Contact Sheet Prompting:** Forces shared latent attention across 4–9 storyboard angles simultaneously so lighting, face, and outfit lock naturally—then upscale individual panels!
4. **360° Room Geography Map:** Define North/South/East/West walls so when cutting `180°` to a reverse shot, the opposite wall and flipped key-light side stay physically logical.
5. **Video First-Frame / Last-Frame Bridging:** Export Shot N's exact final frame → feed as Shot N+1's start frame for seamless multi-clip video continuity.

---

## Part C — Platform Reference Weights & Seed Controls

| Tool / Stack | Identity / Style Lock Mechanism | Recommended Weights |
| :--- | :--- | :--- |
| **Midjourney** | `--cref <url> --cw <0-100>` (character) • `--sref <url> --sw <0-1000>` (style) • `--seed` | `--cw 100` (face+outfit), `--cw 20` (face only, swap outfit) |
| **SDXL / Flux / ComfyUI** | **IP-Adapter FaceID / InstantID / PuLID** (identity) • **LoRA trigger** • **Fixed Seed** | FaceID/PuLID `0.6–0.9`; LoRA `0.6–1.0`; img2img denoise `0.15–0.30` (polish) / `0.55–0.75` (re-angle) |
| **Imagen / Veo / Kling / Runway / GPT-Image** | Multimodal Reference Image Slots (Character Ref + Style Ref + Product Ref + Start/End Frame) | Keep Lock String verbatim alongside reference upload |

---

## Part D — Structural Conditioning & ControlNet Recipes (ComfyUI / SD / Flux)

Use ONLY when exact pose, layout, packaging geometry, or architectural lines must lock pixel-for-pixel:

| Control Type | Best Preprocessor | Weight & End Step | What It Locks |
| :--- | :--- | :--- | :--- |
| **3D Depth** | `Depth-Anything V2` / `Marigold` / `ZoeDepth` / Blender Z-Pass | `0.5–0.7` (end `0.8`) | Exact FG/MG/BG spatial layering & room geometry |
| **Surface Normals** | `Bae-Normal` / 3D Normal Pass | `0.5–0.7` | Relief, sculpture, fabric folds & relighting geometry |
| **Pose & Hands** | `DWPose` / `OpenPose Full` / `DensePose` | `0.85–1.0` | Exact body blocking, 21-point hand gestures, facial landmarks |
| **Edges & Architecture** | `Canny` (hard) • `HED/PIDI-Net` (soft) • `MLSD` (straight lines) | `0.3–0.5` (end `0.65`) | Architectural lines, UI wireframes, product packaging contours |
| **Layout & Multi-Subject** | `Regional Prompter` / `Attention Couple` / `SAM` / `GLIGEN` | Per-mask zone | Prevents Character A's outfit/color from bleeding onto Character B |
| **Relighting & Upscale** | `IC-Light` (relighting) • `Tile ControlNet` (4K micro-detail) | `0.4–0.7` | Relights product/portrait cleanly OR hallucinates crisp 4K texture |

---

## Part E — Composable Multi-Reference & Long-Take Temporal Locking (`4 Sub-Types`)

* **Concept / Idea Behind It:** Long-form (`15–30` second) video and multi-angle image synthesis fail when a single text prompt carries identity, prop, room, and motion simultaneously. **Composable slot isolation** binds Subject, Prop, Environment, and Temporal Keyframes to independent reference anchors while dedicating the text prompt strictly to physics and camera trajectory.
* **Visual Anatomy / Specs:** `16:9` continuous single-take sequence, `35mm` `T2.8`, single motorized lateral dolly track, locked `5600K` daylight window wrap, `3` isolated element references.
* **Sub-Types & Variations:**
  1. **`MCR-01` — Independent Slot-Tagged Element Binding:** Assigns explicit non-overlapping visual responsibilities (`[Ref-A: Biometric Character]`, `[Ref-B: Hero Product]`, `[Ref-C: Architectural Set]`), preventing wardrobe colors or packaging textures from bleeding across entities (*Presenter + Product Demo Triad* • *Dual-Character Dialogue Lock* • *Vehicle + Landscape Plate Lock*).
  2. **`MCR-02` — Multi-Keyframe Structural Trajectory Anchor:** Supplies sparse temporal keyframes (`0s Start`, `5s Mid-Pivot`, `10s Resolution`) so extended single-pass takes preserve spatial geometry and object permanence across complex turns (*3-Beat Narrative Arc Anchor* • *180° Orbit Reveal Anchor* • *Day-to-Dusk Lighting Continuity Anchor*).
  3. **`MCR-03` — Two-Stage Locked Keyframe-to-Motion Pass:** Solves typography, layout, and brand HEX fidelity in a high-precision still pass first, then feeds that locked image into an image-to-video pass whose text prompt specifies *only* camera rig path, secondary physics, and audio (*Packshot Micro-Motion Loop* • *UI Hero Parallax Reveal* • *Architectural Daylight Sweep*).
  4. **`MCR-04` — Spatial Permanence & Occlusion Continuity:** Explicitly documents off-screen room geography and occlusion order (`"subject walks behind stone column and emerges unchanged"`) so spatial world models retain consistent mass and shadow direction (*Foreground Wipe Pass-Through* • *Mirror / Glass Reflection Lock* • *Continuous Steadicam Threshold Cross*).
* **Exact Prompt Terms:** `"continuous 16:9 lateral dolly tracking shot at 35mm T2.8, combining locked character [Element A] carrying locked matte ceramic vessel [Element B] through consistent sunlit oak gallery [Element C], preserving exact facial biometrics, ceramic glaze texture, and 5600K window key direction as the subject passes smoothly behind a foreground travertine column with zero identity drift, natural editorial film palette #F8FAFC and #334155"`
* **Best Pairings:** `07-motion-video` (single unambiguous camera rig move), `08-audio-soundscape` (continuous room tone + footsteps), `15-consistency-continuity` (5-view turnaround sheets).
* **Conflicts / Never Mix:** Never combine `3+` competing camera moves in one pass, and never redescribe locked reference colors/logos inside a Stage-2 motion-only prompt.
* **Best Use Cases:** Multi-cut commercial spots, serialized short films, product launch demos, continuous architectural walkthroughs.
