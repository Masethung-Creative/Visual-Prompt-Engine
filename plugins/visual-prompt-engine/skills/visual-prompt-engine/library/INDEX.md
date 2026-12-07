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
| 07 | `library/07-motion-video/` | `camera-rigs-physics-pacing.md`, `transitions-and-beats.md` | Directing video camera moves, trajectories, physics lag, 3-beat arcs, seamless transitions & loops |
| 08 | `library/08-audio-soundscape/` | `native-video-audio.md` | Writing native audio prompts (foley, ambience, dialogue cadence, music/no-music locks) for video models |

## Zone B — Craft, Mediums & Digital Design
| # | Pillar Folder | Files | Load When |
| :--- | :--- | :--- | :--- |
| 09 | `library/09-art-direction/` | `materials-wardrobe-sets.md`, `visual-communication-techniques.md`, `art-direction-thinking-360.md` | Specifying materials/textures/sets, conceptual visual rhetoric (12 named techniques), insight-to-Big-Idea thinking, visual lineage & 360° campaign scaling |
| 10 | `library/10-styles-mediums/` | `visual-mediums-styles.md` | Choosing live-action photo, 3D CGI (Octane/Unreal/Blender), illustration, vector, anime, stop-motion, mixed media |
| 11 | `library/11-typography-graphics/` | `text-packaging-overlays.md`, `text-rendering-reliability.md` | Rendering accurate in-image text, packaging labels, posters, title cards, HUD overlays — plus the five reliability levers (string length, glyph size, typeface class, contrast, orientation) and the generate-vs-composite decision |
| 12 | `library/12-ui-ux-digital/` | `ui-ux-digital-systems.md`, `web-heroes-and-bento.md`, `mobile-icons-mockups.md` | Creating Web/App UI visuals, SaaS heroes, bento grids, glassmorphism, 3D icons, device mockups, spatial UI, digital platform specs |

## Zone C — Strategy, Industries & Consistency
| # | Pillar Folder | Files | Load When |
| :--- | :--- | :--- | :--- |
| 13 | `library/13-ad-domains/` | `commercial-playbooks.md`, `luxury-beauty-fashion.md`, `food-tech-auto-social.md`, `enterprise-b2b-and-all-industries.md`, `corporate-office-and-business-terms.md` | Designing visuals for ANY industry (13 global B2B/enterprise verticals + 10 modern office/business environments + consumer advertising playbooks) |
| 14 | `library/14-creative-problem-solving/` | `brief-to-visual-strategy.md`, `ux-and-ad-frameworks.md`, `rationale-and-pitch-systems.md` | Auditing websites/ads, solving creative/UI-UX problems, writing 4-line art direction rationales & pitching 360° visual concepts |
| 15 | `library/15-consistency-continuity/` | `locks-and-controlnet.md` | Locking characters, brands, sets across multi-shot storyboards, or building ControlNet/ComfyUI stacks |
| 16 | `library/16-generation-risk/` | `failure-modes-and-mitigation.md` | Any frame containing hands, teeth, legible text, glass/refraction, mirrors, crowds, fur or dense mechanical detail — the 12-hazard risk register, risk stacking, and the mitigation ladder |

## Rules, Modes, Examples, Adapters & Custom
* **Modes (10):** `modes/01-problem-to-concept.md` through `modes/10-storyboard-sequence.md`
* **Worked Examples (10):** `examples/image-and-ui-examples.md` & `examples/video-and-storyboard-examples.md`
* **Rules:** `rules/compatibility.md`, `rules/prompt-grammar.md`, `rules/optical-translation-dict.md`, `rules/negative-and-exclusion-grammar.md`
* **Adapters:** `adapters/universal.md`, `adapters/platform-adapters.md`
* **User Extensions:** `custom/` (preserved automatically during `--update`)
