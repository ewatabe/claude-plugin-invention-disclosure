# USPTO Specification Style (skeleton)

> **STATUS: skeleton.** Section structure and conventions for a US patent specification.
> Flesh out with templates and examples before production use.

## Specification section order

```
TITLE OF THE INVENTION
CROSS-REFERENCE TO RELATED APPLICATIONS   (if any)
FIELD OF THE INVENTION
BACKGROUND
SUMMARY
BRIEF DESCRIPTION OF THE DRAWINGS
DETAILED DESCRIPTION
  - definitions / lexicography ("As used herein, …")
  - embodiments, with reference numerals
CLAIMS
ABSTRACT OF THE DISCLOSURE   (<= 150 words)
```

## Conventions

| Item | Rule |
|---|---|
| Paragraph numbering | `[0001]`, `[0002]`, … bracketed 4-digit, sequential |
| Reference numerals | numerals in the text, e.g. "a processor 102"; consistent across figures |
| Voice | present tense; "In some embodiments, …"; avoid "the invention is" (use "embodiments") |
| Drawings | "FIG. 1 is a block diagram of …"; ASCII / line drawings; numerals match the spec |
| Abstract | single paragraph, ≤ 150 words, no claim language |
| Definitions | lexicography in the Detailed Description; define coined terms broadly |

## Differences from JPO (for porting from the jp pack)

| JPO | USPTO |
|---|---|
| `【技術分野】【背景技術】…` | FIELD / BACKGROUND / SUMMARY / … |
| 全角 `【００XX】` | `[0001]` |
| `【図１】…を示す図である` | `FIG. 1 is a … (showing …)` |
| 〔用語の定義〕 at start of 発明を実施するための形態 | lexicography within DETAILED DESCRIPTION |
| 要約書 (課題/解決手段/選択図) | ABSTRACT (≤150 words, single paragraph) |

## Shared engine

Figures and the invention-explainer deck use `${SHARED}` unchanged. Only the spec-DOCX builder
(`scripts/build_spec_docx.py`, TODO) must be authored with the section order above.

## TODO

- Implement `scripts/build_spec_docx.py` (USPTO sections, `[0001]` numbering, lexicography block).
- Add an abstract generator (≤150 words).
- Map the jp pack's figure conventions to US drawing rules (37 CFR 1.84) as needed.
