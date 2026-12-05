# Pillar 08 — Native Video Audio & Soundscape Design (`08-audio-soundscape/native-video-audio.md`)

> **Level 1 Category — Why Does Audio Belong in a Visual Prompt Engine?**
> Modern video models (Veo 3+, Sora, Kling Audio, Runway) generate **synchronized native sound** alongside pixels. If you ignore audio in video prompts, models add awkward stock music or mismatched noise.
> **The Visual Idea Behind It:** Sound carries 50% of emotional realism. Describing **4 clean audio layers** (Room Tone/Ambience, Precision Foley, Dialogue/Voice Cadence, and Score/Silence) locks visual realism immediately.

---

## Part A — The 4 Audio Prompt Layers

### 1. Environmental Ambience & Room Tone (The Space Floor)
* **Concept:** Tells the viewer *how big, wet, empty, or crowded* the space is even before looking.
* **Sub-Types & Prompt Terms:**
  * *Urban Nocturnal:* `"distant muffled city traffic hum, soft hiss of tires on wet asphalt, faint buzz of an overhead fluorescent tube"`.
  * *Natural / Organic:* `"gentle wind rustling dry leaves, distant ocean surf rolling steadily, crisp morning birdsong"`.
  * *Interior Intimate:* `"quiet library room tone, soft ticking of a mechanical wall clock, faint rain tapping steadily against window glass"`.
  * *Luxury Studio Silence:* `"ultra-clean hushed acoustic studio stillness with zero background music"` (huge for ASMR product ads!).

### 2. Precision Foley & Tactile Material Sound (ASMR & Commercial Gold)
* **Concept:** Synchronizing crisp real-world material sounds directly to visible on-screen micro-actions makes luxury, food, and tech ads feel irresistibly physical.
* **Sub-Types & Prompt Terms:**
  * *Food & Beverage:* `"crisp carbonation fizz, delicate clink of ice settling inside thick glass, rich pour of hot espresso"`.
  * *Luxury & Hardware:* `"satisfying heavy metallic click of a machined watch clasp, crisp whisper of matte paper unboxing, soft swoosh of silk fabric"`.
  * *Cinema Action:* `"heavy leather boots crunching on wet gravel, sharp metallic unsheathing ring, muffled deep bass thud"`.

### 3. Dialogue, Voice Delivery & Lip-Sync Cues
* **Concept:** State **exact spoken words** (short, punchy for 5–8s clips) + **vocal tone, pacing, mic proximity, and acoustic space**.
* **Prompt Formula:** `Audio: [Speaker] speaks calmly in a low, warm close-mic voice: "Exact short line here."`
* **Conflict Rule:** Never put a 40-word monologue into a 5-second video clip (causes rushed, garbled speech). Keep dialogue to **6–14 words max per 5–6 second shot**.

### 4. Musical Score vs. Intentional Silence
* **Explicit Score:** `"minimalist solo cello sustain swelling softly"`, `"subtle warm analog synth pad under 90 BPM pulse"`.
* **Explicit No-Music Lock (Crucial!):** Whenever you want pure cinematic or ASMR realism, explicitly write: `"no background music, diegetic natural sound only"`.

---

## Part B — Audio-Visual Sync Rules (Preventing Mismatch)
* Bind every loud foley sound to a visible physical trigger (`"as the glass hits the marble table, a crisp hollow ceramic clink rings out"`).
* Match acoustic reverb to visual scale (tight dry voice in a small car; cavernous echo in a brutalist stone hall).
* Keep at most **2–3 simultaneous sound elements** so the mix stays clean and intentional.
