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

## Interaction rule: ask decision points with AskUserQuestion (most important)

Every phase is **interactive**. **Whenever the inventor must choose or decide something,
use the `AskUserQuestion` tool with concrete options** — do not just write a plain-text
question and wait for a reply. Presenting options lowers the inventor's cognitive load,
sharpens the issue, and records the decision; free-text-only prompts get skimmed and lead
to Claude filling gaps by guessing (which then propagates through every later phase).

**Always use `AskUserQuestion` for, e.g.:**
- Startup checklist (case name / new vs. resume / starting phase / template present / banana opt-in)
- Invention category (system / method / CRM — `multiSelect`)
- Independent-claim breadth (broad vs. narrow) and similar trade-offs
- Screen type / layout / design tone and other enumerable design decisions (Phase 2)
- Figure count / scope (e.g. mid-size 10–15, large 20–30) (Phase 4)
- Which embodiment variations or which prior-art references to dig into (`multiSelect`)
- **The review gate at the end of each phase** ("proceed to next phase" vs. "revise further")
- Whether to overwrite existing deliverables (`output/*`)

**How:**
- Any question with enumerable answers → `AskUserQuestion`. Give 2–4 concrete options; put
  the recommended one first and suffix its label with "(recommended)".
- Put the **trade-off in each option's `description`** (e.g. "broad = wider scope but higher
  rejection risk / narrow = easier to allow but smaller").
- Non-exclusive choices (category coverage, embodiments, references) → `multiSelect: true`.
- Bundle related decisions into **one `AskUserQuestion` (max 4 questions)**; don't ping-pong
  one question at a time.
- For genuinely open-ended input (the invention itself, specific numbers/proper nouns with no
  candidate set), don't force options — but still present a Claude-drafted version first so the
  inventor only has to correct it.
- The inventor can always type a free answer via "Other" (auto-provided), so options can be
  representative rather than exhaustive.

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
