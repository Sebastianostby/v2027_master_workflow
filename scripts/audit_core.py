#!/usr/bin/env python3
"""Read-only integrity audit for v2027_master_core/.

Checks LaTeX includes, packages.sty hazards, references.bib syntax, citation
cross-references, PDF-to-bib alignment, and litteraturmatrise.md hygiene.
Never writes to or modifies v2027_master_core/.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORE = ROOT / "v2027_master_core"

ACADEMIC_TYPES = {
    "article",
    "unpublished",
    "book",
    "incollection",
    "inproceedings",
    "phdthesis",
    "mastersthesis",
    "techreport",
}


def strip_tex_comments(text: str) -> str:
    cleaned_lines: list[str] = []
    for line in text.splitlines():
        # Strip unescaped % comments
        cleaned_lines.append(re.sub(r"(?<!\\)%.*$", "", line))
    return "\n".join(cleaned_lines)


def parse_bib(bib_path: Path) -> list[dict[str, str]]:
    if not bib_path.exists():
        return []
    text = bib_path.read_text(encoding="utf-8", errors="replace")
    entries: list[dict[str, str]] = []
    pattern = re.compile(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", re.MULTILINE)
    matches = list(pattern.finditer(text))
    for idx, match in enumerate(matches):
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        body = text[start:end]
        entry: dict[str, str] = {
            "type": match.group(1).lower(),
            "key": match.group(2).strip(),
        }
        for field in ("author", "title", "year", "date", "doi", "url", "urldate"):
            fmatch = re.search(
                rf"\b{field}\s*=\s*(?:\{{((?:[^{{}}]|\{{[^{{}}]*\}})*)\}}|\"([^\"]*)\"|(\d+))",
                body,
                re.IGNORECASE | re.DOTALL,
            )
            if fmatch:
                val = next(g for g in fmatch.groups() if g is not None)
                entry[field] = " ".join(val.split())
        entries.append(entry)
    return entries


def check_packages(pkg_path: Path) -> list[str]:
    findings: list[str] = []
    if not pkg_path.exists():
        return ["Missing `packages.sty`."]
    text = strip_tex_comments(pkg_path.read_text(encoding="utf-8", errors="replace"))

    pkg_loads: dict[str, list[str]] = defaultdict(list)
    for m in re.finditer(r"\\usepackage(?:\[(.*?)\])?\{(.*?)\}", text):
        opts = (m.group(1) or "").strip()
        for pkg in m.group(2).split(","):
            name = pkg.strip()
            if name:
                pkg_loads[name].append(opts)

    for name, opts_list in sorted(pkg_loads.items()):
        if len(opts_list) > 1:
            findings.append(
                f"`packages.sty` loads package `{name}` {len(opts_list)} times "
                f"with options {opts_list} (risk of LaTeX option clash)."
            )

    if "minted" in pkg_loads:
        findings.append(
            "`packages.sty` loads `minted` (requires `-shell-escape` and `pygments` "
            "if compiled locally; verify if code listings are needed)."
        )
    if re.search(r"\\equationautorefname\}\{Equation\}", text):
        findings.append(
            "`packages.sty` sets `\\equationautorefname` to English `Equation` instead of `Ligning`."
        )
    if re.search(r"\\footnotesize\{Source:", text):
        findings.append(
            "`packages.sty` `\\source` macro uses English `Source:` instead of Norwegian `Kilde:`."
        )
    return findings


def check_tex_files(tex_files: list[Path], bib_keys: set[str]) -> tuple[list[str], set[str]]:
    findings: list[str] = []
    cited_keys: set[str] = set()

    cite_re = re.compile(
        r"\\(?:text|paren|auto|foot|full|no)?cites?(?:\[[^\]]*\]){0,2}\{([^}]+)\}"
    )
    input_re = re.compile(r"\\(?:input|include)\{([^}]+)\}")
    import_re = re.compile(r"\\import\{([^}]+)\}\{([^}]+)\}")
    gfx_re = re.compile(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}")

    for tex in tex_files:
        rel = tex.relative_to(CORE)
        text = strip_tex_comments(tex.read_text(encoding="utf-8", errors="replace"))

        for m in cite_re.finditer(text):
            for key in m.group(1).split(","):
                k = key.strip()
                if k:
                    cited_keys.add(k)
                    if k not in bib_keys:
                        findings.append(f"`{rel}` cites undefined key `{k}`.")

        for m in input_re.finditer(text):
            target = m.group(1).strip()
            candidate = CORE / target
            if not candidate.exists() and not (CORE / f"{target}.tex").exists():
                findings.append(f"`{rel}` has missing `\\input` target `{target}`.")

        for m in import_re.finditer(text):
            folder, fname = m.group(1).strip(), m.group(2).strip()
            candidate = CORE / folder / fname
            if not candidate.exists() and not (CORE / folder / f"{fname}.tex").exists():
                findings.append(
                    f"`{rel}` has missing `\\import` target `{folder}{fname}`."
                )

        for m in gfx_re.finditer(text):
            img = m.group(1).strip()
            if not (CORE / img).exists():
                findings.append(f"`{rel}` references missing image `{img}`.")

    return findings, cited_keys


def check_bib_and_sources(entries: list[dict[str, str]], pkg_text: str) -> list[str]:
    findings: list[str] = []
    bib_by_key = {e["key"]: e for e in entries}
    has_nodate_string = bool(re.search(r"\bnodate\s*=", pkg_text))

    # BibLaTeX syntax / formatting traps
    for e in entries:
        key = e["key"]
        author = e.get("author", "")
        if "(" in author or ")" in author:
            findings.append(
                f"`references.bib` entry `{key}` has parentheses in `author` (`{author}`) — "
                "breaks BibLaTeX APA name rendering."
            )
        if "year" not in e and "date" not in e and not has_nodate_string:
            findings.append(
                f"`references.bib` entry `{key}` lacks both `year` and `date` "
                "and `packages.sty` does not define `nodate` (may render as `nodate` instead of Norwegian `u.å.`)."
            )

    # Academic PDFs vs Bib keys
    acad_dir = CORE / "sources" / "academic"
    acad_pdfs = (
        {p.stem: p for p in sorted(acad_dir.glob("*.pdf"))} if acad_dir.exists() else {}
    )
    for stem in sorted(acad_pdfs):
        if stem not in bib_by_key:
            findings.append(
                f"PDF `sources/academic/{stem}.pdf` has no matching entry in `sources/references.bib`."
            )
    for key, e in sorted(bib_by_key.items()):
        if e["type"] in ACADEMIC_TYPES and key not in acad_pdfs:
            findings.append(
                f"Academic bib entry `{key}` (`@{e['type']}`) has no matching PDF in `sources/academic/`."
            )

    # Litteraturmatrise checks
    matrix_path = CORE / "sources" / "litteraturmatrise.md"
    if matrix_path.exists():
        matrix = matrix_path.read_text(encoding="utf-8", errors="replace")
        utkast_count = len(re.findall(r"UTKAST\s*[–-]\s*ikke kontrollert", matrix))
        if utkast_count:
            findings.append(
                f"`sources/litteraturmatrise.md` has {utkast_count} entries still tagged "
                "`UTKAST – ikke kontrollert`."
            )
        legacy_paths = re.findall(r"01_kilder/[^\s)]+", matrix)
        if legacy_paths:
            findings.append(
                f"`sources/litteraturmatrise.md` contains {len(legacy_paths)} legacy "
                "`01_kilder/...` path reference(s) (actual folders are `sources/academic/` and `sources/online/`)."
            )
        sjekk_count = len(re.findall(r"\[(?:SJEKK|VIKTIG)", matrix))
        if sjekk_count:
            findings.append(
                f"`sources/litteraturmatrise.md` contains {sjekk_count} unresolved `[SJEKK]`/`[VIKTIG]` marker(s)."
            )
        matrix_lower = matrix.lower()
        for key, e in sorted(bib_by_key.items()):
            if e["type"] in ACADEMIC_TYPES:
                # Match either citekey or first author surname + year
                surname = re.sub(r"\d+$", "", key).lower()
                year = e.get("year", "")
                if key.lower() not in matrix_lower and not (
                    surname in matrix_lower and year and year in matrix_lower
                ):
                    findings.append(
                        f"Academic bib entry `{key}` appears missing from `sources/litteraturmatrise.md`."
                    )
    else:
        findings.append("Missing `sources/litteraturmatrise.md`.")

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only audit of v2027_master_core/")
    parser.add_argument("--markdown", action="store_true", help="Format output as Markdown")
    args = parser.parse_args()

    if not CORE.exists():
        print(f"Error: {CORE} not found.", file=sys.stderr)
        return 2

    tex_files = sorted(CORE.rglob("*.tex"))
    bib_entries = parse_bib(CORE / "sources" / "references.bib")
    bib_keys = {e["key"] for e in bib_entries}

    acad_pdfs = list((CORE / "sources" / "academic").glob("*.pdf"))
    online_pdfs = list((CORE / "sources" / "online").glob("*.pdf"))
    images = [p for p in (CORE / "images").glob("*") if p.is_file()]
    examples = list((CORE / "example_submissions").glob("*.pdf"))

    pkg_path = CORE / "packages.sty"
    pkg_text = (
        strip_tex_comments(pkg_path.read_text(encoding="utf-8", errors="replace"))
        if pkg_path.exists()
        else ""
    )
    pkg_findings = check_packages(pkg_path)
    tex_findings, cited_keys = check_tex_files(tex_files, bib_keys)
    source_findings = check_bib_and_sources(bib_entries, pkg_text)

    sections = [p.name for p in sorted((CORE / "sections").glob("*.tex"))]
    uncited = sorted(bib_keys - cited_keys)

    if args.markdown:
        print("# Read-Only Audit Report: `v2027_master_core/`\n")
        print("## Inventory")
        print(f"- `.tex` files: {len(tex_files)} (`sections/`: {', '.join(sections) or 'none'})")
        print(f"- Bibliography entries (`references.bib`): {len(bib_entries)} (currently cited in `.tex`: {len(cited_keys)})")
        print(f"- Academic PDFs: {len(acad_pdfs)} | Online PDFs: {len(online_pdfs)} | Example submissions: {len(examples)}")
        print(f"- Images: {len(images)}\n")
        for title, items in [
            ("LaTeX & `packages.sty`", pkg_findings + tex_findings),
            ("Bibliography & Sources", source_findings),
        ]:
            print(f"## {title}")
            if not items:
                print("- No issues found.")
            else:
                for item in items:
                    print(f"- {item}")
            print()
        if uncited:
            print(f"## Uncited `references.bib` Entries ({len(uncited)})")
            print("- " + ", ".join(f"`{k}`" for k in uncited))
    else:
        print("=== Read-Only Audit: v2027_master_core/ ===")
        print(
            f"Inventory: {len(tex_files)} .tex ({', '.join(sections)}), "
            f"{len(bib_entries)} bib entries ({len(cited_keys)} cited), "
            f"{len(acad_pdfs)} academic PDFs, {len(online_pdfs)} online PDFs, "
            f"{len(images)} image(s), {len(examples)} example submission(s)\n"
        )
        all_groups = [
            ("LaTeX & packages.sty", pkg_findings + tex_findings),
            ("Bibliography & Sources", source_findings),
        ]
        total = 0
        for title, items in all_groups:
            print(f"[{title}]")
            if not items:
                print("  (no issues)")
            for item in items:
                total += 1
                print(f"  - {item}")
            print()
        print(f"[Uncited references.bib entries: {len(uncited)}/{len(bib_entries)}]")
        if uncited:
            print("  " + ", ".join(uncited))
        print(f"\nTotal actionable findings: {total}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
