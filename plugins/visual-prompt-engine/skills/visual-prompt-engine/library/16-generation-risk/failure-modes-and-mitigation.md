# Pillar 16 — Generation Risk, Failure Modes & Mitigation (`16-generation-risk/failure-modes-and-mitigation.md`)

> **Level 1 Category — Which Requests Are Statistically Likely To Render Broken, And How Do You Phrase Around Them?**
> A prompt can be perfectly specified — every slot filled, every value measurable — and still produce an unusable frame, because certain *subjects* are intrinsically hard for diffusion and autoregressive image models to resolve.
> **The Visual Idea Behind It:** Model failure is not random. It concentrates in a small set of predictable structures: articulated extremities, small repeated features, legible symbols, refractive surfaces, and anything the training distribution saw mostly in one canonical pose. Treat these as **known hazards with known mitigations**, the way a cinematographer treats a mixed-colour-temperature room — you do not avoid the shot, you light for it.

---

## Part A — The Risk Register (12 High-Frequency Failure Modes)

Each entry gives the hazard, why the model struggles, and the **mitigation phrasing** that lowers the failure rate without abandoning the shot.

### R1 — Articulated Hands & Finger Count
* **Why it breaks:** Hands occupy few pixels, appear in near-infinite configurations, and self-occlude. The model averages plausible finger counts rather than committing to five.
* **Risk multiplier:** Hands *interacting with an object* (gripping, pouring, typing) are substantially harder than hands at rest.
* **Mitigation terms:** `"hands resting flat and fully visible, fingers separated and uncrossed"` · `"one hand only, in profile, thumb clearly separated"` · `"hands below the frame line"` · `"relaxed open palm, no object held"`
* **Lowest-risk alternative:** Crop at the sternum or collarbone so hands fall outside the frame entirely.

### R2 — Teeth, Open Mouths & Broad Smiles
* **Why it breaks:** Teeth are small, repeated, near-identical units — the same structural problem as fingers. Open-mouth smiles frequently render fused, extra, or misaligned teeth.
* **Mitigation terms:** `"closed-lip smile, relaxed mouth corners"` · `"soft neutral expression, lips together"` · `"gentle smile without visible teeth"`
* **When teeth are required:** Move to a wider shot scale so the mouth occupies fewer pixels, or specify `"natural slightly uneven teeth, soft specular highlight"` to steer away from a rendered-plastic row.

### R3 — Legible Text, Logos & Numerals
* **Why it breaks:** Text is symbolic, not photographic. Models approximate letterform *texture* rather than spelling. Failure rate rises steeply with string length.
* **Mitigation terms:** `"a short word in clean geometric sans-serif, high contrast against a plain panel"` · `"text occupying at least 15% of frame width"` · `"single word, uppercase"`
* **Hard rule:** Keep strings **under ~12 characters**. Beyond that, generate a clean empty label area and composite the text in post. See `library/11-typography-graphics/text-rendering-reliability.md`.

### R4 — Refractive & Transparent Materials
* **Why it breaks:** Glass, water, acrylic, and gemstones require the model to solve light transport it never explicitly learned — refraction, caustics, and correct background displacement.
* **Mitigation terms:** `"thick-walled clear glass with visible edge refraction against a simple gradient backdrop"` · `"frosted glass diffusing the background into soft tone"` · `"liquid fill line clearly defined at two-thirds height"`
* **Lowest-risk alternative:** Specify **frosted, satin, or tinted** rather than optically clear; back the subject with a plain surface so refraction errors have nothing complex to distort.

### R5 — Mirrors, Reflections & The Vanishing Photographer
* **Why it breaks:** A physically correct mirror must contain a consistent second view of the scene. Models produce reflections that disagree with the subject, or hallucinate a camera/figure that should be present but is not.
* **Mitigation terms:** `"reflection showing only the subject's shoulder and the far wall"` · `"shallow angled reflection, partially cropped"` · `"polished surface showing soft diffuse sheen rather than a sharp mirror image"`
* **Lowest-risk alternative:** Angle reflective surfaces away from the camera axis so they return light, not an image.

### R6 — Crowds, Repeated Faces & Background Figures
* **Why it breaks:** Secondary faces receive little attention budget and frequently render distorted, duplicated, or merged.
* **Mitigation terms:** `"background figures softly out of focus and turned away from camera"` · `"three distinct silhouettes at background depth, faces not visible"` · `"single subject, empty environment"`

