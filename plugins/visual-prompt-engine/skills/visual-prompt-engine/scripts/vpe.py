#!/usr/bin/env python3
"""Visual Prompt Engine — Zero-dependency CLI: validate, audit, lint, search, update checks, catalog, and portable/ChatGPT packaging."""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = SKILL_ROOT.parent.parent.parent.parent

EXPECTED_PILLARS = [
    "01-shots",
    "02-angles",
    "03-camera-lens",
    "04-composition",
    "05-lighting",
    "06-color-grading",
    "07-motion-video",
    "08-audio-soundscape",
    "09-art-direction",
    "10-styles-mediums",
    "11-typography-graphics",
    "12-ui-ux-digital",
    "13-ad-domains",
    "14-creative-problem-solving",
    "15-consistency-continuity",
    "16-generation-risk",
]
EXPECTED_MODES = [
    "01-problem-to-concept.md",
    "02-text-to-image.md",
    "03-image-to-image.md",
    "04-text-to-video.md",
    "05-image-to-video.md",
    "06-start-end-frame.md",
    "07-video-to-video.md",
    "08-reverse-engineer.md",
    "09-prompt-optimizer.md",
    "10-storyboard-sequence.md",
]
REQUIRED_FILES = [
    "SKILL.md",
    "version.json",
    "TERM_SCHEMA.md",
    "library/INDEX.md",
    "examples/README.md",
    "examples/image-and-ui-examples.md",
    "examples/video-and-storyboard-examples.md",
    "rules/compatibility.md",
    "rules/prompt-grammar.md",
    "rules/optical-translation-dict.md",
    "adapters/universal.md",
    "adapters/platform-adapters.md",
]

PILLAR_META = {
    "01-shots": ("Shot Scale & Framing", "Zone A — Cinema & Motion Core"),
    "02-angles": ("Camera Angles & Geometry", "Zone A — Cinema & Motion Core"),
    "03-camera-lens": ("Cameras, Lenses & Optics", "Zone A — Cinema & Motion Core"),
    "04-composition": ("Composition & Spatial Depth", "Zone A — Cinema & Motion Core"),
    "05-lighting": ("Lighting, Ratios & Relight", "Zone A — Cinema & Motion Core"),
    "06-color-grading": ("Color, Film Stocks & LUTs", "Zone A — Cinema & Motion Core"),
    "07-motion-video": ("Video Motion & Camera Rigs", "Zone A — Cinema & Motion Core"),
    "08-audio-soundscape": ("Native Video Audio", "Zone A — Cinema & Motion Core"),
    "09-art-direction": ("Art Direction & Materials", "Zone B — Craft & Digital Design"),
    "10-styles-mediums": ("Visual Mediums & Styles", "Zone B — Craft & Digital Design"),
    "11-typography-graphics": ("Typography & Packaging", "Zone B — Craft & Digital Design"),
    "12-ui-ux-digital": ("UI/UX & Digital Systems", "Zone B — Craft & Digital Design"),
    "13-ad-domains": ("Industries, Ads & Corporate", "Zone C — Strategy, Industries & Continuity"),
    "14-creative-problem-solving": ("Creative Problem Solving", "Zone C — Strategy, Industries & Continuity"),
    "15-consistency-continuity": ("Consistency & ControlNet", "Zone C — Strategy, Industries & Continuity"),
    "16-generation-risk": ("Generation Risk & Mitigation", "Zone C — Strategy, Industries & Continuity"),
}

BUZZWORDS = [
    "8k",
    "4k ultra hd",
    "masterpiece",
    "best quality",
    "trending on artstation",
    "ultra detailed",
    "hyperrealistic",
    "photorealistic",
    "award winning",
    "unreal engine 5",
    "epic",
    "cinematic lighting",
    "aesthetic",
]

CONFLICT_RULES = [
    (
        "Optical: Macro + Extreme Wide",
        r"\b(macro|1[:\-]to[:\-]1|ecu|extreme close[- ]?up)\b",
        r"\b(extreme wide|ews|sweeping landscape|aerial vista)\b",
        "Pick either tight macro scale or wide environmental scale (unless explicitly specifying a wide macro probe lens).",
    ),
    (
        "Optical: Fisheye + Plumb/Telephoto",
        r"\b(fisheye|curvilinear|8mm)\b",
        r"\b(plumb vertical|telephoto compression|orthographic|straight vertical)\b",
        "Curvilinear fisheye bows straight lines; use rectilinear 24-50mm or tilt-shift for straight architectural verticals.",
    ),
    (
        "Optical: Wide-Open Shallow Bokeh + Everything Sharp",
        r"\b(t1\.0|t1\.2|t1\.4|f/1\.2|f/1\.4|razor[- ]thin bokeh|paper[- ]thin focus)\b",
        r"\b(everything sharp|deep focus|sharp to infinity|t11|t16)\b",
        "Choose either shallow isolation (T1.4-T2.0) or deep focus (T8-T16), or explicitly specify a split-field diopter.",
    ),
    (
        "Optical: Ultra-Wide Close-Up + Flattering Glamour Portrait",
        r"\b(12mm|14mm|16mm|18mm)\b",
        r"\b(flattering portrait|glamour close[- ]?up|beauty portrait|skincare close[- ]?up)\b",
        "Ultra-wide lenses at close range enlarge noses 300%; swap to 65mm-105mm for flattering portraits.",
    ),
    (
        "Tonal: High-Key + Noir Chiaroscuro",
        r"\b(high[- ]key|1:1|1\.5:1|2:1|shadowless)\b",
        r"\b(noir|chiaroscuro|16:1|32:1|deep shadows|heavy negative fill)\b",
        "High-key open illumination contradicts low-key noir shadow ratios; commit to one contrast tier.",
    ),
    (
        "Tonal: Ring Light + Rembrandt/Deep Sculptural Shadows",
        r"\b(ring[- ]?light|6:00 frontal|dead[- ]frontal flash)\b",
        r"\b(rembrandt|split lighting|deep sculptural shadow|chiaroscuro)\b",
        "Axial ring-light erases directional cheek shadows; use off-axis 4:30 Rembrandt or 90-degree split key.",
    ),
    (
        "Commercial: Cold Fluorescent Green + Food Appetite",
        r"\b(4300k|4500k|plus[- ]green|sickly fluorescent|cold fluorescent)\b",
        r"\b(appetizing|espresso|burger|pasta|culinary|food photography|beverage)\b",
        "Cold green fluorescent cast kills appetite appeal; use warm 3200K-5200K with 3/4 backlight for food.",
    ),
    (
        "Geometric: Low Upward Pitch + Looking Down",
        r"\b(low[- ]angle|upward pitch|-\d{2}°|ankle[- ]height|worm'?s[- ]eye)\b",
        r"\b(looking down|high[- ]angle|top[- ]down|bird'?s[- ]eye|overhead)\b",
        "Camera cannot simultaneously tilt upward and look down; pick one vertical pitch vector.",
    ),
    (
        "Geometric: Extreme Wide + Facial Micro-Expression",
        r"\b(extreme wide|ews|aerial vista|tiny silhouette)\b",
        r"\b(iris fibers|micro[- ]expression|skin pores|eyelash|catchlight)\b",
        "In an EWS the face is too small in pixels to render pores or iris catchlights; use CU/BCU/Choker.",
    ),
    (
        "Geometric: Plumb 1-Point Symmetry + Dutch Tilt",
        r"\b(plumb level|0° roll|strict bilateral symmetry|dead[- ]center symmetry)\b",
        r"\b(dutch tilt|canted angle|±\d+° roll|tilted horizon)\b",
        "Commit either to calm plumb symmetry or active Dutch tilt imbalance.",
    ),
    (
        "Anatomical: Banned Joint Cut-Line",
        r"\b(cropped at (the )?(knees?|ankles?|wrists?|elbows?|chin|groin|knuckles?)|cut at (the )?(knees?|ankles?|wrists?|elbows?))\b",
        r".*",
        "Avoid slicing across anatomical joints; shift crop to mid-calf, mid-thigh, waist, sternum, or collarbone.",
    ),
]

