# Pillar 07 — Video Motion, Camera Rigs, Physics & Pacing (`07-motion-video/camera-rigs-physics-pacing.md`)

> **Level 1 Category — What Makes AI Video Look Directed Instead of "Floaty"?**
> AI video models drift or morph when given vague instructions like `"cool camera movement"` or `"zoom in and pan around."`
> **The Visual Idea Behind It:** Real cinema moves with **physical hardware weight, one clear primary camera trajectory per clip, and delayed cause-and-effect physics** (secondary motion lags slightly behind primary action!).
> **How Many Layers Exist?** **4 Motion Layers** — Physical Camera Rigs, Optical Moves, Subject & Environmental Physics, and Pacing/Transitions.

---

## Part A — Physical Camera Rigs & Spatial Trajectories (One Move Per Clip!)

> **Golden Video Rule:** Assign **ONE primary camera move** per 4–8 second clip. Combining competing moves (e.g., dolly + whip-pan + crane-down simultaneously) causes AI spatial drift and background warping.

| Camera Move | Physical Rig & Visual Idea | Exact Prompt Terms | Best Use Cases |
| :--- | :--- | :--- | :--- |
| **Locked-Off Tripod** | Zero camera motion; puts 100% power on subject micro-movement, rain, or steam | `"locked-off static tripod camera, zero camera drift; only the subject's eyes and falling rain move"` | Atmospheric loops, luxury product hero, UI hero backgrounds, deadpan comedy |
| **Slow Dolly-In (Push-In)** | Smooth track forward into subject — builds intimacy, realization, or awe | `"slow, steady motorized dolly push-in along a straight rail over 5 seconds toward the subject's face"` | Dramatic reveals, product packshots, emotional turning points |
| **Slow Dolly-Out (Pull-Back)** | Smooth retreat revealing hidden environment, isolation, or massive scale | `"smooth continuous dolly pull-back revealing the vast empty hall surrounding the lone figure"` | Plot twists, ending beats, architectural reveals |
| **Lateral Truck / Tracking Shot** | Slides parallel left-to-right or right-to-left keeping pace with walking/driving subject | `"smooth chest-high Steadicam lateral tracking shot moving right-to-left parallel to the walking subject"` | Fashion walks, automotive side profiles, dialogue walk-and-talks |
| **360° / 90° Arc Orbit** | Circles subject at a constant fixed radius — iconic heroism & 3D product showcase | `"smooth 90-degree circular camera orbit around the watch at a constant 2-foot radius, horizon locked level"` | Luxury product 3D reveal, hero power moments, food hero |
| **Crane / Jib Boom Up or Down** | Vertical sweep rising from close detail to grand aerial overview (or plunging down) | `"fluid crane boom rising smoothly from eye-level up to a high 45-degree overhead reveal"` | Commercial openers, epic endings, crowd reveals |
| **Handheld Organic Breath** | Subtle shoulder-rig micro-float — documentary immediacy, urgency, intimacy | `"subtle handheld shoulder-rig micro-movement following the subject with realistic human weight"` | Documentary, gritty drama, UGC-style social ads |
| **Whip Pan / Swish Pan** | Ultra-fast horizontal blur linking Beat A to Beat B with kinetic snap | `"rapid horizontal whip-pan from left to right with crisp directional motion blur landing cleanly on the product"` | Viral reels transitions, comedy timing, energetic ad cuts |
| **FPV / Micro-Drone Fly-Through** | Agile continuous glide threading through doorways, arches, or tight spaces | `"fluid continuous FPV drone glide weaving smoothly through the glass lobby toward the centered vehicle"` | Real estate, automotive, high-energy brand films |

---

## Part B — Optical In-Shot Moves
* **Rack Focus (Pull Focus):** `"smooth 1.5-second rack focus shifting critical sharpness from the blurred foreground glass rim onto the subject's eyes in midground"`.
* **Vertigo Dolly-Zoom:** `"simultaneous forward dolly push and wide optical zoom-out locking the subject's scale while the corridor stretches behind them"`.
* **Crash / Snap Zoom:** `"abrupt 0.3-second telephoto snap-zoom punching straight onto the character's stunned expression"`.

---

## Part C — Physical Causality, Secondary Motion & Anti-Float Rules

> **The Visual Idea Behind Physics Lag:** Synthetic AI motion looks fake when everything moves at the exact same instant. Specify **sequential cause-and-effect + secondary lag**!

* **Cause → Reaction Lag:** `"a gust of wind lifts the coat hem half a second before loose strands of hair sweep across her cheek"`.
* **Weight & Inertia:** Specify mass (`"heavy leather door swinging slowly on brass hinges"`, `"thick velvety espresso crema curling gently"`, `"microscopic ice cubes settling with slight buoyant bob"`).
* **Micro-Life in Static Scenes:** Keep stills alive without breaking composition (`"gentle breath mist rising in cold air"`, `"soft dust motes drifting lazily through the sunbeam"`, `"subtle specular glint rolling slowly across the watch bezel"`).
* **Avoid:** Do NOT describe 5 simultaneous plot twists in one 5-second clip. Design **1 clear visual beat** (or a clean 2-beat arc: `0–2s setup → 2–5s payoff`).

---

## Part D — Pacing, Temporal Beats & Start-to-End Transitions
* **Beat-Timed Prompting:** Structure T2V/I2V prompts chronologically: *Opening anchor (`0–2s`) → Primary motion/transformation (`2–4s`) → Settling hero end-frame (`4–6s`)*.
* **Speed Ramp:** `"real-time 24fps sprint ramping smoothly into crisp 120fps slow-motion as water droplets suspend mid-air, then snapping back to real-time"`.
* **Seamless Transitions (Start-to-End Frame):** *Match-Cut* (spinning wheel → spinning watch dial) • *Wipe Occlusion* (foreground pillar passes lens revealing new scene) • *Light-Flash Bridge* • *Continuous Zoom Morph*.
