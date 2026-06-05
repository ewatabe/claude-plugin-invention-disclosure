# Phase 4: Figures (PPTX) and technical writeup (DOCX)

Produce the figures and the US-style technical writeup the attorney drafts from. The
figure pipeline is **shared** (`${SHARED}`); the spec builder is **USPTO-specific**
(`${SKILL_DIR}/scripts/build_spec_docx.py`).

## Input
- `~/patent/<case>/work/idea-expanded.md`
- `~/patent/<case>/output/claims.txt` (Phase 3)

## Output
- `~/patent/<case>/output/figures.pptx`
- `~/patent/<case>/output/technical-writeup.docx`

## No AI raster images for figures
Use the JSON → HTML → Puppeteer → PPTX line-drawing route. Reference numerals must stay
consistent with the spec text. See `${SHARED}/references/figure-conventions.md`.

## Steps

### 1. Figure list
Decide the figures (typically 10–15): system diagram, module/block diagrams, hardware,
data structures, flowcharts, screen examples, overall method flow. Record in
`work/figure-list.md` as a table (`| FIG. 1 | title |`). Confirm the scope and the list with
the inventor via `AskUserQuestion` (e.g. scale: mid-size 10–15 / large 20–30; "proceed with
this list" vs. add/remove figures via "Other") before generating specs — locking it here
minimizes rework.

### 2. Figure specs → PPTX (shared pipeline)
```bash
python3 ${SHARED}/scripts/build_figure_html.py --specs work/figure-specs/ --out-dir work/figure-html/
for n in $(seq -w 1 14); do
  node ${SHARED}/render-tools/render_html.js work/figure-html/figure-${n}.html work/figures-fig-rendered/figure-${n}.png
done
python3 ${SHARED}/scripts/build_figure_pptx.py \
  --specs work/figure-specs/ --rendered-dir work/figures-fig-rendered/ \
  --output ~/patent/<case>/output/figures.pptx
```
Spec format: `${SHARED}/templates/figure-spec.example.json`. Reference-sign rules per
37 CFR 1.84 (see `${SHARED}/references/figure-conventions.md`).

### 3. Figure descriptions
Write `work/figure-descriptions.md`, one section per figure (`## FIG. 1`), with paragraph
markers `[0011]` (renumbered by the builder), plus a `## Reference Numerals` section.

### 4. Lexicography (define coined / non-standard terms — recommended)
Put coined terms in `work/lexicography.md` (template:
`${SKILL_DIR}/templates/term-definitions.template.md`). Define broadly ("As used herein,
'X' refers to ... including ..."). Inserted at the start of DETAILED DESCRIPTION.

### 5. Build the technical writeup DOCX (USPTO sections)
```bash
python3 ${SKILL_DIR}/scripts/build_spec_docx.py \
  --idea work/idea-expanded.md \
  --claims output/claims.txt \
  --figure-list work/figure-list.md \
  --figure-descriptions work/figure-descriptions.md \
  --definitions work/lexicography.md \
  --output ~/patent/<case>/output/technical-writeup.docx
```
Sections produced: TITLE / FIELD / BACKGROUND / SUMMARY / BRIEF DESCRIPTION OF THE
DRAWINGS / DETAILED DESCRIPTION (lexicography first) / CLAIMS / ABSTRACT, with `[0001]`
paragraph numbering. `--definitions` is optional.

### 6. Final check
- Figure numbers / reference numerals consistent across figures and spec text
- Spec terminology consistent with the claims
- Abstract ≤ 150 words, no claim language
- The .pptx / .docx are a starting point for the attorney to finalize.
