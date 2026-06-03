---
name: us-invention-writeup
description: Create the invention-disclosure handoff package (figures, claims, technical writeup) for a US (USPTO) patent application, for an engineer/inventor to hand to a patent attorney. STATUS - skeleton; not yet complete.
type: workflow
---

# us-invention-writeup (USPTO pack — skeleton)

> **STATUS: skeleton.** This pack defines the USPTO-specific claim format and spec style,
> and reuses the jurisdiction-neutral engine in `${SHARED}`. The 4-phase workflow and the
> spec builder are **not yet implemented**. See `ARCHITECTURE.md` at the repo root.

Builds the **inventor → patent attorney handoff package** for a US patent application:
an invention-explainer deck, claims, figures, and a technical writeup the attorney uses
to draft the application.

## Path convention

This is a monorepo plugin. Use:

- `${SHARED}` = `${CLAUDE_PLUGIN_ROOT}/shared` — jurisdiction-neutral engine (figures, PPTX, render tools)
- `${SKILL_DIR}` = `${CLAUDE_PLUGIN_ROOT}/skills/us-invention-writeup` — USPTO-specific assets

The figure / PPTX / render pipeline is shared with all jurisdictions:
`${SHARED}/scripts/`, `${SHARED}/render-tools/`, `${SHARED}/templates/`, `${SHARED}/references/`.
Only the **claim format and specification style are USPTO-specific** and live here.

## What is shared vs USPTO-specific

| Shared (reuse `${SHARED}`) | USPTO-specific (this pack) |
|---|---|
| Idea expansion, prior-art search | Claim format (`references/claim-rules.md`) |
| Figure pipeline (HTML→PNG→PPTX) | Spec style (`references/uspto-style.md`) |
| Invention-explainer deck build | Spec builder (`scripts/build_spec_docx.py` — TODO) |
| PPTX / font infrastructure | Claim templates |

## Key USPTO differences from JPO (see references/)

- Claims: `1. A system comprising:` numbered format, dependent claims "The system of claim 1, wherein…"
- Means-plus-function under 35 U.S.C. §112(f); avoid unless intended
- Specification sections: Field / Background / Summary / Brief Description of the Drawings / Detailed Description / Claims / Abstract
- Reference numerals like `[0001]` paragraph numbering
- One independent claim kept to its minimal core (all-element rule applies in the US too); differentiators go to dependent claims

## TODO to complete this pack

1. Write `phases/1-expand.md` … `4-figures-and-spec.md` (mirror the jp pack flow; reference `${SHARED}` scripts)
2. Implement `scripts/build_spec_docx.py` with USPTO section structure
3. Add claim templates under `templates/`
4. Validate against a sample US disclosure
