<div align="center">

# 🎬 Visual Prompt Engine

**A universal, taxonomy-driven engine that turns any visual idea into a measurable, model-agnostic image or video prompt** — for cinema, commercial advertising, UI/UX design, 3D/CGI, illustration, and AI video.

Install it as a native Agent Skill, a ChatGPT Custom GPT, a Gemini Gem, or paste it into any AI chat.

![Version](https://img.shields.io/badge/version-2.6.0-brightgreen.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Platforms](https://img.shields.io/badge/platforms-macOS%20%7C%20Linux%20%7C%20Windows-lightgrey)
![Format](https://img.shields.io/badge/format-SKILL.md-orange)
![Works with](https://img.shields.io/badge/works%20with-Claude%20%7C%20ChatGPT%20%7C%20Gemini%20%7C%20any%20chat-7c3aed)

[**Install**](#-install--every-ai-tool) · [**What's inside**](#whats-inside) · [**CLI**](#engine-cli-vpepy) · [**Troubleshooting**](#troubleshooting)

</div>

---

## 🚀 Install — every AI tool

The engine ships in the open **`SKILL.md`** standard, which Claude *and* ChatGPT read natively. Pick the row that matches where you want to use it. If your tool has **no native skill system** (the Gemini app, Perplexity, local models, or ChatGPT on a personal plan), use the **portable prompt** — a single self-contained block you paste once.

| Where | How | Depth |
|---|---|---|
| **Claude Code** | `/plugin marketplace add Masethung-Creative/Visual-Prompt-Engine`<br>`/plugin install visual-prompt-engine@visual-prompt-engine` | Full |
| **Claude · Codex · Antigravity · Copilot** (CLI) | One installer command — see [installer](#one-command-installer-claude--codex--antigravity--copilot) | Full |
| **ChatGPT** (Business / Enterprise / Edu) | Upload the skill **ZIP** → *Plugins → Skills → Add → Upload* · [guide](install/chatgpt.md) | Full |
| **ChatGPT** (Free / Plus / Pro) | Build a **Custom GPT** with the portable prompt · [guide](install/chatgpt.md) | Core |
| **Gemini app** | Create a **Gem** with the portable prompt · [guide](install/gemini.md) | Core |
| **Any other chat** (Perplexity, Copilot chat, DeepSeek, Mistral, Grok, local LLMs) | Paste the **portable prompt** · [guide](install/any-tool.md) | Core |
| **Any agent** (Node 22+) | `npx skills add Masethung-Creative/Visual-Prompt-Engine` | Full |

> **Why can't I just paste the GitHub link into ChatGPT or Gemini?** Neither installs a skill from a URL. ChatGPT installs a skill by **uploading a ZIP** (Business/Enterprise/Edu only) or by building a **Custom GPT**; Gemini uses a **Gem**. The commands below build exactly the files those flows need. See [Troubleshooting](#troubleshooting).

### One-command installer (Claude · Codex · Antigravity · Copilot)

```powershell
# Windows — all supported CLI agents
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/Masethung-Creative/Visual-Prompt-Engine/main/install.ps1))) -Agent all
```
```bash
# macOS / Linux — all supported CLI agents
curl -fsSL https://raw.githubusercontent.com/Masethung-Creative/Visual-Prompt-Engine/main/install.sh | bash -s -- --agent all
```

Swap `all` for a single agent (`antigravity`, `claude`, `codex`, `copilot`). Add `-Update` / `--update` to upgrade in place — your personal `custom/` terms are always preserved. Restart your agent after installing.

### Build the ChatGPT ZIP + portable prompts

These are generated locally with one command each (Python 3.9+), and are also attached to every [GitHub Release](https://github.com/Masethung-Creative/Visual-Prompt-Engine/releases).

```bash
# ChatGPT upload package  ->  dist/visual-prompt-engine-chatgpt.zip
python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py build-chatgpt-zip

# Portable prompts  ->  dist/portable-core.md (fits an Instructions/Gem box) + dist/portable-full.md
python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py build-portable
```

**No download, no Python?** Open the [**Interactive Explorer**](#interactive-explorer) → **Install Anywhere** tab → **Copy portable prompt**, and paste it into your tool.

---

## What's Inside

* **16 Concept-First Library Pillars (`library/`)** — every technique drills top-to-bottom (*What is it → Visual Idea Behind It → Sub-Types → Exact Prompt Terms, Pairings & Conflicts*) across **3 Zones**:
  * **Zone A — Cinema & Motion Core:** `01-shots` · `02-angles` · `03-camera-lens` · `04-composition` · `05-lighting` · `06-color-grading` · `07-motion-video` · `08-audio-soundscape`
  * **Zone B — Craft, Mediums & Digital Design:** `09-art-direction` · `10-styles-mediums` · `11-typography-graphics` · `12-ui-ux-digital`
  * **Zone C — Strategy, Industries & Continuity:** `13-ad-domains` · `14-creative-problem-solving` · `15-consistency-continuity` · `16-generation-risk`
* **10 Dedicated Mode Playbooks (`modes/`):** Problem-to-Concept · Text-to-Image · Image-to-Image (edit/inpaint/outpaint/relight/placement) · Text-to-Video · Image-to-Video · Start-to-End Frame · Video-to-Video · Reverse Engineer (image/video → prompt) · Prompt Optimizer · Multi-Shot Storyboard.
* **35-entry Emotion / Intent / Art-Direction dictionary**, **12 named visual rhetoric techniques**, a **360° art-direction thinking framework**, a **6-group compatibility matrix**, and a **zero-custom universal adapter** (plus optional Midjourney, SDXL/ComfyUI, Flux, Veo, Kling syntax blocks).
* **All global industries + corporate/office terms (`13-ad-domains/`):** 12 industry verticals, 10 modern office environments, 10 business scenarios, and 8 consumer advertising playbooks.
* **Mandatory release gate (score ≥ 90):** the engine scores every draft before you see it and will not deliver a prompt below **90/100**, or one where any single category falls under **0.70**. Below the bar it optimises the highest-gain category first and re-scores, up to 4 passes. The score is a weighted model — `100 × Σ(wᵢ × Cᵢ) × Π(hard gates)` over Slot Coverage, Specificity, Coherence, Conflict Freedom, Structure and Mode Compliance — with multiplicative gates so a missing subject (×0.40) or an unresolved conflict (×0.50) can't be outvoted by stuffing in more vocabulary.
* **Generation risk register (`library/16-generation-risk/`):** the 12 structures that fail even in a well-specified prompt — hands on objects, visible teeth, legible text, glass and refraction, mirrors, crowds, fur, dense mechanical detail — each with mitigation phrasing and a lower-risk alternative. Hazards **multiply** rather than add, so three or more in one frame trip a hard gate and the engine will tell you to split the shot and composite instead of burning your generation credits.
* **10 gold-standard worked examples (`examples/`):** before → after benchmarks for every mode.
* **Cross-platform portable builds (`dist/`):** one-paste prompts for ChatGPT, Gemini, and any chat — generated from the same source as the full skill, so they never drift.
* **Built-in Python CLI (`scripts/vpe.py`):** validation, depth/term-count audit, instant search, automated conflict linter, update checker, catalog build, and the ChatGPT/portable packagers.
* **Interactive Taxonomy Explorer (`docs/`):** a zero-backend GitHub Pages app to browse all 15 pillars, copy prompt terms, lint prompts live, and copy the portable prompt in one click.

---

## Supported Agents (native skill)

| Agent | `--agent` value | User install location | Project (`--project`) |
|---|---|---|---|
| **Antigravity** | `antigravity` | `~/.gemini/config/skills/` | `./.agents/skills/` |
| **Claude Code** | `claude` | `~/.claude/skills/` | `./.claude/skills/` |
| **OpenAI Codex CLI** | `codex` | `~/.agents/skills/` | `./.agents/skills/` |
| **GitHub Copilot** | `copilot` | `~/.copilot/skills/` | `./.github/skills/` |
| Cursor, Gemini CLI, OpenCode, Amp, Goose | — | `npx skills add` | `npx skills add` |

For **ChatGPT**, the **Gemini app**, and **any other chat**, see the per-platform guides in [`install/`](install/).

---

## Engine CLI (`vpe.py`)

```bash
SKILL=plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py

python $SKILL validate                 # Validate all pillars, 10 modes, frontmatter & links
python $SKILL search "choker"          # Search any visual term across all pillars/modes/rules/custom
python $SKILL lint "epic 14mm flattering beauty portrait, T1.4 bokeh everything sharp, 8k"
python $SKILL lint --breakdown --mode video "<prompt>"   # full category maths, video rules
python $SKILL gate "<prompt>"          # release gate: PASS/HOLD + what to optimise first
python $SKILL audit                    # Depth, ordering & term/prompt counts per pillar
python $SKILL check-update             # Compare installed vs latest release on GitHub
python $SKILL build-catalog            # Rebuild docs/catalog.json for the Explorer
python $SKILL build-portable           # Build dist/portable-{core,full}.md (ChatGPT GPT / Gemini Gem / any chat)
python $SKILL build-chatgpt-zip        # Build dist/visual-prompt-engine-chatgpt.zip (ChatGPT upload)
python $SKILL list                     # List the full taxonomy & mode map
python $SKILL info                     # Show installed version & stats
```

---

## Interactive Explorer

A zero-backend web app under [`docs/`](docs/) — enable **GitHub Pages** from `/docs` on `main`. It visualises all pillars as a 4-tier node graph and radial map, composes prompts live, lints them in the browser, and — on the **Install Anywhere** tab — hands you the portable prompt and per-platform commands with one-click copy.

---

## Repository Structure

```text
Visual-Prompt-Engine/
├── .claude-plugin/marketplace.json      Claude Code marketplace catalogue
├── .github/workflows/
│   ├── validate.yml                     vpe.py validate + manifest, installer & packaging tests
│   └── release.yml                      Builds .skill, ChatGPT ZIP & portable prompts on tags
├── plugins/visual-prompt-engine/
│   ├── plugin.json                      Antigravity native plugin manifest
│   ├── .claude-plugin/plugin.json       Claude Code plugin manifest
│   └── skills/visual-prompt-engine/
│       ├── SKILL.md                     Progressive-disclosure router
│       ├── version.json                 Version metadata for the updater
│       ├── TERM_SCHEMA.md               4-Level Concept-First Term Card schema
│       ├── library/                     16 modular taxonomy pillars + INDEX.md
│       ├── modes/                       10 dedicated prompt & strategy modes
│       ├── rules/                       Compatibility, grammar, exclusion grammar & dictionary
│       ├── adapters/                    Universal core + platform syntax adapters
│       ├── scripts/vpe.py               CLI: validate, lint, search, catalog, packagers
│       └── custom/                      User-owned Term Cards (preserved on update)
├── install/
│   ├── chatgpt.md                       ChatGPT ZIP + Custom GPT guide
│   ├── gemini.md                        Antigravity + Gemini Gem guide
│   └── any-tool.md                      Paste-anywhere guide
├── dist/                                Portable prompts (ChatGPT ZIP is Release-only)
├── docs/                                Interactive Explorer (GitHub Pages)
├── install.sh / install.ps1             macOS/Linux & Windows installer + updater
├── README.md · CHANGELOG.md · CONTRIBUTING.md · AGENTS.md · LICENSE
```

---

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| "I pasted the link into ChatGPT, it won't install" | ChatGPT never installs from a URL | Upload the **ZIP** (`build-chatgpt-zip`) on Business/Ent/Edu, or build a **Custom GPT** on Free/Plus/Pro — [guide](install/chatgpt.md) |
| No **Skills** tab in ChatGPT | You're on a personal plan, or an admin disabled it | Use a **Custom GPT** instead — [guide](install/chatgpt.md) |
| Gemini app won't take the skill | The consumer Gemini app has no skill system | Use a **Gem**, or install into **Antigravity** for full depth — [guide](install/gemini.md) |
| Portable prompt too big for the box | You used `portable-full.md` | Use `portable-core.md` (~5 KB) in a small Instructions/Gem box |
| `vpe.py` "command not found" | Wrong path / no Python | Run from the repo root with the full script path; needs Python 3.9+ |
| Installer blocked on Windows | Execution policy | Use the `scriptblock` one-liner above, which runs the script in-process without changing policy |

---

## Contributing & License

New Term Cards (following [`TERM_SCHEMA.md`](plugins/visual-prompt-engine/skills/visual-prompt-engine/TERM_SCHEMA.md)) and improvements are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md) and the repository rules in [AGENTS.md](AGENTS.md).

[MIT](LICENSE) © 2026 masethung-r
