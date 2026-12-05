# Adapters — Optional Model-Specific Syntax (`adapters/platform-adapters.md`)

Only output a platform-specific block when the user asks for that tool (or asks for multi-platform variants). Always translate FROM the Universal Core—never contradict it.

## 1. Midjourney (v6.1 / v7+)
* **Style:** Dense comma-separated descriptive clauses in Zone 1→5 order, followed by flags at the end.
* **Key Parameters:** `--ar <W:H>` • `--style raw` (higher prompt fidelity, less default MJ gloss) • `--stylize 50–150` (lower = stricter obedience) • `--chaos 0–10` • `--no <3–6 targeted exclusions>` • `--cref <url> --cw 0–100` (character lock) • `--sref <url> --sw 0–1000` (style lock).
* **Multi-Prompt Weights:** `hero subject::2 background::0.8` (use sparingly).

## 2. Flux (Dev / Pro / Kontext) & Imagen 3 / 4 & GPT-Image & Ideogram
* **Style:** Use the **Universal Natural Language** prose directly! These encoders use LLM/T5 text understanding—full grammatical sentences beat comma tag-soup every time.
* **Typography (Ideogram / Imagen / GPT-Image):** Wrap exact target words in double quotes (`reading "AURELIA"`) and specify font weight, finish, and surface alignment.
* **Flux Kontext (I2I Edit):** State explicitly what **changes** AND what stays **identical** (`"Keep the subject's face, pose, and charcoal coat identical; replace the studio background with..."`).

## 3. Stable Diffusion / SDXL / ComfyUI
* **Style:** Structured tag clauses in Zone 1→5 order; subtle emphasis `(key phrase:1.2)` or de-emphasis `(secondary:0.8)` — **never exceed `1.5`** (burns contrast and breaks anatomy).
* **Separate Negative Prompt:** Pull targeted groups from `rules/prompt-grammar.md`.
* **Recommended Defaults:** `CFG 4.5–7` (SDXL) or `CFG 1.0 + FluxGuidance 3.5` (Flux), `25–35 steps`, `DPM++ 2M Karras` / `Euler`, fixed seed for iteration, prompt scheduling `[layout:detail:0.4]`.

## 4. Video Generators (Veo 3+, Sora, Kling, Runway Gen-4, Luma, Pika)
* **Golden Rule:** Keep visual description crisp (frame-one anchor), assign **ONE physical camera rig trajectory**, specify **sequential cause-and-effect motion**, and add a dedicated **Audio block** (for Veo/Sora/Kling native audio).
* **For I2V (Image-to-Video):** Strip out static appearance descriptions already visible in the input image—focus 85% of tokens on **camera move + subject motion + lighting/atmospheric evolution + physics lag**.
* **Structure:**
  * `Visual / Frame 1:` (T2V only)
  * `Camera Move:` (single physical trajectory + duration/speed)
  * `Subject & Environment Motion:` (1–2 sequential physical beats)
  * `Cadence & Shutter:` (e.g., `24fps, 180° shutter` or `120fps slow-motion`)
  * `Audio:` (ambience + foley + short dialogue or `"no background music"`)
