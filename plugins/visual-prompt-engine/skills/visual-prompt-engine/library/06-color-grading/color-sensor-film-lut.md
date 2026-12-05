# Pillar 06 — Kelvin Color, Harmonies, Sensor Gates, Film Stocks & LUTs (`06-color-grading/color-sensor-film-lut.md`)

> **Level 1 Category — What Controls Color Palette & Capture Texture?**
> Color and capture stock are the **emotional finish coat** (Slot 8, back-loaded at the end of a prompt).
> **The Visual Idea Behind It:** Humans feel color before they read shapes. Controlling **Kelvin split lighting**, **60:30:10 color allocation**, **analog film stock**, and **print curve** replaces generic `"cinematic color grading"` with authentic cinema and brand identity.

---

## Part A — Correlated Color Temperature (Kelvin Scale) & Tint Axis

| Kelvin Range | Source Equivalent | Visual Mood & Exact Prompt Terms |
| :--- | :--- | :--- |
| **`800K–1850K`** | Embers, lava, candlelight, match flame | Primal intimacy, ancient warmth: `"warm 1800K flickering candlelight glow"` |
| **`2000K–2700K`** | Sodium streetlamp, dimmed Edison tungsten | Gritty nocturnal amber or cozy domestic glow: `"amber 2200K sodium-vapor streetlamp cast"` |
| **`2900K–3800K`** | Studio tungsten (`3200K`) / Golden Hour sun (`3600K`) | Honey-gold romance, nostalgia, luxury warmth: `"honeyed 3500K low-angle golden-hour sunlight"` |
| **`4000K–4500K`** | Cool white fluorescent / early morning | Clinical, institutional, realistic urban: `"4300K cool fluorescent overhead cast with subtle plus-green tint"` |
| **`5500K–5600K`** | Cinema Daylight HMI / Xenon strobe | Pure neutral commercial/product white fidelity: `"clean calibrated 5600K daylight balance"` |
| **`6500K–8000K`** | Overcast sky / North window shade | Cool steel-blue melancholy, minimalist modern tech: `"cool 7000K overcast north-window steel-blue light"` |
| **`9000K–12000K+`** | Blue Hour twilight / Moonlight | Deep cobalt-cyan nocturnal magic: `"deep 10000K blue-hour twilight ambient wash"` |

* **Green–Magenta Tint Axis:** `+Green` = Matrix/Fincher institutional sickness/decay; `0.0` = clean skin fidelity; `-Green / Magenta` = rosy sunset flush or neon synthwave club.

---

## Part B — Color Harmonies & The `60 : 30 : 10` Allocation Law

> **The Visual Idea Behind `60:30:10`:** Never use 5 equally loud colors—it creates visual chaos. Allocate **60% Dominant Environment Hue : 30% Secondary Supporting Tone : 10% High-Impact Focal Accent**.

* **Monochromatic Single-Hue:** 100% tonal variation of one hue (*Blade Runner 2049* desert orange, luxury obsidian-charcoal) → hypnotic focus & prestige.
* **Analogous (Warm or Cool):** Adjacent wheel colors (amber + rust + gold OR teal + cobalt + violet) → harmonious, calm, cohesive brand storytelling.
* **Complementary `180°` Split:** Opposite wheel contrast (**3200K warm amber key vs. 8000K cool teal shadow/rim**) → *maximum 3D pop while keeping skin natural on the I-Line vectorscope axis!*
* **Neon / Cyberpunk Bi-Light:** Hot magenta/crimson key vs. electric cyan rim on wet reflective dark surfaces.
* **Triadic `120°` Expressionist:** Bold primary trio (red + cobalt + ochre) → high-energy pop, comic, fashion editorial.
* **Skin-Tone I-Line Protection Rule:** Even inside heavily stylized neon or monochrome sets, keep a clean `5600K` or `3200K` motivated fill on human faces if you want natural, appealing skin tones.

---

## Part C — Capture Formats, Film Emulsions & Digital Pipelines

| Medium / Stock | Grain, Halation & Contrast Signature | Exact Prompt Terms |
| :--- | :--- | :--- |
| **Kodak Vision3 500T (`5219`)** | Rich tungsten shadow density, fine organic cinema grain, smooth highlight roll-off | `"shot on 35mm Kodak Vision3 500T film stock with fine organic grain and creamy highlight roll-off"` |
| **Kodak Vision3 250D / Portra 400** | Warm sunlit pastel fidelity, flattering skin tones, airy commercial/editorial look | `"Kodak Portra 400 medium-format daylight emulation with soft pastel skin tones and delicate grain"` |
| **CineStill 800T** | Iconic **crimson-red halation rings** around night neon/streetlights, cool tungsten shadows | `"CineStill 800T film aesthetic with signature red halation blooming around night practical lights"` |
| **Kodak Double-X (`5222`) / Tri-X 400** | Gritty silver-halide black-and-white, deep velvet blacks, sculpted midtone grit | `"classic monochrome Kodak Double-X black-and-white film with crisp silver grain and deep blacks"` |
| **Fujifilm Eterna / Velvia** | Eterna = muted cinematic greens & lifted matte shadows; Velvia = hyper-vivid emerald/cobalt landscape saturation | `"muted Fujifilm Eterna low-saturation grade with gentle teal-green shadows"` |
| **ARRI Alexa LF / Hasselblad Digital** | Ultra-clean 16-bit highlight latitude, silky digital skin, zero artificial oversharpening | `"clean large-format digital cinema capture with smooth filmlike highlight roll-off and rich micro-contrast"` |

---

## Part D — Print LUTs & Grading Curves (Final Look Lock)

* **Kodak 2383 Print Film Emulation (PFE):** Classic Hollywood rich S-curve, deep clean blacks (`5 IRE`), warm creamy highlights, slightly cool cyan shadow toe.
* **Bleach-Bypass (Silver Retention):** Desaturated (`-30%`) color + crushed metallic high-contrast shadows → gritty war, thriller, rugged automotive/sports ads.
* **Lifted Matte / Indie Log Look:** Blacks gently lifted to `15–20 IRE` charcoal with rolled-off soft highlights → nostalgic, editorial, A24, lifestyle skincare.
* **Clean Commercial Neutral (Brand-Accurate):** Zero heavy color cast, 100% accurate brand HEX/Pantone fidelity, crisp white point → mandatory for e-commerce, UI/UX, packaging, and product hero ads!
