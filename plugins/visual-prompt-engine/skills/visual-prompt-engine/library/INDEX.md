# Visual Prompt Engine — Master Taxonomy Index (15 Pillars)

Use this index for **progressive disclosure**: read only the pillar files needed for the user's brief.

## Zone A — Cinematic & Visual Core
| # | Pillar Folder | Files | Load When |
| :--- | :--- | :--- | :--- |
| 01 | `library/01-shots/` | `wide-shots.md`, `medium-shots.md`, `close-up-shots.md`, `coverage-and-framing.md` | Choosing shot scale (18 steps), multi-subject ratios, editorial coverage, cut-lines, aspect ratios |
| 02 | `library/02-angles/` | `pitch-elevation-yaw.md`, `roll-horizon-perspective.md` | Choosing camera pitch, physical height, yaw/counter-torsion, Dutch roll, horizon splits, vanishing points |
| 03 | `library/03-camera-lens/` | `focal-length-compression.md`, `glass-anamorphic-filters.md`, `aperture-bokeh-shutter.md` | Choosing focal length (4–2000mm), lens families, anamorphic, filters, T-stop/DoF, bokeh, shutter & FPS |
| 04 | `library/04-composition/` | `grids-vectors-space.md`, `depth-gestalt-continuity.md` | Choosing grids, gaze/lead room, ad-copy negative space, FG/MG/BG Z-depth, Gestalt hierarchy, continuity |
| 05 | `library/05-lighting/` | `rigs-ratios-geometries.md`, `quality-volumetrics-relight.md` | Choosing light rigs, contrast ratios/IRE zones, facial & product light geometries, haze, god-rays, relighting |
| 06 | `library/06-color-grading/` | `color-sensor-film-lut.md` | Choosing Kelvin splits, color harmonies, sensor gates, film stocks, LUTs & print emulation |
| 07 | `library/07-motion-video/` | `camera-rigs-physics-pacing.md` | Directing video camera moves, trajectories, subject physics/lag, speed ramps, start-to-end transitions |
| 08 | `library/08-audio-soundscape/` | `native-video-audio.md` | Writing native audio prompts (foley, ambience, dialogue cadence, music mood) for video models |

## Zone B — Craft, Mediums & Digital Design
| # | Pillar Folder | Files | Load When |
| :--- | :--- | :--- | :--- |
| 09 | `library/09-art-direction/` | `materials-wardrobe-sets.md` | Specifying physical surface textures, materials, wardrobe, props, environments, weather |
| 10 | `library/10-styles-mediums/` | `visual-mediums-styles.md` | Choosing live-action photo, 3D CGI (Octane/Unreal/Blender), illustration, vector, anime, stop-motion, mixed media |
| 11 | `library/11-typography-graphics/` | `text-packaging-overlays.md` | Rendering accurate in-image text, packaging labels, posters, title cards, HUD overlays |
| 12 | `library/12-ui-ux-digital/` | `ui-ux-digital-systems.md` | Creating Web/App UI visuals, SaaS heroes, bento grids, glassmorphism, 3D icons, device mockups, spatial UI, digital platform specs |

## Zone C — Strategy, Industries & Consistency
| # | Pillar Folder | Files | Load When |
| :--- | :--- | :--- | :--- |
| 13 | `library/13-ad-domains/` | `commercial-playbooks.md` | Designing Luxury/Perfume, Product Hero, Food/Beverage, Fashion, Automotive, Tech/SaaS, Architecture, or Social Ads |
| 14 | `library/14-creative-problem-solving/` | `brief-to-visual-strategy.md` | Solving open-ended creative, marketing, or UI/UX problems before generating prompts |
| 15 | `library/15-consistency-continuity/` | `locks-and-controlnet.md` | Locking characters, brands, sets across multi-shot storyboards, or building ControlNet/ComfyUI stacks |

## Rules, Modes, Adapters & Custom
* **Modes:** `modes/01-problem-to-concept.md` through `modes/10-storyboard-sequence.md`
* **Rules:** `rules/compatibility.md`, `rules/prompt-grammar.md`, `rules/optical-translation-dict.md`
* **Adapters:** `adapters/universal.md`, `adapters/platform-adapters.md`
* **User Extensions:** `custom/` (preserved automatically during `--update`)
