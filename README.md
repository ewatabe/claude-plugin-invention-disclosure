# invention-disclosure (Claude Code plugin)

<p align="center">
  <img src="assets/icon-256.png" alt="invention-disclosure icon" width="128" height="128">
</p>

A Claude Code plugin that helps an **engineer/inventor prepare the invention-disclosure
handoff package for a patent attorney**. It expands a raw idea and assembles an
invention-explainer deck (PPTX), claims, figures (PPTX), and a technical writeup (DOCX)
in the format of the target patent jurisdiction.

> This is **not** a tool for writing a final patent specification. It produces the
> *invention disclosure* materials an engineer hands to a patent attorney.

## Monorepo layout (split by jurisdiction, not language)

```
shared/                          Jurisdiction-neutral engine (figures, PPTX, render tools)
skills/jp-invention-writeup/     JPO (Japan Patent Office) pack — complete
skills/us-invention-writeup/     USPTO pack
```

Claim formats and specification structures are not mere translations — they are different
legal practices (e.g. JPO `(イ)(ロ)(ハ)` / `【請求項N】` vs USPTO `1. A system comprising:`).
So the engine is single-sourced in `shared/`, and each jurisdiction's rules live in its own
pack. See [ARCHITECTURE.md](ARCHITECTURE.md).

## Install

### Via the Claude Code marketplace (recommended)

```
/plugin marketplace add https://github.com/ewatabe/claude-plugin-invention-disclosure
/plugin install invention-disclosure@invention-disclosure
```

Using a local clone:

```
/plugin marketplace add ~/claude-plugin-invention-disclosure
/plugin install invention-disclosure@invention-disclosure
```

### Dependencies

After installing the plugin, install the shared engine's Python / Node dependencies:

```bash
cd ~/.claude/plugins/<...>/invention-disclosure/shared
pip install -r requirements.txt
cd render-tools && npm install
```

## Usage

The relevant skill triggers by jurisdiction:

- Japanese (JPO) application → `jp-invention-writeup`
- US (USPTO) application → `us-invention-writeup`

Each skill runs a 4-phase, interactive workflow:

1. Expand the idea (prior-art screening, structured `idea-expanded.md`)
2. Invention-explainer deck (PPTX) — shared slide pipeline
3. Claims — jurisdiction-specific format
4. Figures (PPTX) + technical writeup (DOCX) — shared figures, jurisdiction-specific spec

## Pack status

| Pack | Status |
|---|---|
| `jp-invention-writeup` (JPO) | Complete (ported from `claude-plugin-jp-invention-writeup` v0.2.0). Internal docs are in Japanese, as output must be Japanese. |
| `us-invention-writeup` (USPTO) | Phases 1–4, claim rules, spec builder (`[0001]` numbering, lexicography, abstract), and templates implemented. Refine against real US cases before production use. |

## License

MIT
