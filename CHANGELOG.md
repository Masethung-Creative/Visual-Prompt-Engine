# Changelog

All notable changes to this project are documented here.
Format: [Keep a Changelog](https://keepachangelog.com) · Versioning: [Semantic Versioning](https://semver.org)

## [2.6.0] — 2026-12-07

### Added
- **Pillar 16 — Generation Risk, Failure Modes & Mitigation (`library/16-generation-risk/`):** a 12-entry risk register covering the structures that fail even in a well-specified prompt — hands interacting with objects, visible teeth, legible text and numerals, refractive and transparent materials, mirrors and reflections, crowds and background faces, fur and fine hair edges, symmetry drift, limb count, dense mechanical detail, scale coherence, and impossible lighting. Each entry explains why the structure breaks, gives mitigation phrasing, and names a lower-risk alternative. Includes the **risk-stacking rule** (hazards multiply rather than add) and a five-rung **mitigation ladder** (remove → simplify → shrink → constrain → split).
- **Risk Freedom — a seventh scoring category (weight 0.12):** every unmitigated hazard multiplies the category by 0.72, and **three or more hazards in one frame trigger a ×0.70 hard gate**. A prompt stacking hands, teeth and legible text previously scored 96 and was released; it now scores 62 and is held, with each hazard named and its fix given.
- **Text Rendering Reliability (`library/11-typography-graphics/text-rendering-reliability.md`):** the five levers that decide whether glyphs render correctly — string length, glyph size in frame, typeface class, contrast and isolation, and orientation — with a reliability table per lever, the generate-versus-composite decision, and a hard rule that any number with real-world consequence is composited rather than generated.
- **Negative & Exclusion Grammar (`rules/negative-and-exclusion-grammar.md`):** the affirmative-rewrite rule with a translation table, guidance on which stacks have a real negative channel and what belongs in it, **exclusion by selection** (choosing a medium, scale or material that structurally precludes the problem), and a four-rung exclusion ladder.
- **`portable-mini.md` — a third portable build (~3,400 characters)** for instruction boxes that cannot hold the core build.

### Fixed
- **Portable builds were measured in bytes against character limits.** Host limits are counted in characters, and the files contain multi-byte punctuation, so the check was wrong in the stricter direction. All limits are now character-based and enforced per variant, and `build-portable` exits non-zero if any build exceeds its host's limit.
- **The Gemini guide pointed Gem users at a build that does not fit.** A Gem instruction box holds roughly 4,000 characters while the core build is ~7,900, so it would have been truncated — silently dropping the release gate at the end of the file. The guide now specifies `portable-mini.md`, and the any-tool guide maps every host to the correct build by character limit.
- Pillar counts in `vpe.py` help text, the audit footer and the `list` output are now derived from the pillar list rather than hardcoded to 15.

## [2.5.0] — 2026-12-07

### Added
- **Mandatory Release Gate (score ≥ 90 before delivery):** The engine no longer hands a prompt to the user until it scores at least 90/100 **and** no single category falls below 0.70. Below that it optimises and re-scores, fixing the highest-gain category first, for up to 4 passes. If it still cannot clear the bar it delivers the best version with its score, names the categories that remain weak, and asks for the specific missing input — it never loops silently and never withholds output indefinitely. Enforced in `SKILL.md` §5 (all agent hosts), in both portable builds (hosts without Python), and in `vpe.py`.
- **Weighted six-category scoring model** replacing the flat penalty count:
  `Score = 100 × Σ(wᵢ × Cᵢ) × Π(hard gate multipliers)` over Slot Coverage (0.30), Specificity (0.20), Coherence (0.20), Conflict Freedom (0.15), Structure (0.10) and Mode Compliance (0.05).
- **Hard gate multipliers** so a fatal flaw cannot be outvoted by adding vocabulary: no identifiable subject ×0.40, unresolved compatibility conflict ×0.50, video prompt with no audio direction ×0.75.
- **Coherence detection:** a prompt must name a subject, describe an action or state, and read as prose rather than a parameter list. This closes a scoring hole in which a keyword list carrying no subject, action or intent scored a perfect 100 — it now scores 27 and is held.
- **Mode-aware scoring:** video prompts are auto-detected and additionally required to carry one primary camera move and Slot 10 audio. A video prompt with no audio previously passed at 88; it now scores 57 and is held.
- **`vpe.py gate`:** applies the release gate to a prompt and prints the verdict, the per-category breakdown, the optimisation order ranked by available score gain `wᵢ × (1 − Cᵢ)`, and the active hard gates. Exit code 0 on PASS, 1 on HOLD, for scripting.
- **`vpe.py lint --mode {auto,image,video}` and `--breakdown`** for explicit mode selection and the full category maths.

### Changed
- **Browser linter in the Explorer** ported to the same weighted model, so the web tool, the CLI, and the agent instructions agree on every score. The Linter tab now shows the gate verdict and flags any category below the floor.

## [2.4.0] — 2026-12-07

### Added
- **Cross-Platform Installation for Every AI Tool:** The engine is no longer limited to CLI agents that read a `SKILL.md` folder. New per-platform guides in `install/` cover ChatGPT (`chatgpt.md`), Gemini (`gemini.md`), and every other assistant (`any-tool.md`), including the plan-tier differences that decide which route a user can actually take.
- **Portable Prompt Builder (`vpe.py build-portable`):** Generates two single-file, self-contained system prompts from the same source as the full skill, so they never drift:
  - `dist/portable-core.md` (~5 KB) — fits a ChatGPT Custom GPT *Instructions* box, a Gemini *Gem*, or a first chat message.
  - `dist/portable-full.md` (~31 KB) — for Knowledge-file uploads, large contexts, and API system prompts.
- **ChatGPT Skill Packager (`vpe.py build-chatgpt-zip`):** Builds `dist/visual-prompt-engine-chatgpt.zip`, the upload package for *ChatGPT → Plugins → Skills → Add → Upload from your computer*, excluding dev-only artifacts.
- **"Install Anywhere" Explorer Tab (`docs/index.html`):** A new tab in the GitHub Pages Explorer with one-click **Copy portable prompt**, per-platform install cards, and copy buttons for the Windows and macOS/Linux installer commands. The portable prompt is embedded into `docs/catalog.json` (`portable_core`) so the page stays backend-free.

### Changed
- **README fully redesigned** around a per-platform install matrix (native skill · ChatGPT ZIP · Custom GPT · Gemini Gem · paste-anywhere), with a dedicated Troubleshooting table that answers why pasting a GitHub link into ChatGPT or Gemini never installs anything.
- **Release workflow** now builds and attaches the ChatGPT ZIP and both portable prompts to every tagged release.
- **Validate workflow** gained a packaging smoke test that fails the build if `portable-core.md` grows past 8,000 characters (the practical ceiling for an Instructions/Gem box).
- Normalised stale `v2.0` / `v2.1` / `v2.3.0` labels across the README, plugin manifests, Explorer badge, and `vpe.py` help text.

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
