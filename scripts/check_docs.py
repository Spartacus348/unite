#!/usr/bin/env python3
"""Check selected Markdown documents for common, objective issues."""

from __future__ import annotations

import argparse
import html
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urlsplit


FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
ATX_HEADING_RE = re.compile(r"^ {0,3}#{1,6}\s+(.*?)\s*#*\s*$")
SETEXT_HEADING_RE = re.compile(r"^ {0,3}(=+|-+)\s*$")
FOOTNOTE_DEFINITION_RE = re.compile(r"^ {0,3}\[\^([^\]]+)\]:")
FOOTNOTE_REFERENCE_RE = re.compile(r"\[\^([^\]]+)\]")
INLINE_LINK_RE = re.compile(
    r"!?\[[^\]\n]*\]\(\s*(<[^>\n]*>|(?:\\.|[^()\s]|\([^()\n]*\))*)"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)"
)
HTML_HREF_RE = re.compile(r"\bhref\s*=\s*([\"'])(.*?)\1", re.IGNORECASE)
HTML_ID_RE = re.compile(r"\bid\s*=\s*([\"'])(.*?)\1", re.IGNORECASE)
HTML_NAME_RE = re.compile(r"<a\b[^>]*\bname\s*=\s*([\"'])(.*?)\1", re.IGNORECASE)


@dataclass(frozen=True)
class Finding:
    path: Path
    line: int
    message: str


def visible_lines(text: str) -> list[str]:
    """Return source lines with fenced code contents blanked out."""
    result: list[str] = []
    fence_character: str | None = None
    fence_length = 0

    for line in text.splitlines():
        match = FENCE_RE.match(line)
        if fence_character is None and match:
            marker = match.group(1)
            fence_character = marker[0]
            fence_length = len(marker)
            result.append("")
        elif fence_character is not None:
            closing = re.match(r"^ {0,3}(`+|~+)\s*$", line)
            if (
                closing
                and closing.group(1)[0] == fence_character
                and len(closing.group(1)) >= fence_length
            ):
                fence_character = None
                fence_length = 0
            result.append("")
        else:
            result.append(line)
    return result


def without_inline_code(line: str) -> str:
    """Remove simple Markdown code spans while retaining surrounding syntax."""
    return re.sub(r"(`+).*?\1", "", line)


