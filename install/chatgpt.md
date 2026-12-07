# Install in ChatGPT

ChatGPT **cannot install a skill from a GitHub link** — there is no "paste URL → install" path anywhere in ChatGPT. Pick the route that matches your plan.

---

## Route A — Native Skill (ChatGPT Business / Enterprise / Edu)

Native Skills use the same open `SKILL.md` standard as Claude, so this exact engine runs with full depth.

1. Build the upload package (one command, needs Python 3.9+):
   ```bash
   python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py build-chatgpt-zip
   ```
   This writes `dist/visual-prompt-engine-chatgpt.zip`.
   *(Or download the same ZIP from the repository's latest GitHub Release.)*
2. In ChatGPT, open the sidebar → **Plugins** → **Skills** tab.
3. Click **Add → Upload from your computer** and select `visual-prompt-engine-chatgpt.zip`.
4. ChatGPT scans it. When it shows **Installed**, you're done — it activates automatically when you ask for a visual prompt.

> Admin note: on Enterprise/Edu, a workspace admin must have **Enable skills** and **Enable skill uploading** turned on.

---

## Route B — Custom GPT (ChatGPT Free / Plus / Pro — no native Skills)

Consumer plans don't have the Skills uploader. Use a Custom GPT instead.

1. Build the portable prompts:
   ```bash
   python plugins/visual-prompt-engine/skills/visual-prompt-engine/scripts/vpe.py build-portable
   ```
   This writes `dist/portable-core.md` and `dist/portable-full.md`.
2. In ChatGPT: **Explore GPTs → Create** (or **+ → Create a GPT**).
3. Open the **Configure** tab and fill in:
   * **Name:** `Visual Prompt Engine`
   * **Description:** `Turns any visual idea into a measurable, model-agnostic image/video prompt.`
   * **Instructions:** paste the entire contents of **`dist/portable-core.md`**.
   * **Knowledge:** click **Upload files** and add **`dist/portable-full.md`** (and, optionally, individual files from `library/` for extra depth).
   * **Conversation starters** (suggested):
     - `Write a text-to-image prompt for a premium product hero shot`
     - `Reverse-engineer this reference image into a prompt`
     - `Fix and upgrade this draft prompt`
     - `Storyboard a 5-shot brand sequence with continuity locks`
4. **Create / Save**. The GPT now runs the engine. (Keep it private, or share by link.)

---

## Route C — No GPT, just one chat

Paste the contents of **`dist/portable-core.md`** as your first message in any ChatGPT conversation, then ask for your prompt. See [any-tool.md](any-tool.md).

---

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| "Paste the GitHub link, nothing installs" | ChatGPT never installs from a URL | Use the ZIP upload (Route A) or a Custom GPT (Route B) |
| No **Skills** tab under Plugins | You're on Free/Plus/Pro, or admin disabled it | Use Route B (Custom GPT) |
| Upload marked **Needs Review** / **Blocked** | ChatGPT's safety scan | Review the files; blocked skills can't be used |
| GPT ignores the rules on long chats | Instructions pushed out of context | Re-paste `portable-core.md`, or rely on the uploaded Knowledge file |
