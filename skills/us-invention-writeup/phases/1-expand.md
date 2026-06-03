# Phase 1: Expand the invention idea

Turn the inventor's raw idea into a structured `work/idea-expanded.md` that all later
phases consume. This phase is largely jurisdiction-neutral; the figure/deck pipeline in
`${SHARED}` is reused as-is. Only later phases (claims, spec) are USPTO-specific.

## Input
- The inventor's description (conversation), plus any `inputs/` references / prior art.

## Output
- `~/patent/<case>/work/idea-expanded.md`

## Steps

1. **Interview the inventor** to fill gaps. Do not invent facts — ask when unclear
   (a misread of the invention propagates to all later phases).
2. **Draft `idea-expanded.md`** using the shared template
   `${SHARED}/templates/idea-expanded.template.md`, with these sections (English):
   - `## Title` (working title) — include a `- Title: ...` line
   - `## Background` — field, prior approaches, their limitations
   - `## Problem` — what the invention solves
   - `## Summary` — the core solution = the independent-claim skeleton (minimal core)
   - `## Effects / Advantages`
   - `## Embodiment variations` — feed dependent claims
   - `## Abstract` (optional) — <= 150 words, no claim language
3. **Prior-art screening** (web): identify the closest references and how the core
   differs. Keep this for the claim chart in Phase 3.
4. **Confirm with the inventor** before proceeding to Phase 2.

## Notes
- The "core solution" should be the **minimal set of elements** that secures novelty
  (all-element rule — see `references/claim-rules.md`). Differentiators belong in the
  "Embodiment variations" section and become dependent claims.
- Idea expansion, figure generation, and the explainer deck are shared across
  jurisdictions; keep `idea-expanded.md` section titles in English so the US spec
  builder can extract them.
