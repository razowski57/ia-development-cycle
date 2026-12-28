"""Convert PDF to Markdown using pymupdf (fitz) or pdfplumber.

Usage:
    python convert_pdf.py <input.pdf> [output.md]

Tries pymupdf first (text + images), falls back to pdfplumber (text + tables).
"""

import os
import re
import sys
from pathlib import Path


def convert_with_pymupdf(
    input_path: str,
    assets_dir: str,
) -> str:
    """Convert PDF using pymupdf (fitz). Extracts text + images."""
    import fitz

    os.makedirs(assets_dir, exist_ok=True)
    lines: list[str] = []

    with fitz.open(input_path) as doc:
        for page_num, page in enumerate(doc):
            text = page.get_text("text")
            if text.strip():
                lines.append(text.strip())
                lines.append("")

            for img_idx, img in enumerate(page.get_images(full=True)):
                xref = img[0]
                base_image = doc.extract_image(xref)
                if base_image is None:
                    continue
                img_ext = base_image["ext"]
                img_name = (
                    f"page{page_num + 1}_img{img_idx + 1}.{img_ext}"
                )
                img_path = os.path.join(assets_dir, img_name)

                with open(img_path, "wb") as f:
                    f.write(base_image["image"])

                lines.append(
                    f"![Image page {page_num + 1}](assets/{img_name})"
                )
                lines.append("")

    return "\n".join(lines)


def convert_with_pdfplumber(
    input_path: str,
) -> str:
    """Convert PDF using pdfplumber. Extracts text + tables."""
    import pdfplumber

    lines: list[str] = []

    with pdfplumber.open(input_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                lines.append(text)
                lines.append("")

            for table in page.extract_tables():
                if not table or not table[0]:
                    continue
                header = table[0]
                col_count = len(header)

                def _cell(c: object) -> str:
                    """Escape pipe chars and normalize cell."""
                    return str(c or "").replace("|", "\\|")

                lines.append(
                    "| "
                    + " | ".join(_cell(c) for c in header)
                    + " |"
                )
                lines.append(
                    "| "
                    + " | ".join("---" for _ in header)
                    + " |"
                )
                for row in table[1:]:
                    # Normalize row to header column count
                    padded = list(row) + [None] * max(0, col_count - len(row))
                    lines.append(
                        "| "
                        + " | ".join(_cell(c) for c in padded[:col_count])
                        + " |"
                    )
                lines.append("")

    return "\n".join(lines)


def post_process(content: str) -> str:
    """Clean up common PDF conversion artifacts."""
    lines = content.split("\n")
    cleaned: list[str] = []

    for line in lines:
        # Remove repeated headers/footers
        if re.match(r"^.{0,30}Page \d+ sur \d+\s*$", line):
            continue

        # Remove lines that are just dots (TOC artifacts)
        if re.match(r"^[.\s]+$", line):
            continue

        # Remove "Confidential" watermarks (exact match only)
        stripped = line.strip().lower()
        if stripped == "confidential" or stripped == "confidentiel":
            continue

        cleaned.append(line)

    # Remove multiple consecutive blank lines
    result: list[str] = []
    prev_blank = False
    for line in cleaned:
        if line.strip() == "":
            if prev_blank:
                continue
            prev_blank = True
        else:
            prev_blank = False
        result.append(line)

    return "\n".join(result)


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python convert_pdf.py <input.pdf> [output.md]")
        sys.exit(1)

    input_path = sys.argv[1]
    if not os.path.exists(input_path):
        print(f"File not found: {input_path}")
        sys.exit(1)

    output_path = (
        sys.argv[2]
        if len(sys.argv) > 2
        else str(Path(input_path).with_suffix(".md"))
    )
    assets_dir = os.path.join(
        os.path.dirname(output_path), "assets"
    )

    # Try pymupdf first, fallback to pdfplumber
    try:
        import fitz  # noqa: F401

        print("Using pymupdf (fitz)...")
        content = convert_with_pymupdf(input_path, assets_dir)
    except ImportError:
        try:
            import pdfplumber  # noqa: F401

            print("Using pdfplumber...")
            content = convert_with_pdfplumber(input_path)
        except ImportError:
            print(
                "Error: neither pymupdf nor pdfplumber installed."
            )
            print("Install: pip install pymupdf pdfplumber")
            sys.exit(1)

    # Post-process
    content = post_process(content)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Converted: {output_path}")


if __name__ == "__main__":
    main()
