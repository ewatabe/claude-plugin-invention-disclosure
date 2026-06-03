# Architecture — invention-disclosure (monorepo)

A Claude Code plugin that helps an engineer/inventor prepare the **invention-disclosure
handoff package** for a patent attorney. The defining design choice: **split by
jurisdiction, not by language.**

## Why jurisdiction, not language

Claim format, specification structure, and paragraph-numbering conventions are not mere
translations — they are the legal practice itself.

| Element | JPO | USPTO |
|---|---|---|
| Claim labels | `(イ)(ロ)(ハ)`, `【請求項N】` | `1. A system comprising:` |
| Functional language | 「〜する手段」 | means-plus-function (35 U.S.C. §112(f)) |
| Specification sections | `【技術分野】【背景技術】…` | Field / Background / Summary / Detailed Description |
| Paragraph numbering | full-width `【００XX】` | `[0001]` |

So "translate to English and merge into one" is wrong (it yields a tool that writes
JPO-style claims in English). Instead: **single-source the shared engine; isolate each
jurisdiction's rules in its own pack.**

## Directory layout

```
invention-disclosure/
├── .claude-plugin/
│   ├── marketplace.json     Marketplace definition
│   └── plugin.json          Plugin definition (ships multiple skills)
├── shared/                  ★ Jurisdiction-neutral engine (single source)
│   ├── scripts/             Figure HTML→PNG→PPTX, PPTX assembly, font infra, image gen
│   ├── render-tools/        Puppeteer renderer (render_html.js)
│   ├── references/          Figure / slide design references (neutral)
│   ├── templates/           Neutral templates (figure spec, slides, UI mock, idea structure)
│   └── requirements.txt     Shared Python deps
└── skills/
    ├── jp-invention-writeup/   ★ JPO pack (Japan Patent Office practice)
    │   ├── SKILL.md
    │   ├── phases/             1-expand … 4-figures-and-spec
    │   ├── references/         claim-rules.md (イロハ), jpo-style.md
    │   ├── scripts/            build_spec_docx.py (JPO sections, full-width numbering)
    │   └── templates/          claims.template.txt, term-definitions.template.md
    └── us-invention-writeup/   ★ USPTO pack
        ├── SKILL.md
        ├── phases/             1-expand … 4-figures-and-spec (English)
        ├── references/         claim-rules.md (comprising / §112(f)), uspto-style.md
        ├── scripts/            build_spec_docx.py (USPTO sections, [0001] numbering)
        └── templates/          claims.template.txt, term-definitions (lexicography)
```

## Path convention

Skill docs and code examples use two variables:

- `${SHARED}` = `${CLAUDE_PLUGIN_ROOT}/shared` — the shared engine
- `${SKILL_DIR}` = `${CLAUDE_PLUGIN_ROOT}/skills/<skill-name>` — jurisdiction-specific assets

`${CLAUDE_PLUGIN_ROOT}` is the env var Claude Code resolves to the plugin root.

## What is shared vs jurisdiction-specific

| Category | Contents | Location |
|---|---|---|
| Shared engine | Figure pipeline, PPTX assembly, render tools, image gen, figure/slide design guidance, idea-structure templates | `shared/` |
| Jurisdiction-specific | Claim format, spec style, spec-DOCX builder, how to insert definitions, claim templates | `skills/<jur>-invention-writeup/` |
| Cross-cutting principle | All-element rule (independent claim = minimal core; differentiators → dependent claims), define coined terms up front | In each pack's claim-rules / style (the principle is universal; the format is jurisdiction-specific) |

## Adding a jurisdiction pack

1. Create `skills/<jur>-invention-writeup/`.
2. Write `references/claim-rules.md` (that jurisdiction's claim format) and `<jur>-style.md`
   (specification style).
3. Author `scripts/build_spec_docx.py` with that jurisdiction's section order. Figures and
   the PPTX pipeline reuse `${SHARED}` as-is.
4. Write `SKILL.md` with the 4-phase workflow (referencing `${SHARED}` scripts).
5. Add the jurisdiction to `plugin.json` keywords.

## Migration state

- ✅ Shared engine (scripts / render-tools / references / templates) consolidated in `shared/`.
- ✅ JPO pack ported from `claude-plugin-jp-invention-writeup` v0.2.0; paths updated to
  `${SHARED}` / `${SKILL_DIR}`. (Internal docs remain Japanese — output must be Japanese.)
- ✅ USPTO pack: phases 1–4, claim rules, spec builder (`[0001]` numbering, lexicography,
  abstract), and templates implemented. Refine against real US cases before production use.
- ⬜ **Future work**: Phases 1 (idea expansion) and 2 (explainer deck) are highly
  jurisdiction-neutral and could be promoted to `shared/phases/` to further reduce
  duplication between packs. Currently each pack keeps its own copy.

## Provenance

The JPO pack originates from the standalone repo `claude-plugin-jp-invention-writeup`
(v0.2.0), which remains usable as a single-jurisdiction plugin. This monorepo is the
multi-jurisdiction evolution.
