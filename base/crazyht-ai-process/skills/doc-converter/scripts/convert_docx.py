"""Convert Word (.docx) to Markdown using pandoc or mammoth (npx).

Usage:
    python convert_docx.py <input.docx> [output.md]

Tries pandoc first (best quality), falls back to mammoth via npx.
Post-processes the result to clean up common artifacts.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

# Allow importing ensure_pandoc from same directory
sys.path.insert(
    0, os.path.dirname(os.path.abspath(__file__))
)
from ensure_pandoc import ensure_pandoc


def convert_with_pandoc(
    input_path: str,
    assets_dir: str,
    pandoc_cmd: str = "pandoc",
) -> str:
    """Convert using pandoc. Best quality + image extraction."""
    os.makedirs(assets_dir, exist_ok=True)
    result = subprocess.run(
        [
            pandoc_cmd,
            "-f", "docx",
            "-t", "gfm",
            "--wrap=none",
            f"--extract-media={assets_dir}",
            input_path,
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if result.returncode != 0:
        raise RuntimeError(f"pandoc failed: {result.stderr}")
    return result.stdout


def convert_with_mammoth(
    input_path: str,
    output_path: str,
) -> str:
    """Convert using mammoth via npx. No install needed."""
    import platform

    # npx is a .cmd on Windows — shell=True required there only
    use_shell = platform.system() == "Windows"
    if use_shell:
        cmd: str | list[str] = (
            f'npx -y mammoth --output-format=markdown'
            f' "{input_path}" "{output_path}"'
        )
    else:
        cmd = [
            "npx", "-y", "mammoth",
            "--output-format=markdown",
            input_path,
            output_path,
        ]
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        shell=use_shell,
    )
    if result.returncode != 0:
        raise RuntimeError(f"mammoth failed: {result.stderr}")
    # mammoth writes to file directly, read it back
    with open(output_path, encoding="utf-8") as f:
        return f.read()


def post_process(content: str) -> str:
    """Clean up common docx conversion artifacts."""
    # Remove base64 images (replace with placeholder)
    content = re.sub(
        r"!\[.*?\]\(data:image/[^)]+\)",
        "[Image removed — extract manually or use pandoc]",
        content,
    )

    # Clean up escaped characters from mammoth
    content = content.replace(r"\.", ".")
    content = content.replace(r"\-", "-")
    content = content.replace(r"\#", "#")

    # Remove HTML anchor tags (TOC artifacts)
    content = re.sub(r'<a id="[^"]*"></a>', "", content)

    # Remove broken TOC links (anchors like #_Toc12345 or #_Ref12345)
    content = re.sub(
        r"\[([^\]]*)\]\(#_(?:Toc|Ref)\d+\)", r"\1", content
    )

    # Remove multiple consecutive blank lines
    lines = content.split("\n")
    result: list[str] = []
    prev_blank = False
    for line in lines:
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
        print("Usage: python convert_docx.py <input.docx> [output.md]")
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

    # Try pandoc first (system or portable), fallback to mammoth
    pandoc_cmd = ensure_pandoc()
    if pandoc_cmd:
        print(f"Using pandoc ({pandoc_cmd})...")
        content = convert_with_pandoc(
            input_path, assets_dir, pandoc_cmd
        )
    else:
        print("pandoc not available, using mammoth via npx...")
        content = convert_with_mammoth(input_path, output_path)

    # Post-process
    content = post_process(content)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Converted: {output_path}")


if __name__ == "__main__":
    main()