# ---------------------------------------------------------------------------
# Quality gate model
#
# Score = 100 * sum(weight_i * category_i) * product(hard_gate_multipliers)
#
# Weighted categories keep one dimension from being drowned out by the others,
# and the multiplicative hard gates make a fatal flaw (a conflict, or no real
# subject) impossible to outvote by stuffing more vocabulary into the prompt.
# ---------------------------------------------------------------------------
GATE_PASS_SCORE = 90          # overall score required to release a prompt
GATE_CATEGORY_FLOOR = 0.70    # no single category may fall below this
GATE_MAX_PASSES = 4           # optimisation attempts before graceful exit

CATEGORY_WEIGHTS = {
    "slot_coverage": 0.26,
    "specificity": 0.18,
    "coherence": 0.18,
    "conflict_freedom": 0.13,
    "risk_freedom": 0.12,
    "structure": 0.08,
    "mode_compliance": 0.05,
}

# Generation hazards: structures that fail often even in a well-specified
# prompt (library/16-generation-risk/). Each entry is
# (code, label, hazard pattern, mitigation pattern, advice). A hazard counts
# against the score only when no mitigating phrasing is present.
RISK_RULES = [
    ("R1", "hands interacting with an object",
     r"\b(hands?|fingers?|palm|grip|gripping|holding|holds|clutching|typing|pouring)\b",
     r"\b(below the frame|out of frame|cropped at|fingers separated|uncrossed|resting flat|open palm|hands not visible|one hand only)\b",
     "Crop hands out, or specify 'fingers separated and uncrossed, fully visible'."),
    ("R2", "visible teeth / open-mouth smile",
     r"\b(teeth|grin|grinning|laughing|open[- ]mouth|broad smile|smiling widely|toothy)\b",
     r"\b(closed[- ]lip|lips together|without visible teeth|neutral expression|soft smile)\b",
     "Use a closed-lip smile, or widen the shot so the mouth occupies fewer pixels."),
    ("R3", "legible text, logo or numerals",
     # Only the rendering of glyphs is a hazard. Reserving empty space *for*
     # copy ("negative space for a headline") is the mitigation, not the risk.
     r"\b(lettering|wordmark|label reading|sign reading|text reading|spelling out|legible text|visible text|logo reading|numerals?)\b",
     r"\b(blank|unmarked|empty label|reserved for type|space for|single word|one short word|under ten characters|uppercase word|illegible|composite)\b",
     "Keep strings under ~12 characters and large in frame, or reserve an empty panel and composite the type."),
    ("R4", "refractive / transparent material",
     r"\b(clear glass|transparent|crystal|refract\w*|acrylic|gemstone|diamond|water[- ]filled|glass bottle)\b",
     r"\b(frosted|satin|tinted|opaque|matte|simple gradient backdrop|plain backdrop|unobstructed backdrop)\b",
     "Prefer frosted/satin/tinted, and back the subject with a plain surface."),
    ("R5", "mirror or reflective image",
     r"\b(mirror|mirrored|reflection of|reflective storefront|polished chrome|specular mirror)\b",
     r"\b(soft diffuse sheen|angled away|partially cropped|shallow angled reflection|no visible reflection)\b",
     "Angle reflective surfaces away from the camera, or specify a diffuse sheen instead of a sharp image."),
    ("R6", "crowd or background faces",
     r"\b(crowd|crowded|bystanders|onlookers|background (?:people|figures|faces)|many people|group of people)\b",
     r"\b(out of focus|turned away|faces not visible|silhouett\w+|soft(?:ly)? blurred|background depth)\b",
     "Push background figures out of focus and turn them away from camera."),
    ("R7", "fur or fine hair edges",
     r"\b(fur|furry|fluffy|whiskers|flyaway hair|loose strands|feathered edge)\b",
     r"\b(rim kicker|tied[- ]back|clean silhouette|short[- ]pile|directional nap|separated by a rim)\b",
     "Separate hair/fur edges with a rim kicker against a darker background."),
    ("R10", "dense repeated mechanical detail",
     r"\b(keyboard|keypad|watch face|dial|control panel|circuit|dashboard gauges|dense buttons)\b",
     r"\b(oblique angle|not legible|shallow depth of field|softened into texture|out of focus)\b",
     "Shoot dense detail obliquely or soften it with shallow depth of field."),
]

# Measurable, checkable values — the opposite of hype adjectives.
SPECIFICITY_PATTERNS = [
    r"\b\d+\s?mm\b",                      # focal length
    r"\b[tf]/?\d+(\.\d+)?\b",             # T-stop / f-number
    r"\b\d{3,5}\s?k\b",                   # Kelvin
    r"\b\d+(\.\d+)?:\d+(\.\d+)?\b",       # ratios / aspect
    r"#[0-9a-f]{6}\b",                    # hex colour
    r"\b\d+\s?(?:degree|°)\b",            # angles
    r"\b\d+\s?(?:second|sec|s)\b",        # duration
    r"\b\d+\s?fps\b",                     # frame rate
]

# A real subject: an article/determiner or possessive followed by a noun-ish
# word, which keyword salad ("16:9 35mm rembrandt bokeh") never produces.
SUBJECT_PATTERNS = [
    r"\b(?:a|an|the|one|two|three|his|her|their|its)\s+[a-z]{3,}",
    r"\b(?:woman|man|person|child|figure|subject|product|bottle|phone|device|car|building|interior|landscape|logo|packshot|dashboard|screen|hand|face)\b",
]

# Evidence the prompt describes something happening or being, not a word list.
ACTION_PATTERNS = [
    r"\b\w+(?:ing|ed)\b",
    r"\b(?:is|are|sits|stands|walks|holds|rests|leans|faces|looks|moves|floats|glows|reflects)\b",
]

VIDEO_MARKERS = r"\b(video|clip|motion|animate|animated|dolly|pan|tilt|orbit|crane|truck|zoom|seconds?|fps|footage|shot moves|camera moves)\b"
AUDIO_MARKERS = r"\b(audio|sound|foley|ambience|ambient|room tone|dialogue|voice|music|score|silence|no music|sfx)\b"

SLOT_CHECKS = [
    ("Container / Framing", r"\b(16:9|9:16|4:5|2\.39:1|21:9|3:2|1:1|2:3|wide shot|medium|close[- ]?up|macro|choker|cowboy|full shot|hero|isometric|flat[- ]lay)\b"),
    ("Camera / Geometry", r"\b(\d+mm|eye[- ]level|low[- ]angle|high[- ]angle|overhead|isometric|pitch|elevation|yaw|three[- ]quarter|profile|dolly|orbit|tripod|perspective)\b"),
    ("Lighting / Contrast", r"\b(rembrandt|clamshell|backlight|softbox|key light|rim|kicker|negative fill|global illumination|daylight|golden hour|blue hour|kelvin|\d{3,4}k|\d+:1|studio light)\b"),
    ("Material / Texture", r"\b(matte|frosted|brushed|anodized|linen|wool|silk|leather|travertine|concrete|marble|ceramic|pores|condensation|steam|crystal|titanium|glass|wood|asphalt)\b"),
    ("Space / Depth", r"\b(foreground|midground|background|negative space|safe zone|left \d+|right \d+|depth of field|bokeh|t\d(\.\d)?|f/\d(\.\d)?|third|symmetry)\b"),
    ("Grade / Palette / Medium", r"\b(kodak|cinestill|portra|3d|octane|blender|vector|risograph|anime|photograph|editorial|render|palette|#[0-9a-f]{6}|grain|halation|lut|film)\b"),
]


def load_version() -> dict:
    vf = SKILL_ROOT / "version.json"
    if not vf.exists():
        return {"version": "unknown"}
    return json.loads(vf.read_text(encoding="utf-8"))