### R7 — Fur, Hair Edges & Fine Strands
* **Why it breaks:** Strand-level detail sits at the resolution floor; edges smear into the background or clump into plastic sheets.
* **Mitigation terms:** `"hair edge separated by a rim kicker against a darker background"` · `"tied-back hair with a clean silhouette"` · `"short-pile fur with visible directional nap"`

### R8 — Symmetry Drift (Eyes, Ears, Paired Objects)
* **Why it breaks:** Bilateral features are generated semi-independently; eye colour, lid height, and earring placement drift apart.
* **Mitigation terms:** `"both eyes the same colour and lid height, symmetric catchlights at the same clock position"` · `"matching pair, identical in size and finish"`

### R9 — Limb Count & Joint Direction
* **Why it breaks:** Occluded or foreshortened limbs invite the model to invent an extra arm or bend a knee backwards.
* **Mitigation terms:** `"both arms fully visible and uncrossed"` · `"natural joint articulation, elbows bending forward"` · `"seated with legs together, feet flat on the floor"`

### R10 — Small Repeated Mechanical Detail
* **Why it breaks:** Keyboards, watch faces, control panels, and sprocket holes contain dense repeated units the model approximates rather than counts.
* **Mitigation terms:** `"control surface shown at an oblique angle, individual markings not legible"` · `"shallow depth of field softening the keyboard into texture"`

### R11 — Scale Coherence Between Objects
* **Why it breaks:** Without a reference, models render a product, a hand, and a room at mutually impossible sizes.
* **Mitigation terms:** `"the bottle standing 18 cm tall beside a standard 9 cm espresso cup for scale"` · `"object sized to fill one third of frame height"`

### R12 — Physically Impossible Lighting
* **Why it breaks:** The model matches *look* rather than simulating light, so shadows can fall toward the key and reflections can contradict the stated source.
* **Mitigation terms:** `"single key at 4:30, all cast shadows falling down and to camera left, consistent with that one source"` · `"no secondary shadow directions"`

---

## Part B — Risk Stacking (The Compounding Rule)

Risks do not add — they **multiply**. A request combining several hazards in one frame fails far more often than the individual rates suggest.

| Stacked Request | Hazards Present | Verdict |
| :--- | :--- | :--- |
| Hands gripping a clear glass bottle, smiling with teeth, legible brand text on the label | R1 + R2 + R3 + R4 | **Very high risk** — split into separate generations or composite |
| Portrait, closed lips, hands out of frame, matte packaging, plain backdrop | — | **Low risk** |
| Crowd scene with legible signage and a mirrored storefront | R3 + R5 + R6 | **Very high risk** — generate plate and sign separately |

**Practical rule:** when **three or more** hazards appear in a single frame, either reduce the shot (crop hands out, close the lips, frost the glass) or **split the image into separate generations and composite**. Say so plainly to the user rather than delivering a prompt that will burn their generation credits.

---

## Part C — The Mitigation Ladder (Apply In Order)

1. **Remove** — can the hazard leave the frame? (crop hands out, drop the text, empty the background)
2. **Simplify** — can it become a lower-risk variant? (frosted instead of clear, closed lips instead of a grin, one word instead of a sentence)
3. **Shrink** — can it occupy fewer pixels? (push the keyboard out of focus, move the crowd to background depth)
4. **Constrain** — can explicit phrasing pin the correct structure? (`"fingers separated and uncrossed"`, `"both eyes the same colour"`)
5. **Split** — generate the hazardous element separately and composite it.

Always prefer the **earliest** rung that still serves the brief. Removing a hazard costs nothing; constraining one costs words and still carries risk.

---

## Part D — Best Use Cases
Beauty and portrait work (R1, R2, R7, R8) · Product and packaging (R3, R4, R11) · Retail, architecture and automotive (R5, R6) · Technology and UI photography (R10) · Any multi-element commercial frame (Part B).

## Conflicts / Never Mix
Do not pair hazard-reducing phrasing with the hazard it removes — `"hands below the frame line"` contradicts `"fingers wrapped around the handle"`, and `"closed-lip smile"` contradicts `"laughing with visible teeth"`. Resolve to one before delivering.
