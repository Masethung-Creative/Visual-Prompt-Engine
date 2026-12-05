# Mode 06 — Start-to-End Frame Transition (`modes/06-start-end-frame.md`)

> **Use When:** Driving a controlled transition or morph between **Frame A (Start Keyframe)** and **Frame B (End Keyframe)** in Kling, Veo, Luma, or Runway.

## Required Library Reads
* `library/07-motion-video/camera-rigs-physics-pacing.md`
* `library/08-audio-soundscape/native-video-audio.md`

## Execution Workflow
1. **Identify the Geometric Bridge:** What connects Frame A to Frame B?
   * *Continuous Camera Path* (dolly push-through, 180° orbit, crane rise from product to wide world).
   * *Lighting / Time-of-Day Shift* (bright daylight gliding seamlessly into golden hour / neon night).
   * *Physical Transformation / Match-Cut* (liquid splash coalescing into bottle; rough sketch morphing into finished 3D UI).
   * *Foreground Occlusion Wipe* (pillar, hand, or cloth sweeps past lens hiding the swap cleanly).
2. **Describe ONLY the In-Between Motion Arc (`0–2s → 2–4s → 4–6s`):** Keep the transition physically continuous so pixels don't awkwardly dissolve or melt.
3. **Sync Audio Bridge:** Subtle whoosh, ambient crossfade, or foley beat peaking at the exact transformation moment.
4. **Output:** Paste-ready **Keyframe Bridge Prompt + Audio Block**.