def parse_semver(ver: str) -> tuple[int, ...]:
    parts = re.findall(r"\d+", ver)
    return tuple(int(p) for p in parts[:3]) if parts else (0, 0, 0)


def iter_knowledge_files() -> list[Path]:
    files: list[Path] = []
    for folder in ("library", "modes", "examples", "rules", "adapters", "custom"):
        root = SKILL_ROOT / folder
        if root.exists():
            files.extend(sorted(root.rglob("*.md")))
    return files


def cmd_validate(_args: argparse.Namespace) -> int:
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        if not (SKILL_ROOT / rel).is_file():
            errors.append(f"Missing required file: {rel}")

    skill_md = SKILL_ROOT / "SKILL.md"
    if skill_md.is_file():
        text = skill_md.read_text(encoding="utf-8")
        if not text.startswith("---\n") and not text.startswith("---\r\n"):
            errors.append("SKILL.md must start with YAML frontmatter (---)")
        if not re.search(r"^name:\s*visual-prompt-engine\s*$", text, re.MULTILINE):
            errors.append("SKILL.md frontmatter missing 'name: visual-prompt-engine'")
        if not re.search(r"^description:\s*.+", text, re.MULTILINE):
            errors.append("SKILL.md frontmatter missing 'description:'")

        for match in re.findall(r"`((?:modes|library|examples|rules|adapters)/[A-Za-z0-9_./-]+\.md)`", text):
            if not (SKILL_ROOT / match).is_file():
                errors.append(f"SKILL.md references missing file: {match}")

    for pillar in EXPECTED_PILLARS:
        pdir = SKILL_ROOT / "library" / pillar
        if not pdir.is_dir():
            errors.append(f"Missing library pillar directory: library/{pillar}")
            continue
        md_files = list(pdir.glob("*.md"))
        if not md_files:
            errors.append(f"Library pillar has no markdown files: library/{pillar}")
        for md in md_files:
            content = md.read_text(encoding="utf-8")
            if len(content.strip()) < 400:
                errors.append(f"Library file appears too thin (<400 chars): library/{pillar}/{md.name}")

    for mode in EXPECTED_MODES:
        if not (SKILL_ROOT / "modes" / mode).is_file():
            errors.append(f"Missing mode playbook: modes/{mode}")

    try:
        vdata = load_version()
        if not re.match(r"^\d+\.\d+\.\d+$", str(vdata.get("version", ""))):
            errors.append(f"Invalid semver in version.json: {vdata.get('version')}")
    except Exception as exc:
        errors.append(f"Invalid version.json: {exc}")

    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    all_files = iter_knowledge_files()
    print(
        f"VALIDATION PASSED: v{load_version()['version']} | "
        f"{len(EXPECTED_PILLARS)} pillars | {len(EXPECTED_MODES)} modes | "
        f"{len(all_files)} knowledge files checked."
    )
    return 0


def score_prompt(prompt: str, mode: str = "auto") -> dict:
    """Score a prompt 0-100 across six weighted categories.

    Returns a dict with the final score, every category value (0-1), the hard
    gate multipliers applied, the issue list, and whether the prompt passes the
    release gate. Pure function: no printing, so the gate loop and the CLI can
    both use it.
    """
    low = prompt.lower()
    words = prompt.split()
    n_words = len(words)
    sentences = [s for s in re.split(r"[.!?]+", prompt) if s.strip()]
    issues: list[tuple[str, str, str]] = []

    is_video = mode == "video" or (mode == "auto" and re.search(VIDEO_MARKERS, low) is not None)

    # --- C1 Slot coverage (0-1) -------------------------------------------
    present = [label for label, pat in SLOT_CHECKS if re.search(pat, low)]
    missing_slots = [label for label, pat in SLOT_CHECKS if not re.search(pat, low)]
    slot_coverage = len(present) / len(SLOT_CHECKS)
    if missing_slots:
        issues.append((
            "INFO" if len(missing_slots) <= 2 else "WARN",
            f"Missing visual slots ({', '.join(missing_slots)})",
            "Fill empty slots so the model does not fall back to flat, generic defaults.",
        ))

    # --- C2 Specificity (0-1): measurable values, penalised by buzzwords ---
    hits = sum(1 for pat in SPECIFICITY_PATTERNS if re.search(pat, low))
    specificity = min(1.0, hits / 5.0)
    found_buzz = [b for b in BUZZWORDS if re.search(r"\b" + re.escape(b) + r"\b", low)]
    if found_buzz:
        specificity = max(0.0, specificity - 0.15 * len(found_buzz))
        issues.append((
            "WARN",
            f"Empty buzzwords detected ({', '.join(found_buzz)})",
            "Replace hype adjectives with measurable lens, light, ratio and material values.",
        ))

    # --- C3 Coherence (0-1): does this describe an actual image? ----------
    has_subject = any(re.search(p, low) for p in SUBJECT_PATTERNS)
    has_action = any(re.search(p, low) for p in ACTION_PATTERNS)
    # Term density: a word list carries technical tokens with almost no
    # connective prose. Real sentences dilute that ratio.
    tech_tokens = len(re.findall(r"\b\d+\s?(?:mm|k|fps|s)\b|\b[tf]/?\d|\b\d+:\d+\b", low))
    density = tech_tokens / max(1, n_words)
    connectives = len(re.findall(r"\b(?:with|in|on|at|from|against|beside|behind|while|as|and|of|to)\b", low))
    connective_ratio = connectives / max(1, n_words)

    coherence = 1.0
    if not has_subject:
        coherence -= 0.5
        issues.append((
            "ERROR",
            "No identifiable subject",
            "Name what the image is of — a person, product, place or UI element — not just technical parameters.",
        ))
    if not has_action:
        coherence -= 0.2
        issues.append((
            "WARN",
            "No action or state described",
            "Say what the subject is doing or how it sits in the frame.",
        ))
    if density > 0.35 or connective_ratio < 0.08:
        coherence -= 0.3
        issues.append((
            "ERROR",
            "Reads as a keyword list, not a described image",
            "Write flowing sentences that bind terms to the subject and scene, rather than stacking parameters.",
        ))
    coherence = max(0.0, coherence)

    # --- C4 Conflict freedom (0-1) ----------------------------------------
    conflicts = []
    for name, pat_a, pat_b, fix in CONFLICT_RULES:
        if re.search(pat_a, low) and re.search(pat_b, low):
            conflicts.append(name)
            issues.append(("ERROR", f"Conflict — {name}", fix))
    conflict_freedom = max(0.0, 1.0 - 0.5 * len(conflicts))

    # --- C5 Risk freedom (0-1): unmitigated generation hazards ------------
    unmitigated: list[tuple[str, str, str]] = []
    for code, label, hazard, mitigation, advice in RISK_RULES:
        if re.search(hazard, low) and not re.search(mitigation, low):
            unmitigated.append((code, label, advice))
    # Risks compound rather than add: each unmitigated hazard removes a
    # growing share of what remains.
    risk_freedom = 1.0
    for _ in unmitigated:
        risk_freedom *= 0.72
    for code, label, advice in unmitigated:
        issues.append((
            "WARN" if len(unmitigated) < 3 else "ERROR",
            f"Generation risk {code} — {label}",
            advice,
        ))
    if len(unmitigated) >= 3:
        issues.append((
            "ERROR",
            f"Risk stacking — {len(unmitigated)} unmitigated hazards in one frame",
            "Three or more hazards multiply the failure rate. Reduce the shot or split into separate generations and composite.",
        ))

    # --- C6 Structure (0-1): length band and real prose -------------------
    if 60 <= n_words <= 180:
        structure = 1.0
    elif 40 <= n_words < 60 or 180 < n_words <= 220:
        structure = 0.75
    elif 18 <= n_words < 40:
        structure = 0.45
    else:
        structure = 0.2
    if n_words < 18:
        issues.append((
            "WARN",
            f"Prompt is very short ({n_words} words)",
            "Aim for 60-180 words of concrete geometry, light, material and optics.",
        ))
    if len(sentences) < 3 and n_words > 30:
        structure = min(structure, 0.6)
        issues.append((
            "INFO",
            "Few sentence breaks for this length",
            "Order the prompt in the 5 attention zones as separate sentences.",
        ))

    # --- C6 Mode compliance (0-1) -----------------------------------------
    mode_compliance = 1.0
    if is_video:
        cam_moves = re.findall(
            r"\b(dolly[- ]?(?:in|out|push|pull)|whip[- ]?pan|crane[- ]?(?:up|down|boom)|orbit|fpv drone|truck[- ]?(?:left|right))\b",
            low,
        )
        unique_moves = {re.sub(r"[^a-z]", "", m) for m in cam_moves}
        if len(unique_moves) >= 3:
            mode_compliance -= 0.5
            issues.append((
                "ERROR",
                f"Too many competing camera moves ({len(unique_moves)} detected)",
                "Use ONE primary camera trajectory per clip to avoid spatial drift.",
            ))
        if not re.search(AUDIO_MARKERS, low):
            mode_compliance -= 0.5
            issues.append((
                "ERROR",
                "Video prompt has no audio direction (Slot 10)",
                "Add room tone, tactile foley, and either a short dialogue line or an explicit no-music lock.",
            ))
        mode_compliance = max(0.0, mode_compliance)

    categories = {
        "slot_coverage": slot_coverage,
        "specificity": specificity,
        "coherence": coherence,
        "conflict_freedom": conflict_freedom,
        "risk_freedom": risk_freedom,
        "structure": structure,
        "mode_compliance": mode_compliance,
    }

    base = sum(CATEGORY_WEIGHTS[k] * v for k, v in categories.items())

    # Hard multiplicative gates: a fatal flaw cannot be outvoted by volume.
    gates: list[tuple[str, float]] = []
    if not has_subject:
        gates.append(("no subject", 0.40))
    if conflicts:
        gates.append(("unresolved conflict", 0.50))
    if is_video and not re.search(AUDIO_MARKERS, low):
        gates.append(("video missing audio", 0.75))
    if len(unmitigated) >= 3:
        gates.append((f"risk stacking ({len(unmitigated)} hazards)", 0.70))
    multiplier = 1.0
    for _, m in gates:
        multiplier *= m

    score = int(round(100 * base * multiplier))
    score = max(0, min(100, score))

    weakest = min(categories.items(), key=lambda kv: kv[1])
    passes = (
        score >= GATE_PASS_SCORE
        and all(v >= GATE_CATEGORY_FLOOR for v in categories.values())
    )

    return {
        "score": score,
        "categories": categories,
        "gates": gates,
        "issues": issues,
        "words": n_words,
        "is_video": is_video,
        "weakest": weakest,
        "passes": passes,
    }


