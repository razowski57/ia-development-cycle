"""Post-processing cleanup for converted markdown files."""
import os
import re
import sys
from collections.abc import Callable


def _split_code_blocks(content: str) -> list[tuple[str, bool]]:
    """Split content into (text, is_code_block) segments.

    Ensures regex transformations only apply outside code blocks.
    """
    segments: list[tuple[str, bool]] = []
    parts = re.split(r"(```[^\n]*\n.*?```)", content, flags=re.DOTALL)
    for i, part in enumerate(parts):
        # Odd indices are code blocks (captured groups)
        segments.append((part, i % 2 == 1))
    return segments


def _apply_outside_code(
    content: str,
    transform: Callable[[str], str],
) -> str:
    """Apply a transform function only outside fenced code blocks."""
    segments = _split_code_blocks(content)
    result: list[str] = []
    for text, is_code in segments:
        if is_code:
            result.append(text)
        else:
            result.append(transform(text))
    return "".join(result)


def _fix_image_paths(text: str) -> str:
    """Fix backslashes in image paths."""
    # Markdown image links: ![alt](path\with\backslashes)
    text = re.sub(
        r'(!\[[^\]]*\]\()([^)]+)(\))',
        lambda m: m.group(1) + m.group(2).replace("\\", "/") + m.group(3),
        text,
    )
    # HTML img src: <img src="path\with\backslashes">
    text = re.sub(
        r'(<img[^>]*src=")([^"]+)(")',
        lambda m: m.group(1) + m.group(2).replace("\\", "/") + m.group(3),
        text,
    )
    return text


def _convert_img_tags(text: str) -> str:
    """Convert <img> tags to markdown."""
    return re.sub(
        r'<img\s+src="([^"]+)"[^>]*/?\s*>',
        r'![](\1)',
        text,
    )


def _clean_figure_blocks(text: str) -> str:
    """Convert <figure>/<figcaption> blocks."""
    text = re.sub(r"<figure>\s*", "", text)
    text = re.sub(r"</figure>\s*", "", text)
    text = re.sub(
        r"<figcaption[^>]*>([^<]*)</figcaption>",
        r"*\1*",
        text,
    )
    return text


def _remove_empty_elements(text: str) -> str:
    """Remove empty anchors, spans, <u> tags, empty comments."""
    text = re.sub(r'<a\s+id="[^"]*"\s*>\s*</a>', "", text)
    text = re.sub(r'<span\s+id="[^"]*"\s*>\s*</span>', "", text)
    text = re.sub(r"<span[^>]*>\s*</span>", "", text)
    text = re.sub(r"</?u>", "", text)
    text = re.sub(r"<!--\s*-->", "", text)
    return text


def _remove_toc(text: str) -> str:
    """Remove TOC lines and dot patterns."""
    text = re.sub(
        r"^.*#_Toc\d+.*$", "", text, flags=re.MULTILINE
    )
    text = re.sub(
        r"^[.\s]{5,}$", "", text, flags=re.MULTILINE
    )
    return text


def cleanup(path: str) -> None:
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    original_len = len(content)

    # Apply transformations only outside code blocks
    content = _apply_outside_code(content, _fix_image_paths)
    content = _apply_outside_code(content, _convert_img_tags)
    content = _apply_outside_code(content, _clean_figure_blocks)
    content = _apply_outside_code(content, _remove_empty_elements)
    content = _apply_outside_code(content, _remove_toc)

    # Convert simple HTML tables to pipe tables (outside code blocks)
    content = _apply_outside_code(content, convert_simple_html_tables)

    # Remove excessive blank lines (more than 2) — safe globally
    content = re.sub(r"\n{4,}", "\n\n\n", content)

    # Clean trailing whitespace only (preserve leading indentation)
    content = content.rstrip() + "\n"

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    print(
        f"  Cleaned: {os.path.basename(path)} "
        f"({original_len} -> {len(content)} chars)"
    )


def convert_simple_html_tables(content: str) -> str:
    """Convert simple HTML tables to markdown pipe tables."""
    table_pattern = re.compile(
        r"<table[^>]*>(.*?)</table>",
        re.DOTALL,
    )

    def table_to_markdown(match: re.Match) -> str:
        table_html = match.group(1)

        # Skip tables with colspan/rowspan (complex)
        if "colspan" in table_html or "rowspan" in table_html:
            return match.group(0)

        # Skip tables with nested lists or paragraphs
        if "<ul>" in table_html or "<ol>" in table_html:
            return match.group(0)
        if table_html.count("<p>") > table_html.count("<tr>"):
            return match.group(0)

        rows = re.findall(
            r"<tr[^>]*>(.*?)</tr>", table_html, re.DOTALL
        )
        if not rows:
            return match.group(0)

        md_rows: list[list[str]] = []
        for row in rows:
            cells = re.findall(
                r"<t[dh][^>]*>(.*?)</t[dh]>",
                row,
                re.DOTALL,
            )
            cleaned = []
            for cell in cells:
                # Remove HTML tags, keep text
                text = re.sub(r"<[^>]+>", "", cell)
                text = text.strip().replace("\n", " ")
                text = re.sub(r"\s+", " ", text)
                # Escape pipe characters in cell content
                text = text.replace("|", "\\|")
                cleaned.append(text)
            md_rows.append(cleaned)

        if not md_rows:
            return match.group(0)

        # Ensure all rows have same column count
        max_cols = max(len(r) for r in md_rows)
        for row in md_rows:
            while len(row) < max_cols:
                row.append("")

        # Build pipe table
        lines = []
        header = md_rows[0]
        lines.append("| " + " | ".join(header) + " |")
        lines.append("| " + " | ".join("---" for _ in header) + " |")
        for row in md_rows[1:]:
            lines.append("| " + " | ".join(row) + " |")

        return "\n".join(lines)

    return table_pattern.sub(table_to_markdown, content)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python cleanup_md.py <file.md> [...]")
        sys.exit(1)

    for path in sys.argv[1:]:
        if os.path.isfile(path):
            cleanup(path)
        else:
            print(f"  Skipped (not found): {path}")
