# Install in Gemini

Google has two separate surfaces, and they install differently.

* **Antigravity** (Google's agentic IDE/CLI) — supports the native `SKILL.md` folder. Use the installer; full depth.
* **Gemini app / Gemini Advanced** (consumer chat at gemini.google.com) — has **no skill system**. Use a **Gem** (a saved system prompt). Condensed depth.

---

## Route A — Antigravity (native skill, recommended)

```powershell
# Windows PowerShell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/Masethung-Creative/Visual-Prompt-Engine/main/install.ps1))) -Agent antigravity
```
```bash
# macOS / Linux
curl -fsSL https://raw.githubusercontent.com/Masethung-Creative/Visual-Prompt-Engine/main/install.sh | bash -s -- --agent antigravity
```

Installs to `~/.gemini/config/skills/visual-prompt-engine/`. Restart Antigravity, then ask for a visual prompt. Update later with `-Update` / `--update` (your `custom/` terms are preserved).

---

## Route B — Gemini app (a Gem)

1. Build the portable prompt:
   ```bash
   python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py build-portable
   ```
   Use **`dist/portable-core.md`** (it fits a Gem's instruction box).
2. Go to **gemini.google.com → Gems → New Gem** (or **Gem manager → New**).
3. **Name:** `Visual Prompt Engine`.
4. **Instructions:** paste the entire contents of **`dist/portable-core.md`**.
5. **Save**. Open the Gem and ask for your prompt.

> Gemini Gems don't accept a separate "knowledge folder" the way a Custom GPT does, so the **core** build (not `portable-full.md`) is the right one here. For maximum depth, use Antigravity (Route A).

---

## Route C — No Gem, just one chat

Paste `dist/portable-core.md` as your first message in any Gemini conversation, then ask. See [any-tool.md](any-tool.md).
