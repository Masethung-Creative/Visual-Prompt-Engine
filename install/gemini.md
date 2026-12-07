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

1. Build the portable prompts:
   ```bash
   python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py build-portable
   ```
   Use **`dist/portable-mini.md`** (~3,400 characters — sized for a Gem's instruction box).
2. Go to **gemini.google.com → Gems → New Gem** (or **Gem manager → New**).
3. **Name:** `Visual Prompt Engine`.
4. **Instructions:** paste the entire contents of **`dist/portable-mini.md`**.
5. **Save**. Open the Gem and ask for your prompt.

> **Use `portable-mini.md`, not `portable-core.md`.** A Gem's instruction box holds roughly **4,000 characters**, while the core build is ~7,900 — it will be truncated or rejected. The mini build keeps the slot matrix, the conflict rules, the generation-hazard list and the release gate; it drops the mode routing and the worked detail. Gems also have no separate knowledge-file upload, so there is nowhere to put the longer build. For full depth, use Antigravity (Route A).

---

## Route C — No Gem, just one chat

Paste `dist/portable-core.md` as your first message in any Gemini conversation, then ask. See [any-tool.md](any-tool.md).
