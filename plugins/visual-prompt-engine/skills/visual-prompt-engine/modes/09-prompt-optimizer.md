# Mode 09 — Prompt Optimizer / Prompt Doctor (`modes/09-prompt-optimizer.md`)

> **Use When:** The user already has a draft prompt (or a disappointing AI output) and says *"fix this prompt"*, *"optimize it"*, *"make it look less AI"*, or *"why did this come out flat/weird?"*

## Required Library Reads
* `rules/compatibility.md`
* `rules/prompt-grammar.md`
* `rules/optical-translation-dict.md`
* Any specific pillar where the user's draft is weak (`01-shots`, `05-lighting`, `09-art-direction`, `12-ui-ux-digital`, etc.)

## Execution Workflow
1. **Run the 5-Point Prompt Diagnosis:**
   * **Buzzword Audit:** Flag empty filler (`"8k, cinematic, masterpiece, ultra-detailed, epic"`).
   * **Conflict Audit (`rules/compatibility.md`):** Spot optical, lighting, cut-line, motion, or UI clashes.
   * **Missing-Slot Audit:** Identify which of the 8 slots were left blank (handing decisions to generic AI defaults).
   * **Attribute-Bleed Audit:** Check for unbound colors or muddled multi-subject clauses.
   * **Token-Order Audit:** Verify structural geometry is front-loaded in Zones 1–2 before style/grade in Zone 5.
2. **Present a Concise "Before → After" Diagnostic Table** (3–5 crisp bullets showing *what was broken* and *which library term fixed it*).
3. **Deliver the Upgraded Prompt:** Clean Universal Natural Language prompt (plus target platform syntax if requested) + 2 targeted one-line Variations.
