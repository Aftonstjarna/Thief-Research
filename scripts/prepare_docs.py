#!/usr/bin/env python3
"""Prepare MkDocs docs/ and navigation YAML from a Thief-Research GitHub Wiki checkout."""

import argparse
import re
import shutil
from pathlib import Path

SKIP_FILES = {"_Sidebar.md", "_Footer.md", "_Header.md"}
ALERT_TYPES = {"NOTE", "TIP", "IMPORTANT", "WARNING", "CAUTION"}
LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")


def yaml_quote(text: str) -> str:
    escaped = text.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def normalize_slug(text: str) -> str:
    """Normalize a heading or anchor into a Python-Markdown/GitHub-compatible key."""
    s = text.strip().lower()
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = s.replace("`", "").replace("*", "").replace("~", "")
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_-]+", "-", s).strip("-")
    return s


def toc_slugify(heading: str) -> str:
    """Compute a Python-Markdown toc slug without requiring python-markdown at import time."""
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading)
    s = s.replace("`", "").replace("*", "").replace("~", "")
    s = s.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[-\s]+", "-", s).strip("-")
    return s


def collect_heading_slugs(wiki_dir: Path, md_files: list[Path]) -> dict[str, dict[str, str]]:
    """Map page_stem -> {normalized_key: actual_toc_slug} for anchor alignment."""
    slug_map: dict[str, dict[str, str]] = {}
    for f in md_files:
        page_slugs: dict[str, str] = {}
        seen: dict[str, int] = {}
        in_code = False
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            m = HEADING_RE.match(line)
            if not m:
                continue
            base = toc_slugify(m.group(1))
            if not base:
                continue
            count = seen.get(base, 0)
            seen[base] = count + 1
            actual = base if count == 0 else f"{base}_{count}"
            page_slugs.setdefault(normalize_slug(m.group(1)), actual)
            page_slugs.setdefault(actual, actual)
        slug_map[f.stem] = page_slugs
    return slug_map


def convert_github_alerts(text: str) -> str:
    lines = text.splitlines()
    out = []
    i = 0
    while i < len(lines):
        m = re.match(r"^>\s*\[!([A-Z]+)\]\s*$", lines[i])
        if m and m.group(1) in ALERT_TYPES:
            kind = m.group(1).lower()
            out.append(f"!!! {kind}")
            i += 1
            body = []
            while i < len(lines) and lines[i].startswith(">"):
                content = re.sub(r"^>\s?", "", lines[i])
                body.append(f"    {content}" if content else "")
                i += 1
            if not body:
                out.append("    ")
            else:
                out.extend(body)
            continue
        out.append(lines[i])
        i += 1
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def rewrite_wiki_links(
    text: str,
    current_stem: str,
    page_map: dict[str, str],
    heading_slugs: dict[str, dict[str, str]],
) -> str:
    def fix_anchor(target_stem: str, anchor: str) -> str:
        norm = normalize_slug(anchor)
        page_slugs = heading_slugs.get(target_stem, {})
        if anchor in page_slugs:
            return page_slugs[anchor]
        if norm in page_slugs:
            return page_slugs[norm]
        return re.sub(r"-{2,}", "-", anchor)

    def replace(match: re.Match) -> str:
        label, target = match.group(1), match.group(2)
        if target.startswith(("http://", "https://", "mailto:")):
            return match.group(0)
        if target.startswith("#"):
            fixed = fix_anchor(current_stem, target[1:])
            return f"[{label}](#{fixed})"
        if "#" in target:
            stem, anchor = target.split("#", 1)
            if stem in page_map:
                fixed = fix_anchor(stem, anchor)
                return f"[{label}]({page_map[stem]}#{fixed})"
            return match.group(0)
        if target in page_map:
            return f"[{label}]({page_map[target]})"
        return match.group(0)

    return LINK_RE.sub(replace, text)


def parse_sidebar_sections(wiki_dir: Path, available: set[str]) -> list[tuple[str, list[tuple[str, str]]]]:
    sidebar = wiki_dir / "_Sidebar.md"
    sections: list[tuple[str, list[tuple[str, str]]]] = []
    if not sidebar.exists():
        return sections
    current_name: str | None = None
    current_items: list[tuple[str, str]] = []
    for line in sidebar.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("### "):
            if current_name and current_items:
                sections.append((current_name, current_items))
            current_name = stripped[4:].strip()
            current_items = []
            continue
        if current_name:
            m = re.match(r"^-\s*\[([^\]]+)\]\(([^)#\s]+)\)", stripped)
            if m and m.group(2) in available:
                current_items.append((m.group(1), m.group(2)))
    if current_name and current_items:
        sections.append((current_name, current_items))
    return sections


def build_nav_yaml(wiki_dir: Path, page_map: dict[str, str]) -> str:
    available = set(page_map.keys())
    used: set[str] = set()
    lines = ["nav:"]

    if "Home" in available:
        lines.append(f"  - Home: {page_map['Home']}")
        used.add("Home")

    if "Research" in available:
        lines.append(f"  - Master Index: {page_map['Research']}")
        used.add("Research")

    for section_name, items in parse_sidebar_sections(wiki_dir, available):
        filtered = [(lbl, stem) for lbl, stem in items if stem not in used]
        if not filtered:
            continue
        lines.append(f"  - {yaml_quote(section_name)}:")
        for lbl, stem in filtered:
            lines.append(f"      - {yaml_quote(lbl)}: {page_map[stem]}")
            used.add(stem)

    extras = sorted(available - used)
    if extras:
        lines.append("  - Other Pages:")
        for stem in extras:
            lines.append(f"      - {yaml_quote(stem.replace('-', ' '))}: {page_map[stem]}")

    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--wiki-dir", required=True, type=Path)
    parser.add_argument("--out-dir", required=True, type=Path)
    parser.add_argument("--base-config", required=True, type=Path)
    parser.add_argument("--out-config", required=True, type=Path)
    parser.add_argument("--assets-dir", default=Path("site_assets"), type=Path)
    args = parser.parse_args()

    wiki_dir: Path = args.wiki_dir
    out_dir: Path = args.out_dir
    if not wiki_dir.is_dir():
        raise SystemExit(f"Wiki directory not found: {wiki_dir}")

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    for subdir in ("javascripts", "stylesheets", "images"):
        src = args.assets_dir / subdir
        if src.is_dir():
            shutil.copytree(src, out_dir / subdir)

    wiki_images = wiki_dir / "images"
    if wiki_images.is_dir():
        shutil.copytree(wiki_images, out_dir / "images", dirs_exist_ok=True)

    md_files = sorted(f for f in wiki_dir.glob("*.md") if f.name not in SKIP_FILES)
    page_map = {f.stem: ("index.md" if f.stem == "Home" else f.name) for f in md_files}
    heading_slugs = collect_heading_slugs(wiki_dir, md_files)

    for f in md_files:
        text = f.read_text(encoding="utf-8")
        text = convert_github_alerts(text)
        text = rewrite_wiki_links(text, f.stem, page_map, heading_slugs)
        (out_dir / page_map[f.stem]).write_text(text, encoding="utf-8")

    base_yml = args.base_config.read_text(encoding="utf-8").rstrip()
    nav_yml = build_nav_yaml(wiki_dir, page_map)
    args.out_config.write_text(f"{base_yml}\n\n{nav_yml}", encoding="utf-8")

    print(f"Prepared {len(md_files)} pages in {out_dir} and wrote {args.out_config}.")


if __name__ == "__main__":
    main()
