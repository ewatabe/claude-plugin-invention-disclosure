#!/usr/bin/env python3
"""US (USPTO) technical-writeup DOCX builder.

Assembles idea-expanded.md, claims.txt, figure-list.md, figure-descriptions.md
(and an optional lexicography/definitions file) into a US-style specification
draft (a "technical writeup" the attorney uses to draft the application — not a
final, filing-ready specification).

USPTO conventions applied:
- Section order: TITLE / FIELD / BACKGROUND / SUMMARY / BRIEF DESCRIPTION OF THE
  DRAWINGS / DETAILED DESCRIPTION (lexicography first) / CLAIMS / ABSTRACT.
- Paragraph numbering: bracketed four-digit, e.g. [0001], sequential.
- Figure lines: "FIG. N is ...".
- Abstract: single paragraph, <= 150 words.
- Times New Roman throughout (common US patent practice).

Mirrors skills/jp-invention-writeup/scripts/build_spec_docx.py in structure;
only the jurisdiction-specific section layout and numbering differ.

Usage:
    python3 build_spec_docx.py \\
        --idea ~/patent/<case>/work/idea-expanded.md \\
        --claims ~/patent/<case>/output/claims.txt \\
        --figure-list ~/patent/<case>/work/figure-list.md \\
        --figure-descriptions ~/patent/<case>/work/figure-descriptions.md \\
        --definitions ~/patent/<case>/work/lexicography.md \\
        --output ~/patent/<case>/output/technical-writeup.docx

--definitions is optional; coined/non-standard terms are inserted as a
lexicography block ("As used herein, ...") at the start of DETAILED DESCRIPTION.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from lxml import etree

LATIN_FONT = "Times New Roman"


# ============================================================
# Font (set latin / east-asian / h-ansi / complex-script)
# ============================================================
def set_run_font_full(run, font_name=LATIN_FONT):
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = etree.SubElement(rPr, qn("w:rFonts"))
    for attr in ("w:ascii", "w:eastAsia", "w:hAnsi", "w:cs"):
        rFonts.set(qn(attr), font_name)


# ============================================================
# Markdown parsing (inline + block) — same behavior as jp builder
# ============================================================
_INLINE_RE = re.compile(r"\*\*(.+?)\*\*|__(.+?)__|`([^`]+)`")


def split_inline_markdown(text: str):
    parts = []
    pos = 0
    for m in _INLINE_RE.finditer(text):
        if m.start() > pos:
            parts.append((text[pos:m.start()], {}))
        if m.group(1):
            parts.append((m.group(1), {"bold": True}))
        elif m.group(2):
            parts.append((m.group(2), {"bold": True}))
        elif m.group(3):
            parts.append((m.group(3), {"mono": True}))
        pos = m.end()
    if pos < len(text):
        parts.append((text[pos:], {}))
    return parts


def parse_md_line(line: str):
    stripped = line.lstrip()
    if not stripped:
        return None
    if stripped.startswith("#"):
        return None
    m = re.match(r"^([-*])\s+(.*)$", stripped)
    if m:
        return ("- ", split_inline_markdown(m.group(2)))
    m = re.match(r"^(\d+)\.\s+(.*)$", stripped)
    if m:
        return (f"{m.group(1)}. ", split_inline_markdown(m.group(2)))
    return ("", split_inline_markdown(stripped))


def add_markdown_block(doc, md_text: str, *, size=11):
    if not md_text or not md_text.strip():
        return
    for line in md_text.split("\n"):
        parsed = parse_md_line(line)
        if parsed is None:
            continue
        prefix, parts = parsed
        if not parts and not prefix:
            continue
        p = doc.add_paragraph()
        if prefix:
            r = p.add_run(prefix)
            set_run_font_full(r)
            r.font.size = Pt(size)
        for (text, fmt) in parts:
            if not text:
                continue
            r = p.add_run(text)
            set_run_font_full(r)
            r.font.size = Pt(size)
            if fmt.get("bold"):
                r.font.bold = True
            if fmt.get("italic"):
                r.font.italic = True


# ============================================================
# Paragraph numbering [0001]
# ============================================================
class ParaCounter:
    def __init__(self, start=1):
        self.n = start

    def next(self) -> str:
        s = f"[{self.n:04d}]"
        self.n += 1
        return s


# ============================================================
# Headings / plain paragraphs
# ============================================================
def add_heading(doc, text, level=1):
    p = doc.add_paragraph()
    r = p.add_run(text)
    set_run_font_full(r)
    r.font.bold = True
    r.font.size = Pt(14 if level == 1 else 12)


def add_paragraph_plain(doc, text, *, bold=False, size=11):
    p = doc.add_paragraph()
    r = p.add_run(text)
    set_run_font_full(r)
    r.font.size = Pt(size)
    r.font.bold = bold
    return p


# ============================================================
# idea-expanded.md parsing (section headers "## N. Title")
# ============================================================
def parse_idea_md(idea_md: str) -> dict:
    sections: dict[str, list[str]] = {}
    current = None
    for line in idea_md.splitlines():
        m = re.match(r"^##\s+(?:\d+\.\s+)?(.+)$", line)
        if m:
            current = m.group(1).strip()
            sections[current] = []
        elif current:
            sections[current].append(line)
    return {k: "\n".join(v).strip() for k, v in sections.items()}


def get_section(idea: dict, *candidates: str, default: str = "") -> str:
    """Return the first section whose title contains any candidate (case-insensitive)."""
    for cand in candidates:
        cl = cand.lower()
        for title, body in idea.items():
            if cl in title.lower():
                return body
    return default


def extract_field(section_text: str, label: str) -> str | None:
    pattern = re.compile(
        r"^[-*]?\s*\*?\*?" + re.escape(label) + r"\*?\*?\s*[:：]\s*(.+)$", re.MULTILINE
    )
    m = pattern.search(section_text)
    if m:
        return m.group(1).strip().lstrip("{").rstrip("}").strip()
    return None


# ============================================================
# figure-descriptions / figure-list parsing
# Accepts English ("## FIG. 1", "## Reference Numerals") and the jp-style
# ("## 図1の説明", "## 符号の説明") so a shared figure flow can feed both.
# ============================================================
def parse_figure_descriptions(md: str) -> tuple[list[tuple[int, str]], str]:
    blocks: list[tuple[int, str]] = []
    current_num = None
    current_text: list[str] = []
    in_refs = False
    refs_lines: list[str] = []

    fig_re = re.compile(r"^##\s+(?:FIG\.?|Figure|図)\s*(\d+)", re.IGNORECASE)
    refs_re = re.compile(r"^##\s+(?:Reference\s+(?:Numerals|Signs)|符号の説明)", re.IGNORECASE)

    for line in md.splitlines():
        m_fig = fig_re.match(line)
        m_refs = refs_re.match(line)
        if m_fig:
            if current_num is not None and current_text:
                blocks.append((current_num, "\n".join(current_text).strip()))
            current_num = int(m_fig.group(1))
            current_text = []
            in_refs = False
        elif m_refs:
            if current_num is not None and current_text:
                blocks.append((current_num, "\n".join(current_text).strip()))
                current_num = None
                current_text = []
            in_refs = True
        else:
            if in_refs:
                refs_lines.append(line)
            elif current_num is not None:
                current_text.append(line)

    if current_num is not None and current_text:
        blocks.append((current_num, "\n".join(current_text).strip()))
    return blocks, "\n".join(refs_lines).strip()


def parse_figure_list(md: str) -> list[tuple[int, str]]:
    out = []
    row_re = re.compile(r"^\|\s*(?:FIG\.?\s*|Figure\s*|図)?(\d+)\s*\|\s*([^|]+)\s*\|", re.IGNORECASE)
    for line in md.splitlines():
        m = row_re.match(line)
        if m:
            out.append((int(m.group(1)), m.group(2).strip()))
    return out


# Figure-type nouns that read naturally as "FIG. N is a <noun phrase>."
_FIG_TYPE_RE = re.compile(
    r"^(?:an?\s+)?(?:block\s+diagram|diagram|flow\s?chart|graph|chart|schematic|plot|"
    r"table|view|perspective\s+view|cross[-\s]section|illustration|sequence\s+diagram|"
    r"timing\s+diagram|circuit\s+diagram)\b",
    re.IGNORECASE,
)


def format_fig_line(num: int, title: str) -> str:
    """Render one "BRIEF DESCRIPTION OF THE DRAWINGS" line in USPTO style.

    - Title already starting with "FIG"      -> use verbatim.
    - Title starting with "is ..."            -> "FIG. N is ...".
    - Title that is a figure-type noun phrase -> "FIG. N is a/an <title>." (no redundant
      "diagram showing"; e.g. "block diagram of X" -> "FIG. N is a block diagram of X.").
    - Otherwise                               -> "FIG. N is a diagram showing <title>.".
    """
    t = title.strip()
    if re.match(r"^FIG", t, re.IGNORECASE):
        return t if t.rstrip().endswith(".") else t + "."
    if re.match(r"^is\b", t, re.IGNORECASE):
        return f"FIG. {num} {t}".rstrip(".") + "."
    if _FIG_TYPE_RE.match(t):
        # Use existing article if the title already starts with a/an, else infer one.
        if re.match(r"^an?\s+", t, re.IGNORECASE):
            return f"FIG. {num} is {t}".rstrip(".") + "."
        article = "an" if t[:1].lower() in "aeiou" else "a"
        return f"FIG. {num} is {article} {t}".rstrip(".") + "."
    return f"FIG. {num} is a diagram showing {t}."


_PARA_MARKER_RE = re.compile(r"^\s*(?:\[\d{4}\]|【[０-９0-9]{4}】)\s*$")


def split_body_by_paragraph_markers(body: str) -> list[str]:
    """Split body on placeholder paragraph-number lines ([0011] or 【００１１】),
    dropping the marker lines. If none, return the whole body as one block."""
    sub_paras: list[list[str]] = []
    current: list[str] = []
    found = False
    for line in body.splitlines():
        if _PARA_MARKER_RE.match(line):
            found = True
            if current:
                sub_paras.append(current)
            current = []
        else:
            current.append(line)
    if current:
        sub_paras.append(current)
    if not found:
        return [body]
    return [t for p in sub_paras if (t := "\n".join(p).strip())]


def parse_definition_blocks(md: str) -> list[str]:
    """Split a lexicography/definitions md into blank-line-separated blocks.
    Skips heading (#) and quote (>) lines so template notes are not emitted."""
    blocks: list[str] = []
    current: list[str] = []
    for line in md.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("#") or stripped.startswith(">"):
            continue
        if not line.strip():
            if current:
                blocks.append("\n".join(current).strip())
                current = []
            continue
        current.append(line)
    if current:
        blocks.append("\n".join(current).strip())
    return [b for b in blocks if b]


# ============================================================
# Main
# ============================================================
def build(args):
    idea_md = Path(args.idea).expanduser().read_text(encoding="utf-8") if args.idea else ""
    claims_text = Path(args.claims).expanduser().read_text(encoding="utf-8") if args.claims else ""
    figlist_md = Path(args.figure_list).expanduser().read_text(encoding="utf-8") if args.figure_list else ""
    figdesc_md = Path(args.figure_descriptions).expanduser().read_text(encoding="utf-8") if args.figure_descriptions else ""
    defs_md = ""
    if args.definitions:
        defs_path = Path(args.definitions).expanduser()
        if defs_path.exists():
            defs_md = defs_path.read_text(encoding="utf-8")

    idea = parse_idea_md(idea_md)
    fig_list = parse_figure_list(figlist_md)
    fig_blocks, refs_text = parse_figure_descriptions(figdesc_md)
    def_blocks = parse_definition_blocks(defs_md) if defs_md else []

    doc = Document()
    counter = ParaCounter()

    # ---- TITLE ----
    title = get_section(idea, "title", "name of the invention", "発明の名称")
    title_val = ""
    if title:
        title_val = extract_field(title, "Title") or extract_field(title, "Name") or title.splitlines()[0].strip()
        title_val = re.sub(r"\*\*(.+?)\*\*", r"\1", title_val)
    add_heading(doc, "TITLE OF THE INVENTION", level=1)
    add_paragraph_plain(doc, title_val or "(TITLE)", bold=True)

    # ---- FIELD ----
    add_heading(doc, "FIELD OF THE INVENTION", level=2)
    add_paragraph_plain(doc, counter.next())
    if title_val:
        add_paragraph_plain(doc, f"The present disclosure relates to {title_val}.")
    else:
        add_paragraph_plain(doc, "The present disclosure relates to (technical field).")

    # ---- BACKGROUND ----
    add_heading(doc, "BACKGROUND", level=2)
    add_paragraph_plain(doc, counter.next())
    add_markdown_block(doc, get_section(idea, "background", "背景", default="(Background.)"))

    # ---- SUMMARY ----
    add_heading(doc, "SUMMARY", level=2)
    add_paragraph_plain(doc, counter.next())
    add_markdown_block(doc, get_section(idea, "summary", "solution", "解決手段", default="(Summary of the disclosure.)"))
    add_paragraph_plain(doc, "Additional aspects are described in the detailed description below.")

    # ---- BRIEF DESCRIPTION OF THE DRAWINGS ----
    add_heading(doc, "BRIEF DESCRIPTION OF THE DRAWINGS", level=2)
    add_paragraph_plain(doc, counter.next())
    for num, t in fig_list:
        add_paragraph_plain(doc, format_fig_line(num, t))

    # ---- DETAILED DESCRIPTION ----
    add_heading(doc, "DETAILED DESCRIPTION", level=2)
    # Lexicography (define coined / non-standard terms broadly, up front).
    # The definitions file supplies its own lead-in as its first block, so no
    # extra lead-in is injected here (consistent with the jp builder).
    if def_blocks:
        for block in def_blocks:
            add_paragraph_plain(doc, counter.next())
            add_markdown_block(doc, block)
    for num, body in fig_blocks:
        for sub in split_body_by_paragraph_markers(body):
            add_paragraph_plain(doc, counter.next())
            add_markdown_block(doc, sub)

    # ---- REFERENCE NUMERALS (optional listing) ----
    if refs_text:
        add_heading(doc, "REFERENCE NUMERALS", level=2)
        add_paragraph_plain(doc, counter.next())
        for line in refs_text.splitlines():
            if line.strip():
                add_paragraph_plain(doc, line)

    # ---- CLAIMS ----
    doc.add_page_break()
    add_heading(doc, "CLAIMS", level=1)
    add_paragraph_plain(doc, "What is claimed is:")
    if claims_text:
        for line in claims_text.splitlines():
            add_paragraph_plain(doc, line)

    # ---- ABSTRACT ----
    doc.add_page_break()
    add_heading(doc, "ABSTRACT OF THE DISCLOSURE", level=1)
    abstract = get_section(idea, "abstract", "要約")
    if abstract:
        add_markdown_block(doc, abstract)
    else:
        add_paragraph_plain(
            doc,
            "(Abstract: a single paragraph of 150 words or fewer, summarizing the "
            "technical disclosure without claim language.)",
        )

    out = Path(args.output).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(out)
    print(f"OK: {out}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--idea", required=True)
    ap.add_argument("--claims", required=True)
    ap.add_argument("--figure-list", required=True)
    ap.add_argument("--figure-descriptions", required=True)
    ap.add_argument("--definitions", required=False, default=None,
                    help="Optional lexicography md; inserted at start of DETAILED DESCRIPTION.")
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    build(args)


if __name__ == "__main__":
    main()
