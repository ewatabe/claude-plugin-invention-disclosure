# Phase 2: Invention-explainer deck (PPTX)

Build a visual deck for the inventor to present the invention (internal review board,
attorney kickoff). This phase reuses the **shared, jurisdiction-neutral** slide pipeline
in `${SHARED}`; nothing here is USPTO-specific except wording.

## Input
- `~/patent/<case>/work/idea-expanded.md`

## Output
- `~/patent/<case>/output/invention-explainer.pptx`

## Pipeline (shared)

Slides are authored as HTML and rendered to PNG via Puppeteer, then assembled into a
16:9 PPTX — identical to the jp pack, using shared tooling:

1. Draft slide content (markdown) from `idea-expanded.md`, using
   `${SHARED}/templates/invention-explainer.template.md` as the section guide
   (cover / agenda / background / problem / purpose / overview / points / examples /
   prior-art / claims summary / closing). **Confirm this outline with the inventor via
   `AskUserQuestion`** ("proceed to render" vs. "revise") before authoring HTML — fixing the
   structure now is far cheaper than editing rendered slides. When interviewing for detailed
   example slides (`${SHARED}/references/detailed-exhibit-design.md`), ask enumerable choices
   (screen type / layout / design tone) as options, 3–5 (max 4 per call) at a time.
2. Author HTML slides under `work/html-slides/` using
   `${SHARED}/templates/rich-slide.common.css` and the slide templates. See
   `${SHARED}/references/rich-slide-design.md` and `${SHARED}/references/detailed-exhibit-design.md`.
3. Render each slide to PNG (1920x1080):
   ```bash
   node ${SHARED}/render-tools/render_html.js work/html-slides/NN-name.html work/figures-rendered/NN-name.png
   ```
4. Assemble the PPTX:
   ```bash
   python3 ${SHARED}/scripts/build_explainer_pptx.py \
     --rendered-dir ~/patent/<case>/work/figures-rendered/ \
     --output ~/patent/<case>/output/invention-explainer.pptx
   ```

## Notes
- UI mockups: use HTML/CSS (`${SHARED}/references/ui-mockup-html.md`), not raster AI images,
  for editability and consistency with figures.
- Keep claim references on the "claims summary" slide consistent with Phase 3 numbering.
- Optional cover/concept hero image via `${SHARED}/scripts/build_banana_image.py` (opt-in only).
