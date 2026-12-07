# Install in any AI tool (paste method)

Any chat assistant that accepts a system prompt or a long first message can run the engine — no native skill support required. This covers Perplexity, Microsoft Copilot chat, DeepSeek, Mistral Le Chat, Grok, local models (Ollama, LM Studio, Open WebUI), and anything else.

---

## One-time setup

1. Build the portable prompt (needs Python 3.9+):
   ```bash
   python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py build-portable
   ```
   This writes three builds, each sized for a different host limit:
   * **`dist/portable-mini.md`** — ~3,400 characters, for a small instruction box such as a Gemini Gem (~4,000) or a Perplexity Space (~4,000).
   * **`dist/portable-core.md`** — ~7,900 characters, for a ChatGPT Custom GPT or Project *Instructions* box (8,000).
   * **`dist/portable-full.md`** — ~35,000 characters, for knowledge-file uploads, large contexts, and API system prompts.

   *(No Python? Copy the same files straight from the `dist/` folder in the repository, or from the latest GitHub Release.)*

2. Paste the file contents where your tool keeps its instructions:

| Tool | Where to paste | Which file |
|---|---|---|
| Perplexity | Space → **AI instructions** (~4,000 chars) | `portable-mini.md` |
| Gemini app | **Gem** instructions (~4,000 chars) | `portable-mini.md` |
| ChatGPT Custom GPT / Project | **Instructions** (8,000 chars) | `portable-core.md` |
| Microsoft Copilot (chat) | First message in the conversation | `portable-core.md` |
| DeepSeek / Mistral / Grok | First message, or system prompt if exposed | `portable-core.md` |
| Local LLM (Ollama/LM Studio/Open WebUI) | Model **system prompt** / Modelfile `SYSTEM` | `portable-full.md` if context allows |
| API (any provider) | `system` role message | `portable-full.md` |

3. Then just ask, e.g. *"Write a text-to-image prompt for a cozy coffee-shop hero shot"* or *"Reverse-engineer this image into a prompt."*

---

## Fastest option

Open the hosted **Explorer** page (GitHub Pages) and use the **Copy portable prompt** button — no download, no Python. Paste it into your tool and go.

---

## Which build do I use?

Match the build to your host's **character** limit — pasting a build that is too long gets silently truncated, which usually drops the release gate at the end of the file.

* **~4,000-character box** (Gemini Gem, Perplexity Space): `portable-mini.md`.
* **8,000-character box** (ChatGPT Custom GPT or Project): `portable-core.md`.
* **Knowledge upload, large context, or API system prompt:** `portable-full.md`.
* **Full depth with a native skill host (Claude, ChatGPT Business+, Codex, Antigravity):** install the real `SKILL.md` folder instead — see the main [README](../README.md).
