# Pillar 11 — Typography, Packaging Labels & Graphic Overlays (`11-typography-graphics/text-packaging-overlays.md`)

> **Level 1 Category — How Do You Control Text Inside AI Images Cleanly?**
> Modern image models (Imagen 3/4, Ideogram, GPT-Image, Flux, Midjourney v6+) can render razor-sharp typography—**IF** you specify exact quoted text, physical surface placement, font personality, and hierarchy.
> **The Visual Idea Behind It:** Treat text as a **physical art-directed object** (embossed on foil, silk-screened on matte glass, projected on neon, or typeset on a Swiss poster grid)—never as an afterthought.

---

## Part A — 5 Typography & Graphic Applications

### 01. Luxury Packaging & Product Labels
* **Concept:** Label legibility and physical printing craft (foil-stamping, blind deboss, silkscreen) immediately signal price tier.
* **Sub-Types:** *Gold/Silver Hot-Foil Stamp* • *Blind Debossed Cotton Paper* • *Direct Ceramic/Glass Silkscreen* • *Minimalist Apothecary Typography*.
* **Prompt Formula:** `centered on the front matte paper label, crisp embossed gold-foil serif lettering reads "AURELIA" with small widely tracked uppercase sans-serif sub-text below reading "EAU DE PARFUM — 50 ML", zero spelling distortion`.
* **Conflicts:** Never ask for tiny paragraph ingredients lists on a wide shot (keep labels to 1–4 short words in close/medium framing).

### 02. Editorial Posters, Key Art & Movie Title Cards
* **Concept:** Integrates bold display typography cleanly into negative space so image + title work as one unified design.
* **Sub-Types:** *Swiss International Grid Poster* (clean Helvetica/grotesk alignment) • *Theatrical Movie One-Sheet (`2:3`)* • *Brutalist Condensed Display Poster* • *Minimalist Exhibition Poster*.
* **Prompt Terms:** `"bold condensed geometric sans-serif title reading \"SILENCE\" anchored cleanly in the upper negative-space third, crisp kerning, stark tonal contrast against dark matte sky"`.

### 03. Diegetic Environmental Signage & Neon
* **Concept:** Text that lives naturally inside the photographed world (storefront awning, glowing glass neon tube, subway tile sign, street billboard).
* **Prompt Terms:** `"weathered buzzing ruby-red glass neon tube sign mounted on wet brick reading \"OPEN 24H\", casting warm reflections across rain-slicked pavement"`.

### 04. Thumbnails, Ad Banners & Social Hook Cards
* **Concept:** High-contrast 2-to-4 word punch headlines designed to read clearly even at tiny mobile feed sizes.
* **Rule:** Use **either** clean AI-rendered bold 2–3 word text **OR** explicitly reserve clean negative space (`30:70`) for crisp vector typography added in Figma/After Effects (usually cleaner for exact brand fonts!).

### 05. Sci-Fi HUDs, Telemetry & Motion Graphic Overlays
* **Concept:** Crisp hairline vector callouts, corner brackets, subtle technical readouts, or frosted spatial UI panels floating cleanly in depth.

---

## Part B — Text Rendering Hygiene Rules (Preventing Gibberish)
1. **Always wrap exact text in double quotes:** `reading "SOLARIS"`.
2. **Keep text short:** 1–5 words per block; max 2 text zones per image.
3. **Name the typographic anatomy, not obscure font files:** `"high-contrast didactic serif"`, `"bold geometric grotesk sans-serif"`, `"widely tracked thin uppercase"`, `"monospaced technical typeface"`.
4. **Describe surface integration:** `"flat matte ink printed cleanly along the cylinder curve of the matte tin, obeying perspective and soft studio light"`.
5. **If adding real brand fonts later in Figma/Photoshop:** Explicitly prompt **zero text, zero letters, clean uncluttered negative space on [left/top]** and add `text, letters, watermark, fake typography` to negatives!