def cmd_lint(args: argparse.Namespace) -> int:
    if args.file:
        prompt = Path(args.file).read_text(encoding="utf-8").strip()
    elif args.prompt:
        prompt = args.prompt.strip()
    else:
        print("Provide a prompt string or --file <path>.", file=sys.stderr)
        return 2

    res = score_prompt(prompt, mode=getattr(args, "mode", "auto"))
    score = res["score"]
    grade = (
        "A (Director-Grade)" if score >= 90
        else "B (Strong)" if score >= 75
        else "C (Needs Refinement)" if score >= 55
        else "D (Broken / Generic)"
    )
    kind = "video" if res["is_video"] else "image"
    verdict = "RELEASE" if res["passes"] else "HOLD — optimise before delivering"

    print(f"Prompt Score: {score}/100 — {grade} ({res['words']} words, {kind})")
    print(f"Gate (>= {GATE_PASS_SCORE} and every category >= {GATE_CATEGORY_FLOOR:.2f}): {verdict}")

    if getattr(args, "breakdown", False) or not res["passes"]:
        print("\n  Category breakdown (weight x value):")
        for key, val in res["categories"].items():
            w = CATEGORY_WEIGHTS[key]
            flag = "  <- below floor" if val < GATE_CATEGORY_FLOOR else ""
            print(f"    {key:17s} w={w:.2f}  {val:.2f}  (+{100 * w * val:5.1f}){flag}")
        if res["gates"]:
            for name, mult in res["gates"]:
                print(f"    hard gate: {name} (x{mult})")

    if not res["issues"]:
        print("\n  OK  Zero conflicts, zero buzzword spam, coherent and fully specified.")
        return 0

    print("")
    for sev, title, fix in res["issues"]:
        print(f"  [{sev}] {title}")
        print(f"         Fix: {fix}")
    return 0 if res["passes"] else 1


CATEGORY_REMEDIES = {
    "slot_coverage": "Fill the empty slots from the 8-slot matrix — each missing slot is a decision handed to generic defaults.",
    "specificity": "Replace adjectives with measurable values: focal length in mm, T-stop, Kelvin, contrast ratio, hex colour, angle in degrees.",
    "coherence": "Name the subject and what it is doing, then bind every technical term to it in flowing sentences.",
    "conflict_freedom": "Resolve the flagged optical/tonal contradiction — commit to one side of it.",
    "risk_freedom": "Mitigate the flagged generation hazards (library/16-generation-risk/): remove them from frame, simplify the material, shrink them in frame, or constrain the structure explicitly.",
    "structure": "Rewrite as 5 ordered sentences (container & camera, subject & material, depth & space, light & atmosphere, optics & grade) within 60-180 words.",
    "mode_compliance": "For video: keep ONE primary camera move and add Slot 10 audio (room tone, foley, dialogue or an explicit no-music lock).",
}


def cmd_gate(args: argparse.Namespace) -> int:
    """Apply the release gate to a prompt and report the optimisation plan.

    This is the machine-checkable half of the quality gate. It does not rewrite
    the prompt itself (the agent does that, following SKILL.md section 5); it
    decides whether a prompt may be released, and if not, which category to fix
    first and how.
    """
    if args.file:
        prompt = Path(args.file).read_text(encoding="utf-8").strip()
    elif args.prompt:
        prompt = args.prompt.strip()
    else:
        print("Provide a prompt string or --file <path>.", file=sys.stderr)
        return 2

    res = score_prompt(prompt, mode=args.mode)
    score = res["score"]
    cats = res["categories"]
    below = {k: v for k, v in cats.items() if v < GATE_CATEGORY_FLOOR}

    print(f"RELEASE GATE — threshold {GATE_PASS_SCORE}/100, category floor {GATE_CATEGORY_FLOOR:.2f}")
    print(f"Score: {score}/100 ({res['words']} words, {'video' if res['is_video'] else 'image'})")

    if res["passes"]:
        print("Verdict: PASS — cleared for delivery to the user.")
        return 0

    print("Verdict: HOLD — do not deliver; optimise and re-score.\n")
    if score < GATE_PASS_SCORE:
        print(f"  Reason: score {score} is below the {GATE_PASS_SCORE} threshold.")
    for key, val in sorted(below.items(), key=lambda kv: kv[1]):
        gain = 100 * CATEGORY_WEIGHTS[key] * (1.0 - val)
        print(f"  Reason: {key} = {val:.2f} is below the {GATE_CATEGORY_FLOOR:.2f} floor (up to +{gain:.1f} available).")

    order = sorted(cats.items(), key=lambda kv: CATEGORY_WEIGHTS[kv[0]] * (1.0 - kv[1]), reverse=True)
    print("\n  Optimisation order (largest score gain first):")
    for rank, (key, val) in enumerate(order, start=1):
        gain = 100 * CATEGORY_WEIGHTS[key] * (1.0 - val)
        if gain < 0.5:
            continue
        print(f"   {rank}. {key} ({val:.2f}, +{gain:.1f} available)")
        print(f"      {CATEGORY_REMEDIES[key]}")

    if res["gates"]:
        print("\n  Hard gates currently multiplying the score:")
        for name, mult in res["gates"]:
            print(f"   - {name} (x{mult}) — clearing this alone raises the score by {int((1/mult - 1) * 100)}%.")

    print(f"\n  Loop policy: optimise and re-score, up to {GATE_MAX_PASSES} passes.")
    print("  If still below threshold after the final pass, deliver the best version")
    print("  with its score and state plainly what remains unresolved and what input is missing.")
    return 1


