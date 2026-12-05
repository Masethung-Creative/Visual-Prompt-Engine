# Visual Prompt Engine — 4-Level Concept-First Term Card Schema

Every library file in `library/` follows this standard recursive depth model so both **humans (for study)** and **AI agents (for deterministic prompting)** can drill from top-level concepts straight down to prompt execution.

## Recursive Depth Structure

```text
Level 0: PILLAR          →  Domain discipline (e.g., 01. Shot Scale & Framing)
Level 1: CATEGORY        →  What is it? What is the visual idea behind it? How many types exist?
Level 2: SUB-TYPE        →  What is this exact type? Why does it work psychologically/functionally?
                            What sub-variations exist inside it?
Level 3: PROMPT LEAF     →  Exact prompt phrasing, technical pairings, conflict rules, and use cases
```

## Standard Term Card Fields

Every Level-2 sub-type or Level-3 technique entry must cover these core fields (either as structured subsections or compact tables for dense numeric continuums):

| Field | Purpose |
| :--- | :--- |
| **Term & Code** | Canonical industry name, abbreviation, and aliases (e.g., `Choker Close-Up (CCU)`) |
| **Concept / Idea Behind It** | Plain-English explanation of *why* this visual choice works on the viewer's eye or brain |
| **Visual Anatomy / Specs** | Concrete measurable boundaries (frame %, cut-line, angle°, focal mm, ratio, IRE, Kelvin, UI grid) |
| **Sub-Variations** | Distinct ways the technique is applied across cinema, advertising, or digital design |
| **Exact Prompt Terms** | Paste-ready natural-language visual descriptors (physical nouns/geometry—never empty buzzwords) |
| **Best Pairings** | Lenses, lighting, angles, or mediums that reinforce the effect |
| **Conflicts / Never Mix** | Contradictory terms that break realism or average into visual mush |
| **Best Use Cases** | Where it shines (Cinema, Product Ad, Beauty, Food, UI/UX Hero, Social Reels, etc.) |

## Contribution & Auto-Update Contract

* Core library files live in `library/01-shots/` through `library/15-consistency-continuity/`.
* User-authored or gap-captured terms live in `custom/` (never overwritten by `--update`).
* Validate any new or edited Term Card with `python scripts/vpe.py validate`.
