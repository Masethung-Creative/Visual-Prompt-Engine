# Rule — Negative & Exclusion Grammar (`rules/negative-and-exclusion-grammar.md`)

> **The Core Problem:** Telling a generative model *not* to do something is unreliable in positive prompt text. Phrases like `"no hands"` or `"without text"` introduce the very nouns you are trying to suppress, and many architectures weight the concept rather than its negation. The fix is to **describe the desired state affirmatively**, and to use a dedicated negative channel only where the platform genuinely provides one.

---

## Part 1 — The Affirmative Rewrite Rule (Default For All Platforms)

Never phrase an exclusion as an absence. Phrase it as a **present, describable condition**.

| Instead of (unreliable) | Write (reliable) | Why |
| :--- | :--- | :--- |
| `"no clutter"` | `"a clean unobstructed matte backdrop"` | Describes what occupies the space |
| `"no text"` | `"a blank unmarked surface"` | Gives the surface a positive state |
| `"no hands"` | `"cropped at the sternum"` | Names the actual frame decision |
| `"without harsh shadows"` | `"soft wraparound fill at a 2:1 ratio"` | Specifies the light that produces it |
| `"not blurry"` | `"crisp focus on the near eye"` | Points focus somewhere specific |
| `"no people"` | `"an empty room at first light"` | Describes the populated state as empty |
| `"don't make it cartoonish"` | `"documentary photograph on 35mm film"` | Selects a medium that excludes the alternative |
| `"no extra fingers"` | `"fingers separated and uncrossed, five clearly visible"` | Constrains the structure positively |

**The test:** if removing the word *no*, *not*, *without*, or *avoid* leaves a phrase that still describes something visible, the rewrite is correct.

---

## Part 2 — When A Real Negative Channel Exists

Some stacks accept a separate negative field that is genuinely processed as suppression rather than as prompt text. Use it **only there**, and keep it short and structural.

| Stack type | Negative channel | Guidance |
| :--- | :--- | :--- |
| Latent diffusion with a negative-prompt field | Dedicated input, processed separately | Effective; list artefact and quality terms, not composition |
| Node-based latent pipelines | Negative conditioning node | Same as above, with per-node weighting |
| Natural-language image and video models | **None** | Use affirmative rewrites exclusively |
| Flag-based syntax models | A `--no` style parameter | Accepts a short token list only |

**What belongs in a negative channel:** rendering artefacts and quality failures — `lowres, watermark, signature, jpeg artifacts, duplicate, deformed, extra limbs, text overlay`.

**What does not:** composition, framing, mood, or subject decisions. Those belong in the positive prompt as affirmative description. A negative channel is a quality filter, not a place to direct the shot.

---

## Part 3 — Exclusion By Selection

The strongest exclusions are not stated at all — they are implied by a positive choice that leaves no room for the unwanted outcome.

* **Medium selection:** `"editorial photograph on 35mm film"` excludes illustration, 3D render, and cartoon without naming any of them.
* **Shot-scale selection:** `"framed from the collarbone up"` excludes hands, feet, and wardrobe problems structurally.
* **Surface selection:** `"brushed anodised aluminium"` excludes glass refraction failure.
* **Depth selection:** `"background figures softly out of focus"` excludes malformed background faces.
* **Lighting selection:** `"a single key at 4:30"` excludes contradictory multi-source shadows.

Prefer this route whenever it is available. It costs no words, creates no conflicts, and cannot backfire by reintroducing the unwanted noun.

---

## Part 4 — The Exclusion Ladder (Apply In Order)

1. **Select it away** — choose a medium, scale, or material that structurally precludes the problem (Part 3).
2. **Describe the desired state** — affirmative rewrite (Part 1).
3. **Constrain explicitly** — positive structural constraints (`"five fingers clearly visible"`).
4. **Use the negative channel** — only for artefact and quality terms, only where one genuinely exists (Part 2).

---

## Part 5 — Conflicts & Cautions

* **Never** write an affirmative description and its negation in the same prompt (`"hands below the frame line"` with `"fingers wrapped around the cup"`). Resolve to one.
* **Never** put subject nouns in a negative channel that also appear in the positive prompt — this pulls the result in two directions and typically produces a muddied average.
* **Never** rely on a negative channel to fix a composition problem that the positive prompt caused. Fix the positive prompt.
* Keep negative channels **short**. Long negative lists dilute each term's influence and can distort colour and contrast globally.
