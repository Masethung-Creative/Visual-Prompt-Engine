# Pillar 11b — Text Rendering Reliability (`11-typography-graphics/text-rendering-reliability.md`)

> **Level 1 Category — How Do You Get Letters To Actually Spell The Word?**
> Specifying beautiful typography is a design problem; getting a generative model to render **correctly spelled, correctly kerned, legible glyphs** is a separate engineering problem with its own rules.
> **The Visual Idea Behind It:** Image models learn letterforms as *texture*, not as symbols with meaning. They reproduce the visual rhythm of writing without a spell-checker. Every reliability technique below works by making the text **shorter, larger, simpler, and more isolated** — reducing the number of independent glyph decisions the model must get right in a row.

---

## Part A — The Five Reliability Levers

### 1. String Length (The Dominant Factor)
Failure probability compounds per character. Each additional glyph is another chance to drift.

| Length | Reliability | Guidance |
| :--- | :--- | :--- |
| 1–6 characters | **High** | Safest zone — single words, short brand marks, numerals |
| 7–12 characters | **Moderate** | Usually workable with the other four levers applied |
| 13–20 characters | **Low** | Expect retries; consider compositing |
| 20+ characters / sentences | **Very low** | Generate an empty panel and add the text in post |

* **Prompt terms:** `"a single uppercase word"` · `"one short line of text, under ten characters"`

### 2. Glyph Size In Frame
Text occupying a larger share of the frame receives more attention budget and more pixels per letter.
* **Target:** the text block should span **at least 15% of frame width**; below ~8% letterforms degrade into decorative noise.
* **Prompt terms:** `"the word set large across the centre third of the frame"` · `"oversized display lettering filling the upper half"`

### 3. Typeface Class
Simple, geometric, high-x-height faces render far more reliably than decorative ones.

| Class | Reliability | Notes |
| :--- | :--- | :--- |
| Geometric / grotesque sans | **Highest** | Even strokes, closed shapes, minimal ambiguity |
| Slab serif | High | Heavy uniform strokes survive resolution loss |
| Transitional serif | Moderate | Fine hairlines and serifs smear at small sizes |
| Script / handwritten | **Lowest** | Connected strokes invite invented letterforms |
| Blackletter / decorative | **Lowest** | Avoid unless the lettering is intentionally illegible texture |

* **Prompt terms:** `"clean geometric sans-serif, uniform stroke weight, generous letter spacing"`

### 4. Contrast & Isolation
Letters need a quiet, flat field behind them. Text over busy imagery blends and deforms.
* **Prompt terms:** `"dark lettering on a flat cream panel, nothing else within the panel"` · `"text on an unobstructed solid field with clear margin on all sides"`
* **Avoid:** text laid directly over texture, foliage, crowds, or gradients with similar tone.

### 5. Orientation & Surface
Flat, front-parallel text is the most reliable. Curves, perspective, and wrapping multiply difficulty.
* **Reliability order:** flat front-parallel → slight perspective → cylindrical wrap (bottle, can) → crumpled or draped surface.
* **Prompt terms:** `"label facing the camera square-on, no perspective skew"`

---

## Part B — Where Text Lives In The Prompt

Bind the string tightly to its surface and isolate it in its own clause. Diffuse mentions scatter letterforms across the frame.

* **Reliable pattern:** `[surface] carrying the single word "[WORD]" in [typeface class], [colour] on [background colour], [size in frame]`
* **Worked example:** `"a matte cream label carrying the single word BLOOM in clean geometric sans-serif, deep green on cream, spanning two-thirds of the label width"`
* **Unreliable pattern:** scattering `"with branding"`, `"some text"`, `"a logo"` across several sentences without naming the string or its surface.

---

## Part C — The Composite Decision

Choose deliberately between generating text and adding it afterwards.

| Generate the text when | Composite in post when |
| :--- | :--- |
| String is under ~12 characters | String is a sentence, paragraph, or legal copy |
| Text is the hero and must sit in scene light | Exact brand typeface is contractually required |
| Approximate letterforms are acceptable | Spelling must be guaranteed |
| One short word on a flat surface | Text wraps a curved or irregular surface |

**When compositing, generate the plate for it:** `"a clean empty matte label panel with even lighting and no lettering, reserved for type"` — then set the real type over it. This is standard commercial practice, not a workaround.

---

## Part D — Numerals, Units & Symbols
Digits fail at least as often as letters, and carry higher stakes — a wrong price or dosage is worse than a wrong word.
* Keep numerals **under four digits**; never generate prices, phone numbers, dates, or measurements that must be accurate.
* **Prompt terms:** `"a large two-digit numeral, high contrast, centred"`
* **Hard rule:** any number with real-world consequence is composited, never generated.

---

## Part E — Best Use Cases
Packaging and label design · Poster and title-card work · Signage and storefronts · App and UI mockups (pair with `12-ui-ux-digital/`) · Book and album covers.

## Conflicts / Never Mix
Do not combine `"script lettering"` with `"guaranteed legibility"` · do not combine long copy with small in-frame text size · do not request `"photorealistic small print"` — fine print is illegible by definition at generation resolution, so specify a reserved empty area instead.
