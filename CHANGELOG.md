# Changelog

All notable changes to this project are documented here.
Format: [Keep a Changelog](https://keepachangelog.com) · Versioning: [Semantic Versioning](https://semver.org)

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
