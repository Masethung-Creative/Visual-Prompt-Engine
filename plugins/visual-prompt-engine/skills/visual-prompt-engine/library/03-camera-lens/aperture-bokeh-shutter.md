# Pillar 03 — Aperture, Bokeh Geometry, Shutter & Frame Rate (`03-camera-lens/aperture-bokeh-shutter.md`)

> **Level 1 Category — What Do Aperture, Bokeh, Shutter & Frame Rate Control?**
> These four parameters control **what is sharp vs. blurred in space (Depth of Field)** and **how crisp vs. smeared motion looks in time (Temporal Cadence)**.
> **The Visual Idea Behind It:** Shallow focus whispers *"look ONLY here"*; deep focus says *"every plane in this room matters"*. Crisp fast shutter feels tense and visceral; 180° shutter feels like real cinema; slow shutter feels like memory, speed, or intoxication.

---

## Part A — Aperture Scale (`T-Stops` & Depth-of-Field Tiers)

*(`f-stop` = geometric ratio; `T-stop` = true transmitted cinema light. Near-to-far DoF splits `1/3` in front : `2/3` behind, shifting to `50:50` at 1:1 macro.)*

| Tier | Aperture | Sharp Plane Depth | Visual Idea & Exact Prompt Terms |
| :--- | :--- | :--- | :--- |
| **Hyper-Fast** | `T0.75 – T1.2` | `< 2 cm` (eyelashes only) | Dreamy Kubrick candlelight glow, zero background structure: `"shot wide open at T1.0 with paper-thin millimeter focus locked on the near iris"` |
| **High-Speed Isolation** | `T1.4 – T2.0` | `2–15 cm` | Creamy melted background, effortless luxury/romantic subject pop: `"shallow T1.4 depth of field melting the background into soft luminous bokeh"` |
| **Narrative Sweet Spot** | `T2.2 – T4.0` | `15 cm – 1 m` | **Global cinema & product workhorse (`T2.8`)** — entire face or product tack-sharp with readable soft context: `"balanced T2.8 cinema focus keeping full face sharp against softly blurred environment"` |
| **Group & Action** | `T4.5 – T8.0` | `1 m – 5 m` | OTS 2-shots, fight choreography, architectural interiors: `"T5.6 medium-deep focus keeping both foreground and midground action legible"` |
| **Deep Focus / Hyperfocal** | `T11 – T16` | `1 ft – Infinity` | Citizen Kane multi-plane staging, grand landscapes, product flats: `"T11 deep-focus optical clarity keeping foreground, midground, and distant horizon equally sharp"` |
| **Diffraction / Sunstar** | `T22 – f/45` | Macro / Starburst | Required for macro probe lenses OR produces crisp 14–18 point sunstars on point lights |

* **Conflict Rule:** Never write `"T1.4 razor-thin bokeh"` alongside `"crisp sharp distant city details"` unless using a **split-diopter**.

---

## Part B — Bokeh Geometry & Out-of-Focus Signature

> **The Visual Idea Behind Bokeh Shape:** Out-of-focus specular highlights carry subliminal era and genre cues—round = modern luxury, tall oval = Hollywood widescreen, hexagonal = 1970s retro, swirly = dreamlike surrealism.

* **Iris Shapes:** Perfect Circular (`15–18` rounded blades or wide-open) • Octagonal (`8` blades, 70s/80s primes) • Hexagonal (`6` blades, retro) • Sawtooth/Ninja-Star.
* **Anamorphic & Edge Shapes:** **2:1 Vertical Oval Bokeh** (2× anamorphic) • **Cat's-Eye Corner Bokeh** (lemon-shaped at edges) • **Petzval Swirly Vortex** (spinning edges).
* **Disc Texture:** **Creamy Apodized/Gaussian** (smooth edge fade) • **Soap-Bubble Rim** (bright outline, vintage) • **Donut/Ring** (mirror lens).
* **Optical Imperfections (Use Selectively for Authenticity):**
  * *Spherical Aberration:* Soft dreamy glow over sharp core at wide open.
  * *Chromatic Aberration (LoCA / TCA):* Subtle magenta/green bokeh fringing or edge color split (breaks fake sterile CGI look when kept subtle!).
  * *Flares:* Horizontal anamorphic streak • Spherical polygonal ghosting chain • Veiling glare (lifted milky blacks from off-axis sun) • Rainbow ring flare • Stopped-down sunstars.

---

## Part C — Shutter Angle & Motion-Blur Physics (24fps Baseline)

| Shutter Angle | Speed (at 24fps) | Visual Idea & Exact Prompt Terms |
| :--- | :--- | :--- |
| **`11°–45°` Staccato Combat** | `1/768s – 1/192s` | Hyper-crisp frozen debris, sparks, droplets; visceral *Saving Private Ryan* tension: `"45-degree crisp staccato shutter freezing flying dust and droplets with razor clarity"` |
| **`90°` Crisp Action** | `1/96s` | Heightened martial arts, sports, product splash clarity: `"90-degree fast shutter keeping rapid motion edges crisp"` |
| **`180°` Classical Cinema** | `1/48s` | **Natural human-eye motion blur** — default for narrative film & video: `"natural 180-degree cinematic motion blur"` |
| **`270°–360°` Dream Drag** | `1/32s – 1/24s` | Creamy smeared motion trails, intoxication, kinetic speed: `"360-degree wide-open shutter with flowing painterly motion trails"` |
| **Step-Printed Slow Shutter** | `1/4s–1/8s` at `6–12fps` | Wong Kar-wai neon romantic ghosting: `"step-printed slow-shutter motion drag trailing neon light across the frame"` |
| **Rear-Curtain Flash Sync** | Long exp + end flash | Sharp frozen subject with motion streaks trailing *behind* them (high-energy nightlife/sports/auto ads). |

---

## Part D — Capture Frame Rates & Temporal Cadence (For Video)

* **Timelapse / Hyperlapse (`0.1–4fps`):** Hours of clouds/traffic streaking across seconds.
* **Stepped Animation (`8–12fps`, "On Twos/Threes"):** Tactile *Spider-Verse* / stop-motion aesthetic.
* **Undercranked Kinetic (`16–22fps`):** Subtle *Mad Max* punch or archival Super-8 acceleration.
* **Theatrical Standard (`24fps`):** Global cinema baseline (`25fps` PAL / `30fps` commercial broadcast).
* **Hero Weight (`36–48fps`):** Subtle `1.5×–2×` slow-motion giving wardrobe/hair majestic weight.
* **Action Slow-Mo (`96–120fps`):** `4×–5×` martial arts impacts, splashes, sparks, hair whips.
* **Phantom High-Speed (`240–1000fps+`):** Frozen liquid crowns, coffee pours, shattering glass, tabletop food/drink commercials!
* **In-Shot Speed Ramp (`24fps → 120fps → 24fps`):** Real-time build → hyper-slow apex → snap impact.
