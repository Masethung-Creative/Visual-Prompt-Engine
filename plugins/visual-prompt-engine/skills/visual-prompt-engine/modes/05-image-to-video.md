# Mode 05 — Image-to-Video (`modes/05-image-to-video.md`)

> **Use When:** Animating an **existing reference image** (a still keyframe, product packshot, UI hero, or character frame) without letting the subject, outfit, or environment morph.

## Required Library Reads
* `library/07-motion-video/camera-rigs-physics-pacing.md`
* `library/08-audio-soundscape/native-video-audio.md`
* `rules/compatibility.md` (Section 5: Video Motion Conflicts)

## Golden I2V Rule
**Do NOT waste tokens redescribing static visuals already locked in the starting image!** Redescribing clothing, faces, or rooms invites the video model to hallucinate changes. Spend **85% of the prompt strictly on motion, camera trajectory, lighting evolution, physics, and audio**.

## Execution Workflow
1. **Anchor Lock Statement (1 short clause):** Briefly preserve key identity/product stability (`"preserving exact subject appearance, wardrobe, and studio composition from frame one"`).
2. **Single Primary Camera Rig Trajectory:** Choose ONE clean move (Static Lock-Off, Slow Dolly Push-In, 90° Constant-Radius Orbit, Lateral Track, or Crane Rise) with explicit pace & duration.
3. **Primary + Secondary Physics Motion:** Specify one clear subject/product action + subtle living environmental micro-motion (breath mist, rolling specular reflection across glass, floating dust motes, wind lag on fabric).
4. **Cadence & Audio:** State frame-rate feel (`24fps` / `120fps slow-mo`) + synced room tone/foley (`"no background music"` unless desired).
5. **Output:** Paste-ready **I2V Motion Prompt + Audio Block + 2 Alternate Camera-Move Variations**.
