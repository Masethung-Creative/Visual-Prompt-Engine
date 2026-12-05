# Rules — Prompt Grammar, Token-Decay Ordering & Negatives (`rules/prompt-grammar.md`)

## 1. Left-to-Right Token-Decay Ordering (5 Attention Zones)
Earlier tokens carry the strongest structural weight across both CLIP and modern LLM/T5 encoders. Always lock **structure first, finish coat last**:

1. **Zone 1 (Tokens 1–20) — Container & Geometry Lock:** Medium/style + aspect ratio + shot scale + camera elevation/pitch/yaw + projection.
2. **Zone 2 (Tokens 21–55) — Hero Subject & Blocking:** Subject identity/product + color-bound material/wardrobe + pose/counter-torsion + expression/action.
3. **Zone 3 (Tokens 56–95) — 3-Plane Depth & Space:** Foreground anchor + Midground grid placement + Background environment + positive:negative space / UI safe zone.
4. **Zone 4 (Tokens 96–150) — Lighting, Atmosphere & Optics:** Key clock position + contrast ratio + negative fill + Kelvin split + haze/weather + lens mm + T-stop + shutter.
5. **Zone 5 (Tokens 150+) — Capture, Medium Craft & Color Grade:** Sensor/film stock (or 3D render engine / vector finish) + grain/halation + LUT/print curve + palette lock.

## 2. Syntactic Binding Laws (Zero Attribute Bleed)
* **Color-to-Noun Hard Binding:** Always attach color + material immediately before its noun (`"matte oxblood full-grain leather jacket"`, NEVER `"leather jacket ... oxblood tones"` which bleeds red onto the walls).
* **Spatial Prepositions as Anchors:** `"in the immediate blurred foreground"`, `"anchored on frame-left"`, `"receding behind the subject"`, `"reserved on the right half"`.
* **Hyphenate Compound Optical Concepts:** `low-angle`, `over-the-shoulder`, `split-diopter`, `blue-hour`, `frosted-glass`.
* **Isolate Multi-Subject Clauses:** Give each character or product its own sentence/semicolon clause so outfits and props never swap.
* **Affirmative Over Negative Description:** `"horizon cropped out, continuous dark slate surface"` beats `"no sky"`.
* **Physical Nouns Over Abstract Adjectives:** Replace `"cinematic moody lighting"` with `"4:30 Rembrandt key at 8:1 contrast, black negative fill on shadow cheek, 3200K warm practical vs 7500K cool window fill"`.

## 3. Targeted Subtractive Conditioning (Negatives)
Choose ONLY the negative groups relevant to the shot (never paste a 100-word generic block):
* **Framing & Optics:** `cropped feet, limbs sliced at joints, tangent edges, accidental Dutch tilt, wide-angle face distortion`
* **Render & Surface Realism:** `plastic skin, waxy CGI sheen, airbrushed pores, flat over-lit studio, clipped highlights, oversaturated HDR halos`
* **Anatomy:** `extra fingers, fused hands, asymmetrical pupils, broken wrists`
* **Digital / UI / Cleanliness:** `gibberish text, misspelled letters, watermark, signature, crooked borders, visual clutter, stock-photo fake smiles` *(omit `text/UI` when intentionally generating typography or UI screens!)*
