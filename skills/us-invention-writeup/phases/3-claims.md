# Phase 3: Claims (USPTO format)

Draft one independent claim plus dependent claims in USPTO format. This phase is
**jurisdiction-specific** — see `references/claim-rules.md` for the rules.

## Input
- `~/patent/<case>/work/idea-expanded.md`
- `inputs/prior-art.txt` (if any)

## Output
- `~/patent/<case>/output/claims.txt`

## Read first
`references/claim-rules.md`, especially the **all-element rule**: infringement requires
practicing *every* element, so adding elements to an independent claim *narrows* it.
Keep the independent claim to its **minimal core (3–5 elements)**; push differentiators to
dependent claims (your prosecution reserve). Domain may be narrow if that is where novelty
lives; mechanism should stay broad.

## Steps

### 0.5 Tiering (required before drafting)
Sort the idea's elements/differentiators into three tiers and confirm with the inventor.
Present your proposed tiering, then use `AskUserQuestion` ("proceed with this tiering" vs.
"move an element" — free text) to confirm:

| Tier | Definition | Destination |
|---|---|---|
| Core | Without it the invention does not exist / it is the novelty itself | Independent claim (3–5 elements) |
| Primary defense | Main non-obviousness argument; first to add on rejection | Early dependent claims |
| Optional | Nice-to-have specifics / embodiments | Reserve dependent claims |

### 1. Independent claim skeleton (USPTO format)
```
1. A system for <purpose>, comprising:
   a <first element> configured to <function>;
   a <second element> configured to <function>; and
   a <third element> configured to <function>.
```
- Use "comprising" (open-ended). 3–5 elements only.
- Avoid means-plus-function (§112(f)) unless deliberate; prefer "configured to" + structure.
- Do NOT put cumulative limitations ("all of (i)–(v)", "at least two of") or concrete
  names (vendor/algorithm/DB) in the independent claim — those go to dependent claims.

### 2. Dependent claims
```
2. The system of claim 1, wherein the <element> further <limitation>.
3. The system of claim 1, further comprising a <element> configured to <function>.
```
Also provide parallel **method** and **non-transitory computer-readable medium** claims:
```
N. A method comprising: <step>; <step>; and <step>.
M. A non-transitory computer-readable medium storing instructions that, when executed by
   one or more processors, cause the one or more processors to <...>.
```

### 3. Prior-art differentiation chart
For each reference, show which element(s) of the independent claim distinguish it. If the
distinction is thin, use `AskUserQuestion` to decide with the inventor whether to add a
limitation ("add limitation = stronger distinction but narrower scope" vs. "keep broad,
cover it in a dependent claim" — put the trade-off in each option's description).

### 4. Write the file
Use `${SKILL_DIR}/templates/claims.template.txt` as the skeleton; write `output/claims.txt`.
Then show the draft to the inventor and close with an `AskUserQuestion` review gate
("finalize" vs. "revise" — free text) before moving to Phase 4.

### 5. Review checklist (all-element rule)
- [ ] Independent claim has 3–5 elements (6+ → re-examine)
- [ ] For each element: "if removed, does the invention still exist?" — if yes, move to dependent
- [ ] No cumulative limitations or concrete names in the independent claim
- [ ] Differentiators placed in dependent claims (reserve kept for prosecution)
- [ ] Method + CRM claims provided; antecedent basis is correct ("a"→"the")
- [ ] Watch independent/total claim counts vs USPTO excess-claim fees; restriction risk
