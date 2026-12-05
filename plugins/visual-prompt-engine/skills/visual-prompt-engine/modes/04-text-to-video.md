# Mode 04 — Text-to-Video (`modes/04-text-to-video.md`)

> **Use When:** Generating a complete video clip from text alone (Veo 3+, Sora, Kling, Runway Gen-4, Luma, Pika).

## Required Library Reads
* `library/07-motion-video/camera-rigs-physics-pacing.md`
* `library/08-audio-soundscape/native-video-audio.md`
* `library/03-camera-lens/aperture-bokeh-shutter.md` (shutter & FPS cadence)
* Relevant visual pillars (`01-shots`, `05-lighting`, `13-ad-domains`, etc.) + `rules/compatibility.md`

## Execution Workflow
1. **Lock Frame-One World (60% of tokens):** Concise 8-slot scene setup (shot scale, subject, 3-plane depth, lighting, lens, grade).
2. **Assign ONE Physical Camera Trajectory:** Pick a single clean hardware move from Pillar 07 (e.g., `"slow steady motorized dolly push-in over 5 seconds"`)—never stack competing moves!
3. **Choreograph Sequential Physical Motion (Cause → Lag → Payoff):** Structure 1–2 beats chronologically (`0–2s setup → 2–5s motion payoff`) with realistic secondary lag (hair, cloth, steam, splashes, specular shifts).
4. **Lock Cadence & Shutter:** Specify `24fps + 180° shutter` (cinema), `120fps` (slow-mo impact), or `240fps` (tabletop liquid).
5. **Write Native Audio Layer (Pillar 08):** Room tone + tactile foley + short dialogue (`≤14 words` if any) OR explicit `"no background music, natural diegetic sound only"`.
6. **Output:** Deliver **Visual & Motion Telemetry + Universal Video Prompt + Separate Audio Block** (ready to paste directly into Veo/Sora/Kling/Runway).
