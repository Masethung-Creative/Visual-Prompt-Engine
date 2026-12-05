# Changelog

All notable changes to this project are documented here.
Format: [Keep a Changelog](https://keepachangelog.com) · Versioning: [Semantic Versioning](https://semver.org)

## [2.3.0] — 2026-12-05

### Added
- **All Global Industries & Corporate/Office Visual Dictionaries (`library/13-ad-domains/`):**
  - `enterprise-b2b-and-all-industries.md` — 12 global industry verticals (Corporate/B2B, Finance/Banking/Fintech, Healthcare/MedTech, Education/EdTech, Manufacturing/Robotics, Logistics/Aviation/Maritime, Energy/CleanTech, Real Estate/Hospitality, Retail/FMCG, Media/Gaming/Sports, AgTech/Climate, Government/CSR).
  - `corporate-office-and-business-terms.md` — 10 modern office & workspace environments + 10 cliché-free business visual scenarios (executive headshots, boardrooms, investor decks, annual reports, careers, webinars, cybersecurity, global presence).
- **Deepened Recursive Material & Typography Trees:**
  - Expanded `library/09-art-direction/materials-wardrobe-sets.md` into 6 Material Families → 30 explicit sub-types with copyable prompt terms + 4 Wardrobe systems + 6 Set/Office worlds + 5 Weather states.
  - Expanded `library/11-typography-graphics/text-packaging-overlays.md` into 5 Applications → 18 explicit sub-types with copyable prompt leaves.
- **Automated Depth & Term-Count Auditing (`vpe.py audit` + Explorer Counts):** Added `scripts/vpe.py audit` to report files, KB, sections, terms, and copyable prompt leaves per pillar, and surfaced live section & prompt-term counts inside the GitHub Pages Taxonomy Explorer (`docs/index.html`).

## [2.2.0] — 2026-12-05

### Added
- **Deep Conceptual Art Direction System (`library/09-art-direction/`):**
  - `visual-communication-techniques.md` — 12 named visual rhetoric & meaning-making techniques across 3 families: Semantic/Infer (*Form Substitution, Contextual Metaphor, Semantic Compounding, Scale Disparity, Visual Shorthand, Visual Quotation*), Attention/Differentiation (*Chromatic Pop-Out, Iconic Silhouette, Stage-Within-a-Stage*), and Anti-AI Craft Honesty (*Visible Facture, Process-as-Aesthetic, Radical Restraint*).
  - `art-direction-thinking-360.md` — End-to-end Art Direction thinking pipeline (*Human Truth/Insight Mining → Idea Sizing & Anti-Literal Metaphors → Silent Hero Proof Test → 360° Campaign Touchpoint Matrix → Visual Lineage & Visual Chef Ingredient Method*).
- **Creative Rationale & Pitch Systems (`library/14-creative-problem-solving/rationale-and-pitch-systems.md`):** 4-Line Art Direction Rationale framework + 4 presentation deck visual asset playbooks (Quick Pitch, Full 360° Pitch, Production/Vendor Brief, Iteration Deck).
- **Upgraded Mode 01 & 35-Entry Telemetry Dictionary:** Integrated Art Direction Rationale and 360° scaling directly into `modes/01-problem-to-concept.md`, and expanded `rules/optical-translation-dict.md` from 30 to 35 entries with 5 Conceptual Art Direction telemetry mappings.

## [2.1.0] — 2026-12-05

### Added
- **Deepened Modern Pillars:** Expanded `07-motion-video` (`transitions-and-beats.md`), `12-ui-ux-digital` (`web-heroes-and-bento.md`, `mobile-icons-mockups.md`), `13-ad-domains` (`luxury-beauty-fashion.md`, `food-tech-auto-social.md`), and `14-creative-problem-solving` (`ux-and-ad-frameworks.md`) to match the recursive depth of the cinema pillars (`29` pillar files total).
- **10 Gold-Standard Worked Examples (`examples/`):** Calibrated Before → After benchmarks covering all 10 Modes (`examples/image-and-ui-examples.md` and `examples/video-and-storyboard-examples.md`).
- **Upgraded Engine CLI (`scripts/vpe.py`):**
  - `vpe.py lint "<prompt>"` — automated prompt scorer (0–100) detecting buzzword spam, optical/tonal/geometric conflicts, banned joint cuts, competing video camera moves, and missing visual slots.
  - `vpe.py check-update` — checks local version against GitHub and prints exact update commands.
  - `vpe.py build-catalog` — generates `docs/catalog.json` automatically from the live library.
- **Interactive Taxonomy Study Explorer (`docs/index.html`):** Zero-backend GitHub Pages web app to browse all 15 pillars, 10 modes, 30-entry dictionary, 10 worked examples, copy prompt terms in 1 click, and run the live browser prompt linter.

## [2.0.0] — 2026-12-05

### Added
- **15 Concept-First Library Pillars (`library/`):** Migrated and deduplicated all cinema/optics knowledge into modular progressive-disclosure pillars, and added 8 new modern pillars:
  - `07-motion-video` (physical camera rigs, trajectories, physics lag, pacing)
  - `08-audio-soundscape` (native video audio: room tone, foley, dialogue cadence, music/no-music locks)
  - `09-art-direction` (tactile materials, surface micro-textures, wardrobe, sets, weather)
  - `10-styles-mediums` (live-action, 3D CGI, stylized 3D/clay, illustration/vector, anime, ArchViz, mixed media)
  - `11-typography-graphics` (in-image text rendering, luxury packaging labels, posters, title cards, HUDs)
  - `12-ui-ux-digital` (SaaS web heroes, bento grids, glassmorphism, 3D icons, device mockups, spatial UI, digital platform safe zones)
  - `13-ad-domains` (8 commercial playbooks: luxury, product packshot, food/beverage, fashion/beauty, automotive, tech, architecture, social ads)
  - `14-creative-problem-solving` (user-centric brief decoder, problem-to-visual strategy, 3-angle A/B creative concept generator)
- **All 10 Dedicated Mode Playbooks (`modes/`):** Problem-to-Concept, Text-to-Image, Image-to-Image/Relight, Text-to-Video, Image-to-Video, Start-to-End Frame, Video-to-Video, Reverse Engineering (Image/Video-to-Prompt), Prompt Optimizer, and Multi-Shot Storyboarding.
- **Rules & Universal Adapters (`rules/`, `adapters/`):** Expanded 30-entry Emotion/Intent-to-Telemetry Dictionary, 6-group Compatibility Matrix, Token-Decay Grammar, Zero-Custom Universal Core, and optional platform adapters.
- **4-Level Concept-First Schema (`TERM_SCHEMA.md`)** + **`custom/` user extension folder** (preserved automatically across updates).
- **Zero-Dependency Python CLI (`scripts/vpe.py`):** `validate`, `search`, `list`, and `info` commands integrated into GitHub Actions CI.
- **Antigravity Support & Safe Updater:** Added native `plugins/visual-prompt-engine/plugin.json`, `version.json`, and `--agent antigravity` + `--update` / `-Update` flags in `install.sh` and `install.ps1`.

### Changed
- Replaced giant monolithic `references/stage1–3.md` files with cleanly separated, deduplicated progressive-disclosure pillar files under `library/`.
- Upgraded `SKILL.md` into a concise v2.0 router supporting all 10 modes, 15 pillars, study mode, and gap capture.

## [1.0.0] — 2026-11-05

### Added
- `visual-prompt-engine` skill: 8-slot syntax matrix, emotion-to-optics dictionary, token-decay assembly, conflict checks, platform formats, continuity locks, ControlNet recipes.
- Stage 1–3 cinematography reference taxonomies.
- One-command installers for macOS/Linux (`install.sh`) and Windows (`install.ps1`), supporting Claude Code, Codex and GitHub Copilot.
- Claude Code plugin marketplace manifest.
- GitHub Actions: structure validation and automatic `.skill` release builds.
