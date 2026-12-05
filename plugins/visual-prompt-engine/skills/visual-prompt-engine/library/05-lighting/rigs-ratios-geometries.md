# Pillar 05 — Light Rigs, Contrast Ratios, IRE Zones & Geometries (`05-lighting/rigs-ratios-geometries.md`)

> **Level 1 Category — What Does Lighting Control?**
> Lighting is the single fastest lever for **mood, realism, luxury, and 3D sculpture**. Without explicit light direction and contrast ratios, AI defaults to flat, sourceless, waxy "over-lit CGI."
> **The Visual Idea Behind It:** **Shadow creates shape.** Specifying *where the key sits*, *how dark the shadow side drops (contrast ratio)*, and *what removes light (negative fill)* makes every frame look physically photographed.

---

## Part A — Light Rig Roles (Core + Commercial + Subtractive Grip)

* **Core 5-Point Rig:**
  1. **Key Light:** Primary directional source establishing shadow direction & mood.
  2. **Fill Light:** Controls shadow-side luminance (determines contrast ratio).
  3. **Rim / Back Light:** Posterior edge halo separating subject/product from background.
  4. **Kicker Light:** Rear `120°–135°` grazing beam carving cheekbone, jawline, or product bevel.
  5. **Background / Cyclorama Light:** Wall gradient, horizon glow, or tonal separation behind subject.
* **Precision & Commercial Accents:**
  * **Eye-Light / Obie Catchlight:** Tiny frontal reflection spark bringing dead eyes alive (`10 o'clock` or `2 o'clock` iris glint).
  * **Prop / Bottle Pin-Spot (`1°–5°` Dedolight/Snoot):** Tight beam grazing metallic watch hands, glass liquid glow, or embossed logo.
  * **Book Light (Double Diffusion):** Key bounced into unbleached muslin + passed through silk grid → *silkiest luxury skin & product wrap*.
  * **Ring Light / Softbox Strip-Light:** Crisp vertical specular highlights along glossy bottles, watches, and car bodywork (`"long vertical strip-softbox reflections tracing the bottle silhouette"`).
* **Subtractive Grip ("Lighting by Removing Light"):**
  * **Negative Fill (Black Duvetyne Flag):** Placed on shadow side to absorb stray room bounce and deepen sculptural shadows → `"heavy black negative fill on shadow side carving deep sculptural contrast"`.
  * **Cucoloris ("Cookie") / Gobos / Venetian Blinds:** Cuts light into organic dappled foliage or razor noir stripes.
* **Diegetic Practicals & Virtual/CG:**
  * In-frame motivated sources (neon sign, desk lamp, candle, phone/HUD screen glow) • 32-bit HDRI sky-dome • LED volume reflections • IES photometric bulbs.

---

## Part B — Contrast Ratios (`Key : Fill`) & Digital IRE Exposure Zones

| Contrast Ratio | Stop Diff | Mood & Genre | Exact Prompt Terms |
| :--- | :--- | :--- | :--- |
| **`1:1 – 1.5:1`** | `0–0.5 stops` | Shadowless beauty, ring-light, clean UI/mascot, clinical | `"even 1.5:1 high-key shadowless wrap lighting"` |
| **`2:1`** | `1.0 stop` | Bright commercial, comedy, daytime lifestyle, clean e-commerce | `"bright 2:1 high-key commercial lighting with open luminous shadows"` |
| **`3:1 – 4:1`** | `1.5–2.0 stops` | **Natural cinema & portrait baseline** — sculpted yet inviting | `"naturalistic 4:1 cinematic key-to-fill contrast sculpting subtle facial depth"` |
| **`6:1 – 8:1`** | `2.5–3.0 stops` | Moody thriller, luxury prestige, dramatic action | `"dramatic 8:1 low-key contrast with deep rich shadow falloff"` |
| **`16:1 – 32:1`** | `4.0–5.0 stops` | Film noir chiaroscuro, intense drama, dark luxury watch/auto | `"stark 16:1 noir chiaroscuro with razor-lit subject emerging from near-black void"` |
| **`∞:0` Silhouette** | `7+ stops` | Pure graphic cutout against 95 IRE backlit sky/doorway | `"pure opaque silhouette against bright backlit doorway with zero frontal fill"` |

### Key Digital IRE Anchor Targets (Preventing Muddy Blacks & Clipped Skin)
* **Zone II (`10–18 IRE`):** Deepest textured shadows (dark cloth weave still visible—not crushed digital mud).
* **Zone V–VI (`45–62 IRE`):** Calibrated skin-tone key sweet spot (`55–65 IRE` medium skin; rich melanin skin uses lower diffuse IRE + crisp specular highlight roll-off).
* **Zone VIII (`76–88 IRE`):** Textured whites (shirt folds, ceramic, snow—never blown out).
* **Zone X (`100 IRE`):** Reserved strictly for tiny specular pings (sun, neon filament, chrome glint).

---

## Part C — Classical Facial & Subject Lighting Geometries (Clock-Face + Elevation)

*(Camera sits at **6:00**, subject at center.)*

### 1. Horizontal Clock-Face Geometries
* **6:00 Dead-Frontal / Ring:** Zero facial shadow; flat pop/editorial flash look.
* **5:00 / 7:00 Loop Lighting (`30°`):** Small curved nose shadow on cheek; universally flattering commercial portrait.
* **4:30 / 7:30 Rembrandt Lighting (`45°`):** Nose and cheek shadows join to form a **small illuminated triangle under the far eye** → *gold standard for painterly drama & prestige portraits*.
* **3:00 / 9:00 Split / Hatchet Lighting (`90°`):** Bisects face `50:50` down the nose bridge → *moral duality, mystery, raw tension*.
* **12:00 Contre-Jour / Direct Backlight (`180°`):** Glowing rim halo around hair/shoulders/steam with shadowed front face.
* **Short (Narrow) vs. Broad Lighting:** Turn face `45°`; hitting the **far cheek (Short Light)** slims and sculpts; hitting the **near cheek (Broad Light)** widens and opens.

### 2. Vertical Elevation & Commercial Beauty/Noir Setups
* **+90° Zenith Topper ("The Godfather" Light):** Straight down — darkens eye sockets while sculpting brow/nose/crown.
* **+60° Paramount / Butterfly:** High frontal key casting a tiny symmetrical butterfly shadow under the nose; classic Hollywood glamour.
* **Clamshell Beauty Setup:** High `+45°` soft key + low `-45°` bounce reflector under chin → erases under-eye/neck shadows for skincare & cosmetics ads!
* **-30° to -60° Under-Light:** Laptop/phone screen uplight OR campfire/horror shadow inversion.
* **Noir Masks:** **Zorro Eye-Slit** (horizontal beam lighting ONLY the eyes) • **Hat-Brim Shadow Cut** • **Venetian Blind Striping**.
* **Rim-Carved Semi-Silhouette / Badger Double-Kicker:** Zero frontal key + dual `135°` symmetrical rear edge-lights tracing contours against black (classic luxury bottle/sports/auto reveal).
