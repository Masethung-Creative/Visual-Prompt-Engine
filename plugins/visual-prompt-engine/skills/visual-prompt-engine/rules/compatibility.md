# Rules — Master Conflict & Compatibility Matrix (`rules/compatibility.md`)

Run this 6-group conflict audit **before** finalizing any prompt. Contradictory tokens force AI models to average them into flat, muddy mush.

## 1. Optical & Lens Conflicts
* **Macro + Extreme Wide:** Never combine `1:1 macro` with `extreme wide landscape` (unless explicitly specifying a wide macro probe lens).
* **Fisheye + Architectural Plumb / Flat Telephoto:** Curvilinear fisheye bows straight lines; never ask for `"straight plumb 2-point walls"` or `"compressed telephoto background"` at the same time.
* **T1.4 Razor Shallow DoF + Everything Tack-Sharp:** Pick ONE (or explicitly use a `split-field diopter` for dual-plane sharpness).
* **14mm–18mm Ultra-Wide + Flattering Glamour Close-Up:** Close-distance wide glass enlarges noses 300%; use `65–105mm` for flattering portraits.

## 2. Tonal & Lighting Conflicts
* **High-Key (`1.5:1–2:1`) + Noir Chiaroscuro (`16:1`):** Mutually exclusive contrast regimes.
* **Flat Ring-Light (`6:00`) + Deep Sculptural Shadows / Rembrandt:** A dead-frontal fill erases directional cheek shadows.
* **Cold `4500K` Plus-Green Fluorescent + Appetizing Food Ad:** Kills appetite appeal; use warm `3200K–5200K` + crisp backlight for food.

## 3. Geometric & Scale Conflicts
* **Low Pitch (`-40°`) + "Looking Down on Subject":** Opposite vertical directions.
* **Extreme Wide Shot (`5%` subject height) + Subtle Facial Micro-Expressions / Iris Fibers:** The face is too small in pixels to render iris detail.
* **Strict Symmetrical 1-Point Plumb Architecture + Dutch Tilt (`±25°`):** Choose either symmetry OR canted imbalance.

## 4. Anatomical & Framing Conflicts
* **Banned Joint Cut-Lines:** Never crop at ankles, kneecaps, groin, elbows, wrists, knuckles, chin-tip tangent, or hair-crown tangent. Move cuts to mid-shaft (mid-calf, mid-thigh, waist, sternum, collarbone, committed mid-forehead).
* **55° Nose-Tangent Yaw:** Never let nose tip barely graze far cheek outline—use `45°` or `65°+`.

## 5. Video Motion & Audio Conflicts
* **Competing Camera Moves:** Never combine 3 simultaneous moves (`dolly-in + whip-pan + crane-down`) in one 5s clip → pick ONE primary trajectory.
* **Overstuffed 5s Dialogue:** Never put >14 spoken words into a 5–6s video clip.
* **I2V Scene Contradiction:** Never redescribe a totally different outfit or room in Image-to-Video; animate ONLY motion, camera, lighting shifts, and physics.

## 6. UI/UX, Digital & Typography Conflicts
* **Busy High-Contrast Background Behind Copy Zone:** Never put glowing specular clutter or heavy film grain inside a reserved web/ad typography safe zone.
* **Tiny Paragraph Text in Wide Shots:** Keep in-image AI typography to 1–5 short quoted words in medium/close framing; otherwise reserve clean negative space with zero text.
* **Buzzword Redundancy:** Strip stacked empty synonyms (`"cinematic, epic, hyper-realistic, masterpiece, 8k, ultra detailed, trending on artstation"`)—replace with physical lens, light, and material truth.
