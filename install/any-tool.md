# Install in any AI tool (paste method)

Any chat assistant that accepts a system prompt or a long first message can run the engine — no native skill support required. This covers Perplexity, Microsoft Copilot chat, DeepSeek, Mistral Le Chat, Grok, local models (Ollama, LM Studio, Open WebUI), and anything else.

---

## One-time setup

1. Build the portable prompt (needs Python 3.9+):
   ```bash
   python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py build-portable
   ```
   This writes:
   * **`dist/portable-core.md`** — ~5 KB, fits a small system-prompt / instructions box.
   * **`dist/portable-full.md`** — ~31 KB, use where a larger context or an upload is allowed.

   *(No Python? Copy the same files straight from the `dist/` folder in the repository, or from the latest GitHub Release.)*

2. Paste the file contents where your tool keeps its instructions:

| Tool | Where to paste | Which file |
|---|---|---|
| Perplexity | Space → **AI instructions** | `portable-core.md` |
| Microsoft Copilot (chat) | First message in the conversation | `portable-core.md` |
| DeepSeek / Mistral / Grok | First message, or system prompt if exposed | `portable-core.md` |
| Local LLM (Ollama/LM Studio/Open WebUI) | Model **system prompt** / Modelfile `SYSTEM` | `portable-full.md` if context allows, else `portable-core.md` |
| API (any provider) | `system` role message | `portable-full.md` |

3. Then just ask, e.g. *"Write a text-to-image prompt for a cozy coffee-shop hero shot"* or *"Reverse-engineer this image into a prompt."*

---

## Fastest option

Open the hosted **Explorer** page (GitHub Pages) and use the **Copy portable prompt** button — no download, no Python. Paste it into your tool and go.

---

## Which build do I use?

* **Small instruction box (≤ ~8 KB):** `portable-core.md`.
* **Knowledge upload or large context / API system prompt:** `portable-full.md`.
* **Full depth with a native skill host (Claude, ChatGPT Business+, Codex, Antigravity):** install the real `SKILL.md` folder instead — see the main [README](../README.md).
