# Pillar 05 — Light Quality, Throw Physics, Volumetrics & AI Relighting (`05-lighting/quality-volumetrics-relight.md`)

> **Level 1 Category — What Separates Hard vs. Soft Light, Atmosphere & Relighting?**
> Direction tells *where* light comes from; **quality & atmosphere** tell *how it feels on skin, glass, and air*.
> **The Visual Idea Behind It:** Large apparent light source close to subject = **soft, creamy, forgiving luxury** (rapid Inverse Square falloff). Tiny point source or distant sun = **razor-sharp umbra shadows, grit, and high drama**.

---

## Part A — Hard vs. Soft Spectrum & Diffusion Physics

| Source Type | Shadow Penumbra | Visual Feel & Exact Prompt Terms |
| :--- | :--- | :--- |
| **Collimated Sun / Bare Point / Fresnel** | Razor-sharp hard edge | High-noon heat, noir grit, architectural geometry: `"hard collimated sunlight carving razor-edged architectural shadows"` |
| **Semi-Soft Softbox / Quarter-Grid** | Defined core, feathered edge | Crisp editorial fashion, commercial tabletop: `"directional medium softbox with crisp specular roll-off and feathered shadow edge"` |
| **Book-Light / Full-Grid / 12×12 Silk** | Creamy, wrap-around gradation | Skincare, romance, luxury lifestyle: `"large overhead diffused silk wrapping gentle shadowless gradation across skin"` |
| **Close-Source Rapid Falloff (`I = 1/d²`)** | Bright foreground, pitch-black BG | Caravaggio intimacy — light placed 2 ft from face drops background 4 stops to black: `"close-source window light with rapid falloff leaving the far room in deep velvety shadow"` |
| **Raking / Grazing Texture Light (`5°`)** | Exaggerates every micro-pore/crack | Tactile food crusts, stone, leather, rugged portraits: `"low 5-degree raking cross-light grazing across rough stone and fabric weave"` |

---

## Part B — Pattern Gobos, Caustics & Surface Reflectance (BRDF)

* **Gobos & Interception:** Venetian blind horizontal bars • Natural wind-blown **dappled foliage ("dingle")** • Rain-streaked window tracks projected across face • Stained-glass spectral patches • **Shimmering water caustics** bouncing across walls/skin.
* **Material Light Interaction (Specify Explicitly!):**
  * *Matte / Lambertian:* Chalk, raw linen, dry plaster, powdered skin (zero specular glare).
  * *Micro-Roughness Sheen:* Dewy skincare glow, light sweat on cheekbones, satin ceramic.
  * *Subsurface Scattering (SSS):* Warm translucent crimson/amber glow passing *through* backlit ears, fingertips, wax candles, jade, or fruit slices.
  * *Anisotropic Specular:* Stretched directional highlight bands across brushed aluminum, silk, or hair strands.
  * *Wet-Down Ground Plane:* Hosing asphalt/cobblestone so ground mirrors neon signs and backlights.

---

## Part C — Atmospheric Scattering & Tyndall Volumetrics

* **0% Clean Zero-Particulate Air:** Razor crisp contrast, deep jet blacks, luxury studio clarity.
* **10%–20% Micro-Haze:** Softens contrast gently and reveals subtle shafts of practical light.
* **Crepuscular God-Rays / Tyndall Shafts:** Hard backlight slicing visibly through dusty cathedral, warehouse window, or forest canopy → `"defined volumetric god-rays slicing diagonally through sunlit dust motes"`.
* **Chilled Ground Fog / Dry Ice:** Dense mist hugging the floor below knee height.
* **Aerial Perspective Layering:** Progressive cool atmospheric haze separating 4+ mountain or skyscraper depth planes.
* **Backlit Particulates (`180°` Contre-Jour):** Turns falling rain, snow, steam, flour dust, or glowing embers into luminous floating sparkles.

---

## Part D — Temporal Light Modulation (Video) & AI Relighting (I2I)

* **Dynamic Video Light Modulators:** Organic campfire/candle flicker (`3–8Hz`) • Dying green fluorescent stutter • Passing car-headlight / train sweep • RGB monitor/TV wash • Rotating emergency beacon • Lightning strobe.
* **AI Relighting Protocol (IC-Light / I2I Relight Mode):**
  * When relighting an existing photo or product cutout, **lock subject geometry/albedo completely** and specify ONLY: **(1) new light direction (clock + elevation)**, **(2) new Kelvin temperature**, **(3) new specular reflections & contact shadow direction on the ground/surface**, and **(4) matching ambient bounce tint on edges**.
