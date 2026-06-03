# USPTO Claim Drafting Rules (skeleton)

> **STATUS: skeleton.** Captures the key USPTO conventions and the all-element-rule strategy.
> Flesh out with examples before production use.

## Most important: the all-element rule (jurisdiction-neutral principle)

Infringement requires practicing **every** element of a claim. Therefore adding elements to an
independent claim **narrows** the scope:

```
claim = element A & B & C & D   ← more elements = narrower (weaker) right
```

A competitor practicing "A & B & C (without D)" or "A & B & E & D (C swapped for E)" does **not** infringe.
So the independent claim should recite the **minimum elements** that still secure novelty/non-obviousness;
push differentiators into dependent claims (your prosecution reserve).

This principle is identical across JPO / USPTO / EPO. **What differs is the claim format**, below.

### Two independent axes of "breadth" (don't conflate)

- **Domain breadth** — may be intentionally narrow if that is where novelty lives / what you want to protect.
- **Mechanism breadth** — keep wide; minimize element count and cumulative limitations.

## USPTO claim format

```
1. A system for <purpose>, comprising:
   a <first element> configured to <function>;
   a <second element> configured to <function>; and
   a <third element> configured to <function>.

2. The system of claim 1, wherein the <first element> further <limitation>.

3. The system of claim 1, further comprising a <fourth element> configured to <function>.
```

- Independent claim recites 3–5 elements (the minimal core). 6+ suggests non-core elements crept in.
- "comprising" = open-ended (preferred). "consisting of" = closed (narrow; avoid unless intended).
- Dependent claims: "The system of claim 1, wherein…" / "…, further comprising…".
- Method claims: "A method comprising: <step>; <step>; and <step>."
- Plus CRM/program claims: "A non-transitory computer-readable medium storing instructions that, when executed, cause…".

## Means-plus-function (35 U.S.C. §112(f)) — caution

- "means for <function>" triggers §112(f): construed to cover only the structure disclosed in the spec + equivalents.
- This **narrows** scope and risks indefiniteness if the spec lacks corresponding structure.
- Prefer structural / "configured to" language in independent claims unless §112(f) is deliberately chosen.

## Anti-patterns for independent claims (same as JPO)

- ❌ Too many elements (target 3–5).
- ❌ Cumulative limitations ("all of (i)–(v)", "at least two of", "A and B both").
- ❌ Concrete names (vendor / algorithm / DB / specific guideline) — keep functional; put specifics in dependent claims.
- ❌ Multiple inventions in one claim (restriction risk under US practice).

## Define coined / non-standard terms

Define coined or non-standard terms explicitly in the specification (typically in the Detailed Description),
broadly ("as used herein, 'X' refers to … including …"), so the claim terms are construed as intended.
(Same rationale as the JPO pack; placement differs — US uses lexicography in the Detailed Description.)

## TODO

- Add worked claim examples (system / method / CRM).
- Add a claim-review checklist mirroring the jp pack.
- Note restriction-requirement and claim-fee thresholds (independent/total claim counts).
