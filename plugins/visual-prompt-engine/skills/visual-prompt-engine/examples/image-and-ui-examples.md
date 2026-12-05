# Worked Examples — Image, UI/UX, Edit, Reverse-Engineer & Optimizer (Modes 01, 02, 03, 08, 09)

---

## Example 01 — Mode 01: Problem-to-Concept (Enterprise SaaS Hero Redesign)
* **Before (Weak Draft):** `"futuristic AI enterprise website hero, blue glowing tech, cool modern SaaS, 8k"`
* **Why It Fails:** Triggers generic blue robot clichés, puts busy glare behind headline text, zero layout safe-zone or brand discipline.
* **v2.1 Engine Output (Universal Prompt):**
  > Ultra-clean modern enterprise SaaS website hero visual in 16:9 widescreen, composed from a clean 30-degree isometric elevation with perfectly level geometry. Anchored exclusively on the right 45 percent of the frame, an architectural cluster of floating translucent frosted-glass modules and sleek dark anodized titanium nodes connects through delicate luminous royal-blue and indigo light pathways. The entire left 55 percent of the canvas is a calm, smooth, low-contrast deep navy-slate matte expanse (#0B1120) with soft radial ambient falloff, intentionally uncluttered for headline typography. Soft diffused studio global illumination from upper-right catches crisp beveled glass edges and delicate refractions. Hyper-clean physically based 3D studio render, 50mm zero-distortion perspective, sharp micro-bevels, zero text, zero letters, zero watermark.

---

## Example 02 — Mode 02: Text-to-Image (Luxury Perfume Commercial Hero)
* **Before (Weak Draft):** `"luxury perfume bottle on rock, cinematic lighting, aesthetic, photorealistic, masterpiece"`
* **v2.1 Engine Output (Universal Prompt):**
  > Commercial luxury product hero photograph in 4:5 vertical format, tight close-up from a subtle 10-degree upward hero pitch keeping vertical bottle lines straight. Anchored on the right third, a heavy faceted crystal perfume flacon filled with warm golden-amber liquid rests on a porous honed travertine limestone plinth; crisp embossed gold-foil serif lettering on the matte cream front label reads "SOLARIS". The left 65 percent forms calm shadowed plaster negative space for editorial balance. Lit by a focused directional backlight passing cleanly through the amber glass to cast luminous golden caustics across the stone, paired with crisp vertical strip-softbox highlights tracing the glass edges and heavy black negative fill carving deep 8:1 sculptural contrast on the shadow side. Shot on a 100mm macro prime at T4.0, clean medium-format digital capture, zero dust, natural specular fidelity.

---

## Example 03 — Mode 03: Image-to-Image (Product Relighting & Surface Swap)
* **User Goal:** Take a flat white-background studio sneaker photo and place it into a moody wet-asphalt night ad without altering the sneaker design.
* **v2.1 Engine Output (I2I Edit Prompt):**
  > Keep the exact sneaker silhouette, stitching, sole geometry, colors, and brand details from the input image completely identical and unchanged. Place the sneaker resting firmly on rain-slicked dark urban asphalt at ground deck level. Replace the flat white lighting with dramatic 8:1 nocturnal lighting: a warm 3200K amber streetlamp rim grazing the heel and upper mesh from rear-left, balanced by a cool 7500K cyan neon reflection pooling across the wet pavement directly beneath the sole, with a crisp grounded contact shadow anchoring the outsole to the wet asphalt. Shallow 50mm T2.2 depth softening distant out-of-focus bokeh streetlights in the dark background.

---

## Example 08 — Mode 08: Reverse Engineer (Image-to-Prompt Forensic Decode)
* **Reference Analysis (Concept Behind It):** Uses *short-sided 20:80 framing* + *300mm telephoto compression* + *dirty foreground venetian blinds* to trigger instant surveillance paranoia.
* **Swappable Template Prompt:**
  > Cinematic 2.39:1 medium close-up captured through out-of-focus foreground dark venetian blind slats occupying the left 20 percent of the frame. Positioned tight against frame-right in 20:80 short-sided lead room, [YOUR SUBJECT IN COLOR-BOUND WARDROBE] looks tensely toward the right edge, brow furrowed, eyes darting off-axis. Hard 90-degree 4300K cool fluorescent side-key carves 12:1 contrast across the face while black negative fill swallows the shadow cheek. Shot on a 300mm telephoto lens at T2.8 compressing distant rain-streaked office windows right behind the shoulders, Kodak Vision3 500T fine organic grain, cool desaturated green-slate grade.

---

## Example 09 — Mode 09: Prompt Optimizer (Prompt Doctor)
* **Before (Broken Draft):** `"epic cinematic 14mm wide flattering glamour portrait of a woman in red dress, dark noir shadows, bright high-key beauty lighting, T1.4 blurry bokeh everything sharp, 8k masterpiece"`
* **Diagnostic Fixes Applied:**
  1. *Optical Conflict:* Removed `14mm` (causes nose caricature at close range) → `85mm` portrait prime.
  2. *Tonal Conflict:* Removed clash between `dark noir` and `high-key` → locked `6:1` sculpted prestige contrast.
  3. *DoF Conflict:* Removed `T1.4 blurry` + `everything sharp` → locked `T2.4` sharp face + creamy bokeh.
  4. *Attribute Bleed & Buzzwords:* Stripped `epic, cinematic, 8k, masterpiece`; bound color directly to `"matte crimson silk evening gown"`.
* **After (Upgraded Universal Prompt):**
  > Editorial 4:5 medium close-up framed cleanly from crown of head to mid-chest sternum, eye-level 5.5-foot camera. A woman in a matte crimson silk evening gown stands in a 45-degree contrapposto torso twist with head turned toward the lens, eyes anchored on the upper third line, subtle composed gaze. Softly defocused dark architectural gallery behind her in 40:60 negative space. Lit by a 4:30 Rembrandt diffused book-light at 6:1 contrast with black negative fill sculpting the shadow cheek and a warm 3200K hair kicker separating her silhouette. Shot on an 85mm portrait prime at T2.4 with circular bokeh, natural skin pores and crisp iris catchlights, medium-format editorial clarity.