def heading_slug(heading: str) -> str:
    heading = html.unescape(heading)
    heading = re.sub(r"!??\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    heading = re.sub(r"<[^>]*>", "", heading)
    heading = re.sub(r"[`*_~]", "", heading)
    heading = re.sub(r"\\(.)", r"\1", heading).lower()

    slug_parts: list[str] = []
    for character in heading:
        category = unicodedata.category(character)
        if character.isspace():
            slug_parts.append("-")
        elif character == "-" or category[0] in {"L", "N"}:
            slug_parts.append(character)
    return re.sub(r"-+", "-", "".join(slug_parts)).strip("-")


def anchors_in(lines: list[str]) -> set[str]:
    anchors: set[str] = set()
    slug_counts: dict[str, int] = {}

    for index, line in enumerate(lines):
        heading_match = ATX_HEADING_RE.match(line)
        heading: str | None = heading_match.group(1) if heading_match else None
        if heading is None and index + 1 < len(lines) and line.strip():
            if SETEXT_HEADING_RE.match(lines[index + 1]):
                heading = line.strip()

        if heading is not None:
            base_slug = heading_slug(heading)
            if base_slug:
                occurrence = slug_counts.get(base_slug, 0)
                slug_counts[base_slug] = occurrence + 1
                anchors.add(base_slug if occurrence == 0 else f"{base_slug}-{occurrence}")

        for match in HTML_ID_RE.finditer(line):
            anchors.add(html.unescape(match.group(2)))
        for match in HTML_NAME_RE.finditer(line):
            anchors.add(html.unescape(match.group(2)))
    return anchors


def is_external_target(target: str) -> bool:
    return target.startswith("//") or bool(urlsplit(target).scheme)


def check_file(path: Path) -> tuple[list[Finding], int, int, int]:
    findings: list[Finding] = []
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        return [Finding(path, 1, f"cannot read Markdown file: {error}")], 0, 0, 0

    raw_lines = text.splitlines()
    lines = visible_lines(text)
    for line_number, line in enumerate(raw_lines, 1):
        if line.rstrip() != line:
            findings.append(Finding(path, line_number, "trailing whitespace"))

    definitions: set[str] = set()
    references: list[tuple[int, str]] = []
    links: list[tuple[int, str]] = []

    for line_number, line in enumerate(lines, 1):
        searchable = without_inline_code(line)
        definition = FOOTNOTE_DEFINITION_RE.match(searchable)
        if definition:
            definitions.add(definition.group(1))
        for reference in FOOTNOTE_REFERENCE_RE.finditer(searchable):
            label = reference.group(1)
            if not definition or reference.start() != definition.start():
                references.append((line_number, label))

        for match in INLINE_LINK_RE.finditer(searchable):
            target = match.group(1)
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1]
            links.append((line_number, target.replace(r"\(", "(").replace(r"\)", ")")))
        for match in HTML_HREF_RE.finditer(searchable):
            links.append((line_number, html.unescape(match.group(2))))

    for line_number, label in references:
        if label not in definitions:
            findings.append(Finding(path, line_number, f"undefined footnote reference: [^{label}]"))

    anchor_cache: dict[Path, set[str]] = {path.resolve(): anchors_in(lines)}
    for line_number, target in links:
        if not target or is_external_target(target):
            continue

        parsed = urlsplit(target)
        target_path = unquote(parsed.path)
        fragment = unquote(parsed.fragment)
        resolved = (path.parent / target_path).resolve() if target_path else path.resolve()

        if not resolved.exists():
            findings.append(Finding(path, line_number, f"missing local link target: {target}"))
            continue
        if not fragment:
            continue
        if not resolved.is_file() or resolved.suffix.lower() not in {".md", ".html", ".htm"}:
            findings.append(
                Finding(path, line_number, f"cannot verify fragment for non-Markdown/HTML target: {target}")
            )
            continue
        if resolved not in anchor_cache:
            try:
                target_text = resolved.read_text(encoding="utf-8")
            except (OSError, UnicodeError) as error:
                findings.append(Finding(path, line_number, f"cannot read link target {target}: {error}"))
                continue
            target_lines = visible_lines(target_text)
            if resolved.suffix.lower() == ".html" or resolved.suffix.lower() == ".htm":
                anchor_cache[resolved] = {
                    html.unescape(match.group(2))
                    for target_line in target_lines
                    for match in HTML_ID_RE.finditer(target_line)
                } | {
                    html.unescape(match.group(2))
                    for target_line in target_lines
                    for match in HTML_NAME_RE.finditer(target_line)
                }
            else:
                anchor_cache[resolved] = anchors_in(target_lines)
        if fragment not in anchor_cache[resolved]:
            findings.append(Finding(path, line_number, f"missing fragment #{fragment} in {target_path or path.name}"))

    return findings, len(links), len(references), len(definitions)


def markdown_files(paths: list[Path], project_root: Path) -> tuple[list[Path], list[str]]:
    files: set[Path] = set()
    errors: list[str] = []
    for supplied_path in paths:
        path = supplied_path if supplied_path.is_absolute() else Path.cwd() / supplied_path
        if not path.exists():
            errors.append(f"path does not exist: {supplied_path}")
        elif path.is_dir():
            files.update(candidate.resolve() for candidate in path.rglob("*") if candidate.is_file() and candidate.suffix.lower() == ".md")
        elif path.is_file() and path.suffix.lower() == ".md":
            files.add(path.resolve())
        else:
            errors.append(f"not a Markdown file or directory: {supplied_path}")
    return sorted(files), errors


def display_path(path: Path, project_root: Path) -> str:
    try:
        return path.relative_to(project_root).as_posix()
    except ValueError:
        return str(path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path, help="Markdown files or directories (default: project docs/)")
    args = parser.parse_args(argv)

    project_root = Path(__file__).resolve().parent.parent
    supplied_paths = args.paths or [project_root / "docs"]
    files, path_errors = markdown_files(supplied_paths, project_root)
    for error in path_errors:
        print(f"error: {error}", file=sys.stderr)
    if path_errors:
        return 2
    if not files:
        print("error: no Markdown files found", file=sys.stderr)
        return 2

    total_links = total_references = total_definitions = 0
    total_findings = 0
    for path in files:
        findings, link_count, reference_count, definition_count = check_file(path)
        total_links += link_count
        total_references += reference_count
        total_definitions += definition_count
        for finding in findings:
            print(f"{display_path(finding.path, project_root)}:{finding.line}: {finding.message}")
        total_findings += len(findings)

    print(
        f"Checked {len(files)} Markdown file(s), {total_links} link(s), "
        f"{total_references} footnote reference(s), and {total_definitions} footnote definition(s)."
    )
    if total_findings:
        print(f"Found {total_findings} issue(s).")
        return 1
    print("No issues found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())