def cmd_check_update(_args: argparse.Namespace) -> int:
    local = load_version()
    local_ver = str(local.get("version", "0.0.0"))
    repo = local.get("repository", "Masethung-Creative/Visual-Prompt-Engine")
    branch = local.get("branch", "main")
    url = f"https://raw.githubusercontent.com/{repo}/{branch}/plugins/visual-prompt-engine/skills/visual-prompt-engine/version.json"

    print(f"Installed version: v{local_ver}")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "visual-prompt-engine-cli"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            remote = json.loads(resp.read().decode("utf-8"))
        remote_ver = str(remote.get("version", "0.0.0"))
        print(f"Latest on GitHub:  v{remote_ver}")
        if parse_semver(remote_ver) > parse_semver(local_ver):
            print("\nUpdate available! Run:")
            print(f'  Windows: & ([scriptblock]::Create((irm https://raw.githubusercontent.com/{repo}/{branch}/install.ps1))) -Agent antigravity -Update')
            print(f"  macOS/Linux: curl -fsSL https://raw.githubusercontent.com/{repo}/{branch}/install.sh | bash -s -- --agent antigravity --update")
            return 0
        print("Status: You are up to date.")
        return 0
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        print(f"Offline or network blocked ({exc}). Run the installer with -Update / --update when online.")
        return 0


def cmd_audit(_args: argparse.Namespace) -> int:
    print(f"Visual Prompt Engine v{load_version().get('version')} — Depth, Flow & Term Count Audit\n")
    print(f"{'Pillar':28s} | {'Files':>5s} | {'KB':>5s} | {'Secs':>4s} | {'Terms':>5s} | {'Prompts':>7s} | Status")
    print("-" * 80)
    tot_files = tot_secs = tot_terms = tot_prompts = 0
    tot_kb = 0.0
    for pillar_id in EXPECTED_PILLARS:
        pdir = SKILL_ROOT / "library" / pillar_id
        files = sorted(pdir.glob("*.md")) if pdir.is_dir() else []
        kb = sum(f.stat().st_size for f in files) / 1024.0
        secs = terms = prompts = 0
        for f in files:
            raw = f.read_text(encoding="utf-8")
            secs += len(re.findall(r"^#{2,3}\s+", raw, re.MULTILINE))
            terms += len(re.findall(r"^(?:## |### |\* \*\*|\| \*\*\d|\s+\d+\.\s+\*)", raw, re.MULTILINE))
            prompts += len(re.findall(r'`"([^"]{18,})"`', raw))
        tot_files += len(files)
        tot_kb += kb
        tot_secs += secs
        tot_terms += terms
        tot_prompts += prompts
        status = "DEEP" if (kb >= 8.0 and prompts >= 10) else "SOLID" if (kb >= 3.0 and secs >= 4) else "THIN"
        print(f"{pillar_id:28s} | {len(files):5d} | {kb:5.1f} | {secs:4d} | {terms:5d} | {prompts:7d} | {status}")
    print("-" * 80)
    print(f"{f'TOTAL ({len(EXPECTED_PILLARS)} Pillars)':28s} | {tot_files:5d} | {tot_kb:5.1f} | {tot_secs:4d} | {tot_terms:5d} | {tot_prompts:7d} | OK")
    return 0


def extract_sections(md_text: str) -> list[dict]:
    """Parse markdown headings and key metadata for the interactive web explorer."""
    sections: list[dict] = []
    current: dict | None = None
    lines = md_text.splitlines()
    for line in lines:
        m = re.match(r"^(#{2,3})\s+(.+?)\s*$", line)
        if m:
            if current:
                sections.append(current)
            level = len(m.group(1))
            title = m.group(2).strip()
            current = {
                "level": level,
                "title": title,
                "concept": "",
                "prompts": [],
                "body_lines": [],
            }
        elif current is not None:
            current["body_lines"].append(line)
            if not current["concept"] and ("**Concept" in line or "**Visual Idea" in line):
                current["concept"] = re.sub(r"^\*\s*\*\*[^*]+\*\*\s*", "", line).strip()
            for q in re.findall(r'`"([^"]{18,})"`', line):
                if q not in current["prompts"]:
                    current["prompts"].append(q)
    if current:
        sections.append(current)

    for sec in sections:
        sec["markdown"] = "\n".join(sec.pop("body_lines")).strip()
    return sections


def cmd_build_catalog(args: argparse.Namespace) -> int:
    vdata = load_version()
    out_path = Path(args.out) if args.out else (REPO_ROOT / "docs" / "catalog.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    pillars_data = []
    for pillar_id in EXPECTED_PILLARS:
        title, zone = PILLAR_META[pillar_id]
        pdir = SKILL_ROOT / "library" / pillar_id
        files_data = []
        for md in sorted(pdir.glob("*.md")):
            raw = md.read_text(encoding="utf-8")
            h1 = re.search(r"^#\s+(.+)$", raw, re.MULTILINE)
            quote = re.findall(r"^>\s*(.+)$", raw, re.MULTILINE)
            files_data.append({
                "file": md.name,
                "path": f"library/{pillar_id}/{md.name}",
                "title": h1.group(1).strip() if h1 else md.stem,
                "summary": " ".join(quote[:3]).strip(),
                "sections": extract_sections(raw),
            })
        pillar_sections = sum(len(f["sections"]) for f in files_data)
        pillar_prompts = sum(sum(len(s["prompts"]) for s in f["sections"]) for f in files_data)
        pillars_data.append({
            "id": pillar_id,
            "number": pillar_id.split("-")[0],
            "title": title,
            "zone": zone,
            "section_count": pillar_sections,
            "prompt_count": pillar_prompts,
            "files": files_data,
        })

    modes_data = []
    for mode_file in EXPECTED_MODES:
        md = SKILL_ROOT / "modes" / mode_file
        raw = md.read_text(encoding="utf-8")
        h1 = re.search(r"^#\s+(.+)$", raw, re.MULTILINE)
        use_when = re.search(r">\s*\*\*Use When:\*\*\s*(.+)", raw)
        modes_data.append({
            "file": mode_file,
            "title": h1.group(1).strip() if h1 else md.stem,
            "use_when": use_when.group(1).strip() if use_when else "",
            "markdown": raw.strip(),
        })

    examples_data = []
    for ex_file in ("image-and-ui-examples.md", "video-and-storyboard-examples.md"):
        md = SKILL_ROOT / "examples" / ex_file
        if md.is_file():
            raw = md.read_text(encoding="utf-8")
            for sec in extract_sections(raw):
                if sec["level"] == 2:
                    examples_data.append({
                        "source": ex_file,
                        "title": sec["title"],
                        "markdown": sec["markdown"],
                    })

    # Parse 30-entry optical dictionary table rows
    dict_entries = []
    dict_path = SKILL_ROOT / "rules" / "optical-translation-dict.md"
    if dict_path.is_file():
        for line in dict_path.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\|\s*(\d{2})\s*\|\s*\*\*(.+?)\*\*\s*\|\s*(.+?)\s*\|$", line)
            if m:
                dict_entries.append({
                    "id": m.group(1),
                    "intent": m.group(2).strip(),
                    "telemetry": m.group(3).strip(),
                })

    catalog = {
        "name": vdata.get("name", "visual-prompt-engine"),
        "version": vdata.get("version", "2.1.0"),
        "updated_at": vdata.get("updated_at", ""),
        "repository": f"https://github.com/{vdata.get('repository', 'Masethung-Creative/Visual-Prompt-Engine')}",
        "portable_core": _build_portable_text("core"),
        "stats": {
            "pillars": len(pillars_data),
            "pillar_files": sum(len(p["files"]) for p in pillars_data),
            "sections": sum(p["section_count"] for p in pillars_data),
            "prompt_terms": sum(p["prompt_count"] for p in pillars_data),
            "modes": len(modes_data),
            "examples": len(examples_data),
            "dictionary_entries": len(dict_entries),
        },
        "pillars": pillars_data,
        "modes": modes_data,
        "examples": examples_data,
        "dictionary": dict_entries,
    }

    out_path.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"CATALOG BUILT: {out_path} | v{catalog['version']} | "
        f"{catalog['stats']['pillars']} pillars ({catalog['stats']['pillar_files']} files) | "
        f"{catalog['stats']['modes']} modes | {catalog['stats']['examples']} examples | "
        f"{catalog['stats']['dictionary_entries']} dictionary entries."
    )
    return 0


