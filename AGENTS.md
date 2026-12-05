---
description: Visual Prompt Engine repository governance rules — clean-room originality, concept-first taxonomy quality, validation gates, and safe automation boundaries.
---

# Visual Prompt Engine — Repository Rules

## 1. Clean-Room Originality & Neutral Technique Voice (Strict)
Whenever researching or synthesizing knowledge from any external website, course, blog, or book for this repository:
* **Never mention external source names or authors:** Do NOT include reference website names, URLs, proprietary course/tool titles, or third-party author names in any library file, mode, example, changelog, or commit message.
* **Category-based titles only:** Name files and headings strictly by universal discipline/category (e.g., *Visual Communication Techniques*, *Art Direction Thinking & 360° Worldbuilding*, *Close-Up Framing*)—never borrow proprietary titles.
* **Neutral Term-Voice & Technique-Voice:** Author every entry 100% originally from first principles in clear creative-technology, optical, design, and work-oriented terminology.
* **Avoid unnecessary brand/person name-drops:** Describe measurable visual craft (light direction, lens physics, material facture, layout safe zones) directly. *(Generative AI model names/flags belong strictly in `adapters/platform-adapters.md` for syntax translation.)*

## 2. Concept-First Taxonomy Standard (`TERM_SCHEMA.md`)
* Every library entry must follow the 4-level recursive depth model: **Pillar → Category & Visual Idea Behind It → Sub-Types & Variations → Prompt Leaf (Exact Prompt Terms, Pairings, Conflicts, Use Cases)**.
* Never add flat keyword lists or empty buzzword filler (`8k`, `masterpiece`, `epic`, `trending on artstation`).

## 3. Pre-Commit Validation, Linting & Catalog Sync Gate
Before committing or tagging any release:
1. Run `python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py validate` (must pass with 0 errors).
2. Run `vpe.py lint` on any newly added worked example prompts (must score `>= 90/100` with 0 errors).
3. Run `vpe.py build-catalog` whenever `library/`, `modes/`, `examples/`, or `rules/` change so `docs/catalog.json` stays in sync.
4. Keep version numbers identical across `.claude-plugin/marketplace.json`, `plugins/visual-prompt-engine/plugin.json`, `plugins/visual-prompt-engine/.claude-plugin/plugin.json`, `version.json`, and `docs/catalog.json`.

## 4. Safe Living Library & Automation Boundaries
* Automated research runs (such as **Visual Prompt Trend Scout**) must write draft proposals ONLY inside `custom/` (never directly modify `library/` and never auto-commit or push to `main` without human approval).
* User-authored files inside `custom/` must always remain isolated and preserved across `-Update` / `--update` runs.
