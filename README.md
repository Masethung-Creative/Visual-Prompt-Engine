<div align="center">

# 🎬 Visual Prompt Engine (v2.3)

**Universal, taxonomy-driven visual prompt engine for cinema, commercial advertising, UI/UX digital design, 3D/CGI, and AI video — as an Agent Skill & Plugin.**

Zero-custom universal core that works across **all** generative AI tools:
Imagen · Veo · Flux · Sora · Kling · Midjourney · Runway · GPT-Image · Ideogram · Stable Diffusion / SDXL / ComfyUI · Luma · Pika

![Version: 2.3.0](https://img.shields.io/badge/version-2.3.0-brightgreen.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Platforms](https://img.shields.io/badge/platforms-macOS%20%7C%20Linux%20%7C%20Windows-lightgrey)
![Agent Skills](https://img.shields.io/badge/format-SKILL.md-orange)

</div>

---

## What's Inside v2.0

* **15 Concept-First Library Pillars (`library/`):** Every technique drills top-to-bottom (*What is it → Visual Idea Behind It → Sub-Types → Exact Prompt Terms, Pairings & Conflicts*) across **3 Zones**:
  * **Zone A — Cinema & Motion Core:** `01-shots` · `02-angles` · `03-camera-lens` · `04-composition` · `05-lighting` · `06-color-grading` · `07-motion-video` · `08-audio-soundscape`
  * **Zone B — Craft, Mediums & Digital Design:** `09-art-direction` · `10-styles-mediums` · `11-typography-graphics` · `12-ui-ux-digital`
  * **Zone C — Strategy, Industries & Continuity:** `13-ad-domains` · `14-creative-problem-solving` · `15-consistency-continuity`
* **10 Dedicated Mode Playbooks (`modes/`):**
  1. **Problem-to-Concept** *(Creative & UI/UX Problem Solving → 3 A/B Directions → Prompts)*
  2. **Text-to-Image (T2I)**
  3. **Image-to-Image (I2I)** *(Edit, Inpaint, Outpaint, Relight, Product Placement)*
  4. **Text-to-Video (T2V)** *(Camera Rig + Physics Lag + Native Audio)*
  5. **Image-to-Video (I2V)** *(Anchor Lock + Motion-Only Directing)*
  6. **Start-to-End Frame** *(Controlled Keyframe Transitions)*
  7. **Video-to-Video (V2V)** *(Restyle, Recam, Motion Transfer)*
  8. **Reverse Engineer** *(Image-to-Prompt & Video-to-Prompt Decoder)*
  9. **Prompt Optimizer** *(Prompt Doctor: Buzzword & Conflict Fixer)*
  10. **Multi-Shot Storyboard** *(3–10 Locked Consistent Shots)*
* **35-Entry Emotion, Brand & Art Direction Dictionary**, **12 Named Visual Rhetoric Techniques**, **360° Art Direction Thinking Framework**, **6-Group Compatibility Matrix**, and **Zero-Custom Universal Adapter** (+ optional Midjourney, SDXL/ComfyUI, Flux, Veo, Kling adapters).
* **Living Library & Safe Updates:** Run `--update` / `-Update` to pull new terms anytime—any personal Term Cards inside `custom/` are automatically preserved.
* **10 Gold-Standard Worked Examples (`examples/`):** Before → After benchmarks for every single Mode.
* **All Global Industries + Corporate/Office Terms (`13-ad-domains/`):** Covers 12 global industry verticals (Finance, Healthcare, EdTech, Manufacturing, Logistics, CleanTech, Hospitality, Retail, Media/Sports, AgTech, Government/CSR, Corporate B2B), 10 modern office spaces, 10 business scenarios, and 8 consumer advertising playbooks.
* **Built-in Python CLI (`scripts/vpe.py`):** Validation, depth/term-count **`audit`**, instant search, **automated prompt conflict linter (`lint`)**, **live GitHub update checker (`check-update`)**, and **`build-catalog`**.
* **Interactive Taxonomy Study Explorer (`docs/`):** Zero-backend GitHub Pages web app to visually browse all 15 pillars, copy prompt terms in 1 click, and lint prompts live in the browser *(enable GitHub Pages from `/docs` on `main`)*.

---

## Quick Install & Update

| Platform | Command |
|---|---|
| **Windows — Antigravity** | `& ([scriptblock]::Create((irm https://raw.githubusercontent.com/Masethung-Creative/Visual-Prompt-Engine/main/install.ps1))) -Agent antigravity` |
| **macOS / Linux — Antigravity** | `curl -fsSL https://raw.githubusercontent.com/Masethung-Creative/Visual-Prompt-Engine/main/install.sh \| bash -s -- --agent antigravity` |
| **Windows — All Agents** | `& ([scriptblock]::Create((irm https://raw.githubusercontent.com/Masethung-Creative/Visual-Prompt-Engine/main/install.ps1))) -Agent all` |
| **macOS / Linux — All Agents** | `curl -fsSL https://raw.githubusercontent.com/Masethung-Creative/Visual-Prompt-Engine/main/install.sh \| bash -s -- --agent all` |
| **Claude Code Plugin** | `/plugin marketplace add Masethung-Creative/Visual-Prompt-Engine`<br>`/plugin install visual-prompt-engine@visual-prompt-engine` |
| **Any Agent (Node.js 22+)** | `npx skills add Masethung-Creative/Visual-Prompt-Engine` |

### Safe One-Command Update (Preserves `custom/`)

```powershell
# Windows PowerShell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/Masethung-Creative/Visual-Prompt-Engine/main/install.ps1))) -Agent antigravity -Update
```

```bash
# macOS / Linux
curl -fsSL https://raw.githubusercontent.com/Masethung-Creative/Visual-Prompt-Engine/main/install.sh | bash -s -- --agent antigravity --update
```

Restart your agent after installing or updating.

---

## Supported Agents

| Agent | `--agent` value | User install location | Project install location (`--project`) |
|---|---|---|---|
| **Antigravity** | `antigravity` | `~/.gemini/config/skills/` | `./.agents/skills/` |
| **Claude Code** | `claude` | `~/.claude/skills/` | `./.claude/skills/` |
| **OpenAI Codex CLI** | `codex` | `~/.agents/skills/` | `./.agents/skills/` |
| **GitHub Copilot** | `copilot` | `~/.copilot/skills/` | `./.github/skills/` |
| Cursor, Gemini CLI, OpenCode, Amp, Goose | — | `npx skills add` | `npx skills add` |

---

## Engine CLI (`vpe.py`)

```bash
# Validate all 15 pillars, 10 modes, frontmatter, and internal links
python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py validate

# Search any visual term across all pillars, modes, rules, and custom/
python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py search "choker"
python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py search "bento"

# Score any prompt and catch buzzwords, optical/lighting conflicts & missing slots
python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py lint "epic 14mm flattering beauty portrait, T1.4 bokeh everything sharp, 8k"

# Check for newer releases on GitHub & rebuild the GitHub Pages Explorer catalog
python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py check-update
python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py build-catalog

# List the entire taxonomy & mode map or show version info
python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py list
python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py info
```

---

## Repository Structure

```text
visual-prompt-engine/
├── .claude-plugin/
│   └── marketplace.json                 Claude Code marketplace catalogue
├── .github/workflows/
│   ├── validate.yml                     Runs vpe.py validate + manifest & installer tests
│   └── release.yml                      Builds .skill & .zip release packages on tags
├── plugins/
│   └── visual-prompt-engine/
│       ├── plugin.json                  Antigravity native plugin manifest
│       ├── .claude-plugin/
│       │   └── plugin.json              Claude Code plugin manifest
│       └── skills/
│           └── visual-prompt-engine/
│               ├── SKILL.md             v2.0 progressive-disclosure router
│               ├── version.json         Version metadata for updater
│               ├── TERM_SCHEMA.md       4-Level Concept-First Term Card schema
│               ├── library/             15 modular taxonomy pillars + INDEX.md
│               ├── modes/               10 dedicated prompt & strategy modes
│               ├── rules/               Compatibility matrix, grammar & 30-entry dictionary
│               ├── adapters/            Universal core + platform syntax adapters
│               ├── scripts/vpe.py       Search, list, info & validator CLI
│               └── custom/              User-owned Term Cards (preserved on update)
├── install.sh                           macOS / Linux installer & updater
├── install.ps1                          Windows PowerShell installer & updater
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE
```

---

## Contributing & License

Improvements and new Term Cards (following `TERM_SCHEMA.md`) are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).

[MIT](LICENSE) © 2026 masethung-r