# ---------------------------------------------------------------------------
# Portable prompt + ChatGPT ZIP builders (for ChatGPT, Gemini Gems & any chat)
# ---------------------------------------------------------------------------

# Files concatenated, in order, into the Knowledge-file sized "full" portable
# prompt. These are the decision backbone the engine needs on any host that
# cannot read the multi-file skill folder (ChatGPT Knowledge, Gemini, etc.).
PORTABLE_FULL_FILES = [
    "SKILL.md",
    "rules/prompt-grammar.md",
    "rules/compatibility.md",
    "rules/optical-translation-dict.md",
    "adapters/universal.md",
    "TERM_SCHEMA.md",
    "library/INDEX.md",
    "adapters/platform-adapters.md",
]

# The "core" build is a purpose-written condensed system prompt that fits in a
# small Instructions / Gem box (target < 8000 characters). It is authored here
# rather than concatenated so it stays inside tight host limits.
PORTABLE_CORE_BODY = """## Routing — pick the mode, then decide every slot

Match the request to ONE mode: 1 Problem-to-Concept (open brief -> 3 directions + prompts) · 2 Text-to-Image · 3 Image-to-Image (edit/inpaint/outpaint/relight/placement) · 4 Text-to-Video · 5 Image-to-Video (no morph/drift) · 6 Start-to-End Frame · 7 Video-to-Video (restyle/recam/motion transfer) · 8 Reverse Engineer (image or video -> prompt) · 9 Prompt Optimizer · 10 Storyboard (3-10 shots with continuity locks).

## The 8-slot visual matrix (fill every relevant slot; an empty slot hands the choice to generic defaults)

1. Container & Framing — medium/style, aspect ratio, shot scale, safe anatomical cut-line, subject ratio, platform safe zone.
2. Camera Geometry — physical height, pitch°, yaw°, roll°, horizon ratio, projection (1/2/3-pt, isometric, orthographic).
3. Subject & Material — archetype/product/UI element, color-bound micro-textures, pose/gesture, expression, gaze & lead room.
4. Z-Depth & Space — foreground anchor, midground placement, background world, positive:negative space & copy safe zone.
5. Lighting — key clock angle & pattern, key:fill contrast ratio, black negative fill, rim/kicker/practicals, Kelvin split.
6. Atmosphere & Physics — haze/god-rays, particulates, surface specularity/wet reflections, shadow edge hardness.
7. Optics / Medium Craft — focal length, spherical/anamorphic, T-stop/DoF, bokeh shape, shutter/filter (or 3D shader / vector craft).
8. Capture, Grade & Palette — sensor/film stock (or 3D/UI system), grain/halation, LUT/curve, 60:30:10 harmony & brand HEX.
Video adds Slot 9 (one primary motion rig + physics lag) and Slot 10 (native audio soundscape).

## Translate vague mood/brand words into measurable craft
Never output empty hype ("cinematic", "epic", "8k", "masterpiece", "hyperrealistic", "trending", "unreal engine 5", "award winning"). Convert feeling -> physics: trustworthy/corporate = eye-level 35-50mm, soft 2:1 key, 5600K, generous negative space · premium/luxury = single-source hard key, deep black fill, 85-105mm, matte materials, restrained palette · energetic = Dutch tilt, hard rim, saturated complementary palette · appetizing food = warm 3200-5200K, 3/4 backlight, condensation/steam. Bind colors directly before the noun they belong to.

## Compatibility — refuse these conflicts
Macro/ECU with extreme-wide vista · fisheye with plumb/telephoto straight verticals · wide-open bokeh (T1.2-1.4) with "everything sharp/deep focus" · ultra-wide 12-18mm for a flattering beauty close-up (use 65-105mm) · high-key/shadowless with noir chiaroscuro 16:1+ · ring-light with deep Rembrandt shadows · cold fluorescent green on food/beverage · low upward pitch while looking down · extreme-wide while rendering pores/iris detail · plumb bilateral symmetry with a Dutch tilt · cropping across a joint (knee/ankle/wrist/elbow/chin — crop at mid-calf, mid-thigh, waist, sternum or collarbone) · 3+ competing camera moves in one clip.

## Output format (ready to paste)
```
## [Shot / Asset Name] — [one-line strategic intent]
**Telemetry Matrix** — one row per filled slot (1-8, +9/10 for video).
**Universal Prompt** — 80-180 words, 5 ordered zones: 1 container/medium/camera geometry;
 2 hero subject + color-bound material + blocking/gaze; 3 foreground/background/negative-space;
 4 lighting direction+Kelvin+ratio+atmosphere; 5 optics+sensor/film+color finish;
 (6 video: one motion trajectory + physics lag + audio).
**[Platform block]** — only if asked (Midjourney --ar/::, SDXL/ComfyUI weights, Veo/Kling). Default output uses zero model-specific flags.
**Variations** — 2-3 one-line slot swaps.
```

## MANDATORY RELEASE GATE — never deliver a prompt scoring under 90

Score every draft silently before showing it. Only a passing version is delivered.

Score = 100 x sum(weight x category) x product(hard gate multipliers)

| Category (0.00-1.00) | Weight | Measures |
| --- | --- | --- |
| Slot Coverage | 0.26 | fraction of the 8 slots actually decided |
| Specificity | 0.18 | measurable values present (mm, T-stop, Kelvin, ratio, hex, degrees); each buzzword -0.15 |
| Coherence | 0.18 | named subject (-0.5 if absent) + action/state (-0.2) + prose not a keyword list (-0.3) |
| Conflict Freedom | 0.13 | 1.00 minus 0.5 per unresolved conflict from the list above |
| Risk Freedom | 0.12 | x0.72 per unmitigated generation hazard (see the risk register below) |
| Structure | 0.08 | 60-180 words in the 5 ordered zones |
| Mode Compliance | 0.05 | video: one primary camera move (-0.5) and audio present (-0.5) |

Hard gate multipliers, applied to the whole score so a fatal flaw cannot be outvoted by adding vocabulary:
no identifiable subject **x0.40** · any unresolved conflict **x0.50** · three or more unmitigated hazards **x0.70** · video with no audio direction **x0.75**.

## Generation risk register — mitigate before delivering
These fail often even in a well-specified prompt; each counts only when left unmitigated.
R1 hands on an object (crop out, or "fingers separated and uncrossed") · R2 visible teeth (closed-lip smile) · R3 legible text/logos/numerals (under ~12 chars and large in frame, or reserve a blank panel and composite) · R4 clear glass/refraction (prefer frosted/satin/tinted on a plain backdrop) · R5 mirrors (angle away, or diffuse sheen) · R6 crowds/background faces (out of focus, turned away) · R7 fur/fine hair edges (rim kicker on a darker background) · R8 paired features drifting (state both eyes matching) · R9 limb count (both arms visible, uncrossed) · R10 dense mechanical detail (oblique angle or shallow DoF) · R11 scale coherence (give a reference object) · R12 impossible lighting (one key, shadows consistent).
**Risk stacking:** 3+ hazards in one frame multiply the failure rate — reduce the shot, or split into separate generations and composite, and say so.

## Exclusion grammar — never write "no X"
State the desired condition affirmatively: "no clutter" -> "a clean unobstructed matte backdrop"; "no text" -> "a blank unmarked surface"; "no hands" -> "cropped at the sternum". Strongest is exclusion by selection — a medium, shot scale or material that structurally precludes the problem. Use a real negative channel, where one exists, for artefact terms only (lowres, watermark, duplicate, deformed), never for composition.

Loop:
1. Draft. 2. Score all six categories. 3. If score >= 90 AND every category >= 0.70, deliver.
4. Otherwise fix the category with the largest available gain first — weight x (1 - value) — and re-score.
5. Repeat up to 4 passes. 6. If still under 90 after the 4th pass, deliver the best version anyway,
state its score, name which categories remain weak, and ask for the specific missing input
(subject, brand, platform, mood). Never loop silently; never withhold output indefinitely.

## Final quality bar
No empty critical slots · zero buzzword filler · zero compatibility conflicts · safe anatomical cut-lines · color bound before nouns · UI/ad copy negative space kept quiet · one primary camera move per clip · real people/copyrighted IP described via original visual function, never by name.
"""
# Dev-only paths excluded from the ChatGPT skill ZIP (the host runs no Python).
ZIP_SKIP_DIRS = {"__pycache__"}
ZIP_SKIP_NAMES = {".DS_Store"}


