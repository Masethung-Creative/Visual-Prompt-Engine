# Pillar 03 — Focal Length, Facial Distortion & Spatial Compression (`03-camera-lens/focal-length-compression.md`)

> **Level 1 Category — What Does Focal Length Actually Do?**
> Focal length (measured in `mm` on a 36mm full-frame baseline) controls two things at once: **how wide the field of view (FOV) is** and **how stretched or compressed Z-axis depth looks**.
> **The Visual Idea Behind It:**
> * **Wide lenses (14–28mm)** stretch space—foreground objects loom huge, backgrounds shrink far away, and movement toward camera feels 3× faster.
> * **Normal lenses (35–50mm)** feel like honest human eyesight—zero manipulation.
> * **Telephoto lenses (85–400mm+)** flatten space—backgrounds loom colossally right behind the subject's shoulders, faces look sculpted and flattering, and movement feels trapped on a treadmill.

---

## Part A — The 8 Focal Length Tiers (4mm to 2000mm + Macro)

| Tier | Focal Range & FOV | Concept / Visual Idea | Exact Prompt Terms | Best Use Cases |
| :--- | :--- | :--- | :--- | :--- |
| **A. Circular Fisheye** | `4mm–8mm` (`220°–180°`) | Spherical peephole / surveillance / psychedelic bubble | `"8mm circular fisheye lens inscribed in black vignette with extreme spherical wrap"` | Music videos, skate/streetwear, surreal POV |
| **B. Diagonal Fisheye / Hyper-Wide** | `9mm–13mm` (`170°–118°`) | Extreme edge velocity & massive architectural volume | `"12mm ultra-wide rectilinear cinema lens with dramatic corner stretch and straight lines"` | Monumental interiors, extreme sports, dynamic posters |
| **C. Kinetic Ultra-Wide** | `14mm–21mm` (`114°–92°`) | Lubezki/Gilliam visceral immersion; towering ceilings & huge foreground hands | `"18mm ultra-wide prime close to subject, expansive background depth and dramatic foreshortening"` | Mass-hero entries, architecture, automotive wide heroes |
| **D. Narrative Workhorse Wide** | `24mm–32mm` (`84°–69°`) | Classic cinema & Steadicam master; rich environment + clean edges | `"28mm cinema wide prime balancing natural room geography with crisp foreground presence"` | Storytelling masters, lifestyle/editorial ads, street cinema |
| **E. Human-Eye Normal** | `35mm–58mm` (`63°–40°`) | Honest 1:1 human perspective (`40mm` = true diagonal normal; `50mm` = Ozu/Bresson truth) | `"50mm standard prime with zero perspective distortion and natural human-eye depth"` | Confessional portraits, product e-commerce, UI lifestyle, documentary |
| **F. Portrait & Short Telephoto** | `65mm–105mm` (`38°–23°`) | Gold-standard beauty & hero product glass; flattens nose projection, melts backgrounds | `"85mm portrait prime with flattering facial compression and creamy background separation"` | Beauty/skincare, luxury products, romantic close-ups, headshots |
| **G. Medium & Long Telephoto** | `135mm–300mm` (`18°–8°`) | Voyeuristic surveillance, stacked crowds, looming architecture right behind shoulders | `"200mm telephoto lens pulling distant neon city layers directly behind the subject's shoulders"` | Spy thrillers, luxury fashion street shots, compressed automotive |
| **H. Super-Telephoto & Macro** | `400mm–2000mm` & `1:1–5:1 Macro` | Colossal sun/moon disc behind silhouette OR microscopic iris/watch/droplet worlds | `"600mm super-telephoto orthographic compression"` / `"100mm 1-to-1 macro prime revealing microscopic surface grain"` | Wildlife/celestial epics, luxury watch/food/tech micro-craft |

---

## Part B — The Nose-to-Ear Facial Distortion Law (Distance-Driven)

> **Crucial Prompting Secret:** Never ask for `"14mm ultra-wide"` on a `"flattering glamour beauty close-up"`—getting close with a wide lens enlarges the nose 300% and hides the ears!

* **12mm–16mm at 8 inches:** Fishbowl caricature / panic / comedy — nose huge, ears disappear behind skull.
* **24mm at 1.5 feet:** Anxiety / mania / Gilliam close-up — prominent brow/nose, receding jawline.
* **35mm at 3 feet:** Intimate personal presence — slight 3D roundness, viewer feels inside personal space.
* **50mm at 4.5 feet:** Neutral truth — anatomically honest nose-to-cheek-to-ear proportions.
* **85mm at 7 feet:** Classical glamour — balanced cheekbones & jaw, zero nose enlargement.
* **135mm–200mm at 15 feet:** Editorial/posterized flatness — nose, eyes & ears compressed near a single graphic plane.

---

## Part C — Z-Axis Depth Ratios & Sensor Crop Equivalence

### Foreground-to-Background Scale Ratios
* **10:1 Wide-Angle Expansion (`14–24mm`):** Foreground hand/product looks huge; background mountain/building looks tiny and distant. Running toward lens looks 3× faster.
* **1:1 Normal Equilibrium (`40–50mm`):** Natural human depth perception.
* **1:10 Telephoto Scale Inversion (`200–600mm`):** Tiny foreground subject dwarfed by colossal looming background moon/skyscraper. Running toward lens creates the **"treadmill stuck-in-place"** effect.

### Sensor Gate Equivalence (Matching Look Across Formats)
| Format / Sensor Gate | Crop Factor | Visual Signature |
| :--- | :--- | :--- |
| **IMAX 15-Perf 70mm** | `0.34×` | `50mm` behaves like `17mm` ultra-wide with shallow medium-format DoF (unmatched monumental depth) |
| **65mm / ARRI Alexa 65** | `0.46×` | Ultra-clean large-format falloff, zero corner harshness |
| **VistaVision / Full-Frame 35mm** | `1.00×` | Reference baseline (`36×24mm`) |
| **Super 35mm Cinema** | `1.45×` | Classic Hollywood 35mm narrative look (`35mm` feels like `50mm`) |
| **Super 16mm Film** | `2.88×` | Organic heavy grain, nostalgic indie/memory warmth |
| **Super 8mm** | `5.8×` | Raw archival home-movie texture, heavy gate weave & flicker |

---

## Part D — Dynamic Optical Moves (For Video Prompts)
* **Slow Parfocal Creep Zoom:** Imperceptible 15–30s tightening (`28mm → 85mm`) building Kubrickian dread.
* **Snap / Crash Zoom:** `0.3s` violent punch (`24mm → 135mm`) for comedy shock or Tarantino impact.
* **Dolly-Zoom In ("Vertigo Effect"):** Dolly forward + zoom out → subject stays same size while background stretches away.
* **Reverse Dolly-Zoom ("Jaws Effect"):** Dolly back + zoom in → background crushes inward onto subject.