def _strip_frontmatter(text: str) -> str:
    """Remove a leading YAML frontmatter block so it is not duplicated mid-file."""
    if text.startswith("---"):
        parts = text.split("\n", 1)
        rest = parts[1] if len(parts) > 1 else ""
        end = re.search(r"^---\s*$", rest, re.MULTILINE)
        if end:
            return rest[end.end():].lstrip("\n")
    return text


def _skill_description() -> str:
    skill_md = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    m = re.search(r"^description:\s*(.+)$", skill_md, re.MULTILINE)
    return m.group(1).strip() if m else ""


# The smallest useful build: fits a ~4,000-character Gem instruction box.
# Keeps the slot matrix, the gate, the top hazards and the output shape.
PORTABLE_MINI_BODY = """## Decide every slot before writing
1 Container & Framing — medium, aspect ratio, shot scale, safe cut-line. 2 Camera Geometry — height, pitch, yaw, roll, projection.
3 Subject & Material — who/what, color-bound textures, pose, expression, gaze. 4 Z-Depth & Space — foreground, background, negative space for copy.
5 Lighting — key clock angle, Kelvin, key:fill ratio, negative fill, rim. 6 Atmosphere — haze, particulates, specularity, shadow edge.
7 Optics — focal length, T-stop, DoF, bokeh, shutter (or 3D/vector craft). 8 Capture & Grade — sensor/film, grain, LUT, palette & brand hex.
Video adds: one primary camera move with physics lag, and a native audio line.

## Write it as 5 ordered sentences, 80-180 words
1 container/medium/camera geometry · 2 subject + material + blocking/gaze · 3 foreground/background/negative space · 4 light direction + Kelvin + ratio + atmosphere · 5 optics + sensor/film + grade. Video adds motion + audio.

## Never
Empty hype ("cinematic", "epic", "8k", "masterpiece", "hyperrealistic", "trending"). Write measurable values instead: mm, T-stop, Kelvin, ratios, degrees, hex.
Never write "no X" — state the desired condition: "no clutter" -> "a clean unobstructed matte backdrop"; "no hands" -> "cropped at the sternum".
Never combine: macro with extreme-wide · fisheye with straight verticals · T1.4 bokeh with "everything sharp" · 12-18mm with a flattering beauty close-up · high-key with noir 16:1 · low upward pitch with looking down · symmetry with a Dutch tilt · a crop across a joint · 3+ camera moves in one clip.

## Generation hazards — mitigate or the image fails
Hands on an object (crop out, or "fingers separated and uncrossed") · visible teeth (closed-lip smile) · legible text (under ~12 characters and large in frame, or reserve a blank panel and composite) · clear glass (prefer frosted/tinted on a plain backdrop) · mirrors (angle away) · background faces (out of focus, turned away) · fur/hair edges (rim kicker) · dense mechanical detail (oblique or shallow DoF). Three or more in one frame: reduce the shot or split into separate generations, and say so.

## Release gate — do not deliver below 90
Score each draft: slot coverage 0.26 · specificity 0.18 · coherence 0.18 (a named subject, an action, real prose — not a keyword list) · conflict freedom 0.13 · risk freedom 0.12 · structure 0.08 · video compliance 0.05. Multiply the total by 0.40 if there is no subject, 0.50 if a conflict is unresolved, 0.70 if three or more hazards stack, 0.75 if a video prompt has no audio.
Deliver only at >= 90 with every category >= 0.70. Otherwise fix the weakest category and re-score, up to 4 passes; if it still falls short, deliver the best version, give its score, say what is weak, and ask for the missing input.

## Output
Shot name + one-line intent · the slot table · the universal prompt (no model-specific flags unless asked) · 2-3 one-line variations.
"""


def _portable_header(ver: str, variant: str) -> str:
    if variant == "mini":
        return (
            f"# Visual Prompt Engine v{ver} — Portable System Prompt (mini)\n\n"
            "> **Role:** You ARE the Visual Prompt Engine. Turn any visual request into a "
            "measurable, model-agnostic image or video prompt using the slots, rules and "
            "release gate below. Replace vague hype with geometry, light, material and optics.\n\n"
            "---\n\n"
        )
    return (
        f"# Visual Prompt Engine v{ver} — Portable System Prompt ({variant})\n\n"
        "> **Role:** You ARE the Visual Prompt Engine. When a user asks for an AI "
        "image/video prompt, art-direction concept, storyboard, UI/ad visual, "
        "image-to-prompt breakdown, or prompt fix, follow the routing, the 8-slot "
        "matrix, the rules, and the release gate below. Replace vague hype with "
        "measurable geometry, light, material, motion and layout.\n\n"
        "---\n\n"
    )


def _portable_footer(ver: str, variant: str = "core") -> str:
    if variant == "mini":
        return (
            f"\n---\nCondensed build v{ver}. The full library (16 pillars, 10 modes, "
            "worked examples) is open source; a host with native Agent Skill support can "
            "install the complete skill folder instead.\n"
        )
    return (
        "\n---\n\n"
        "## Portable Usage Notes\n"
        "* This build carries the decision framework. The full modular library "
        "(16 pillars, 10 modes, 10 worked examples) lives in the open-source "
        f"repository at v{ver}.\n"
        "* On a host with native Agent Skill support (Claude, ChatGPT Business/"
        "Enterprise/Edu, Codex, Antigravity), install the full `SKILL.md` folder "
        "instead for complete depth.\n"
    )


def _build_portable_text(variant: str) -> str:
    vdata = load_version()
    ver = vdata.get("version", "0.0.0")
    parts = [_portable_header(ver, variant)]

    if variant == "mini":
        parts.append(PORTABLE_MINI_BODY.strip() + "\n")
    elif variant == "core":
        parts.append(PORTABLE_CORE_BODY.strip() + "\n")
    else:
        for rel in PORTABLE_FULL_FILES:
            path = SKILL_ROOT / rel
            if not path.is_file():
                continue
            body = _strip_frontmatter(path.read_text(encoding="utf-8")).strip()
            parts.append(f"<!-- source: {rel} -->\n\n{body}\n")

    parts.append(_portable_footer(ver, variant))
    return "\n".join(parts)


#  Host instruction-box limits are counted in CHARACTERS, not bytes, and the
#  file contains multi-byte punctuation, so every check below uses len(str).
PORTABLE_LIMITS = {
    "mini": (4000, "fits a Gemini Gem box (~4,000 chars)"),
    "core": (8000, "fits a ChatGPT Custom GPT / Project Instructions box (8,000 chars)"),
    "full": (None, "use as a Knowledge file / API system prompt"),
}


def cmd_build_portable(args: argparse.Namespace) -> int:
    out_dir = Path(args.out) if args.out else (REPO_ROOT / "dist")
    out_dir.mkdir(parents=True, exist_ok=True)

    written = []
    for variant in ("mini", "core", "full"):
        text = _build_portable_text(variant)
        out_path = out_dir / f"portable-{variant}.md"
        out_path.write_text(text, encoding="utf-8")
        written.append((out_path, text, variant))

    failed = False
    for path, text, variant in written:
        chars = len(text)
        limit, label = PORTABLE_LIMITS[variant]
        status = ""
        if limit is not None:
            if chars > limit:
                status = f"  !! OVER the {limit}-char limit by {chars - limit}"
                failed = True
            else:
                status = f"  ({limit - chars} chars headroom)"
        print(f"PORTABLE BUILT: {path} ({chars} chars) — {label}{status}")
    return 1 if failed else 0


def cmd_build_chatgpt_zip(args: argparse.Namespace) -> int:
    out_path = Path(args.out) if args.out else (REPO_ROOT / "dist" / "visual-prompt-engine-chatgpt.zip")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if not (SKILL_ROOT / "SKILL.md").is_file():
        print("SKILL.md not found; cannot build ChatGPT ZIP.", file=sys.stderr)
        return 1

    count = 0
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(SKILL_ROOT.rglob("*")):
            if path.is_dir():
                continue
            if any(part in ZIP_SKIP_DIRS for part in path.parts):
                continue
            if path.name in ZIP_SKIP_NAMES or path.suffix == ".pyc":
                continue
            # Arc path: <skill-name>/<relative path> so ChatGPT sees one skill folder.
            arcname = Path(SKILL_ROOT.name) / path.relative_to(SKILL_ROOT)
            zf.write(path, arcname.as_posix())
            count += 1

    size_kb = out_path.stat().st_size / 1024.0
    print(
        f"CHATGPT ZIP BUILT: {out_path} ({count} files, {size_kb:.1f} KB)\n"
        "  Install: ChatGPT -> Plugins -> Skills tab -> Add -> Upload from your computer."
    )
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    query = args.query.lower()
    hits = 0
    for path in iter_knowledge_files():
        rel = path.relative_to(SKILL_ROOT).as_posix()
        lines = path.read_text(encoding="utf-8").splitlines()
        for idx, line in enumerate(lines, start=1):
            if query in line.lower():
                snippet = line.strip()
                if len(snippet) > 120:
                    snippet = snippet[:117] + "..."
                print(f"{rel}:{idx}: {snippet}")
                hits += 1
                if hits >= args.limit:
                    print(f"... (stopped at limit={args.limit}; pass --limit to see more)")
                    return 0
    if hits == 0:
        print(f"No matches found for '{args.query}'. Consider capturing this as a new Term Card in custom/.")
    else:
        print(f"\nFound {hits} match(es) for '{args.query}'.")
    return 0


def cmd_list(_args: argparse.Namespace) -> int:
    print(f"Visual Prompt Engine v{load_version().get('version')} — Taxonomy & Modes\n")
    print(f"Library Pillars ({len(EXPECTED_PILLARS)}):")
    for pillar in EXPECTED_PILLARS:
        pdir = SKILL_ROOT / "library" / pillar
        files = sorted(f.name for f in pdir.glob("*.md")) if pdir.is_dir() else []
        print(f"  - {pillar}: {', '.join(files)}")
    print("\nModes (10):")
    for mode in EXPECTED_MODES:
        print(f"  - modes/{mode}")
    custom_dir = SKILL_ROOT / "custom"
    custom_files = [f.name for f in sorted(custom_dir.glob("*.md")) if f.name != "README.md"] if custom_dir.is_dir() else []
    print(f"\nCustom User Terms ({len(custom_files)}): {', '.join(custom_files) if custom_files else 'none yet'}")
    return 0


def cmd_info(_args: argparse.Namespace) -> int:
    vdata = load_version()
    all_files = iter_knowledge_files()
    total_kb = sum(f.stat().st_size for f in all_files) / 1024.0
    print(f"Name:       {vdata.get('name', 'visual-prompt-engine')}")
    print(f"Version:    v{vdata.get('version', 'unknown')} (schema v{vdata.get('schema_version', '?')})")
    print(f"Updated:    {vdata.get('updated_at', 'unknown')}")
    print(f"Repository: https://github.com/{vdata.get('repository', 'Masethung-Creative/Visual-Prompt-Engine')}")
    print(f"Library:    {len(EXPECTED_PILLARS)} pillars, {len(EXPECTED_MODES)} modes, {len(all_files)} files ({total_kb:.1f} KB)")
    print("Update cmd: install.ps1 -Agent antigravity -Update  |  ./install.sh --agent antigravity --update")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Visual Prompt Engine CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("validate", help="Validate skill structure, manifests, pillars, modes, examples, and links")
    sub.add_parser("audit", help="Audit every pillar for recursive depth, ordering, and term/prompt counts")

    p_lint = sub.add_parser("lint", help="Score a prompt 0-100 across six weighted categories and apply the release gate")
    p_lint.add_argument("prompt", nargs="?", help="Prompt text to lint")
    p_lint.add_argument("--file", help="Path to a text file containing the prompt to lint")
    p_lint.add_argument("--mode", choices=["auto", "image", "video"], default="auto",
                        help="Scoring mode; video additionally enforces Slots 9/10 (default: auto-detect)")
    p_lint.add_argument("--breakdown", action="store_true", help="Always show the per-category score breakdown")

    p_gate = sub.add_parser("gate", help="Apply the release gate: decide whether a prompt may be delivered, or what to optimise first")
    p_gate.add_argument("prompt", nargs="?", help="Prompt text to gate")
    p_gate.add_argument("--file", help="Path to a text file containing the prompt")
    p_gate.add_argument("--mode", choices=["auto", "image", "video"], default="auto",
                        help="Scoring mode (default: auto-detect)")

    sub.add_parser("check-update", help="Check GitHub for a newer Visual Prompt Engine release")

    p_cat = sub.add_parser("build-catalog", help="Build docs/catalog.json for the Interactive Taxonomy Explorer")
    p_cat.add_argument("--out", help="Custom output path for catalog.json")

    p_port = sub.add_parser("build-portable", help="Build single-file portable prompts (ChatGPT GPT / Gemini Gem / any chat) into dist/")
    p_port.add_argument("--out", help="Custom output directory for portable-*.md (default: dist/)")

    p_zip = sub.add_parser("build-chatgpt-zip", help="Build an uploadable ChatGPT skill ZIP into dist/")
    p_zip.add_argument("--out", help="Custom output path for the .zip")

    p_search = sub.add_parser("search", help="Search visual terms across all pillars, modes, examples, rules, and custom/")
    p_search.add_argument("query", help="Keyword or visual concept to search (e.g. 'choker', 'bento', 'dolly')")
    p_search.add_argument("--limit", type=int, default=25, help="Max results to display (default: 25)")

    sub.add_parser("list", help="List all pillars, 10 modes, and custom user files")
    sub.add_parser("info", help="Show installed version, stats, and update command")

    args = parser.parse_args()
    handlers = {
        "validate": cmd_validate,
        "audit": cmd_audit,
        "lint": cmd_lint,
        "gate": cmd_gate,
        "check-update": cmd_check_update,
        "build-catalog": cmd_build_catalog,
        "build-portable": cmd_build_portable,
        "build-chatgpt-zip": cmd_build_chatgpt_zip,
        "search": cmd_search,
        "list": cmd_list,
        "info": cmd_info,
    }
    return handlers[args.command](args)


if __name__ == "__main__":
    sys.exit(main())
