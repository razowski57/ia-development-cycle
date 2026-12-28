"""Ensure pandoc is available, downloading portable version if needed.

Usage:
    from ensure_pandoc import ensure_pandoc
    pandoc_cmd = ensure_pandoc()  # Returns path to pandoc binary
"""

import os
import platform
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
import zipfile
from pathlib import Path

PANDOC_VERSION = "3.6.4"
PORTABLE_DIR = os.path.join(tempfile.gettempdir(), "pandoc-portable")


def _is_pandoc_installed() -> str | None:
    """Check if pandoc is on PATH. Returns path or None."""
    pandoc = shutil.which("pandoc")
    if pandoc:
        return pandoc
    return None


def _get_portable_path() -> str | None:
    """Check if portable pandoc already downloaded."""
    system = platform.system()
    if system == "Windows":
        exe = os.path.join(
            PORTABLE_DIR,
            f"pandoc-{PANDOC_VERSION}",
            "pandoc.exe",
        )
    else:
        exe = os.path.join(
            PORTABLE_DIR,
            f"pandoc-{PANDOC_VERSION}",
            "bin",
            "pandoc",
        )

    if os.path.isfile(exe):
        return exe
    return None


def _safe_extract_zip(zf: zipfile.ZipFile, dest: str) -> None:
    """Extract zip with path traversal and symlink protection."""
    dest_path = Path(dest).resolve()
    dest_str = str(dest_path) + os.sep
    for info in zf.infolist():
        # Block symlinks in zip (external_attr high bytes)
        if (info.external_attr >> 16) & 0o170000 == 0o120000:
            raise RuntimeError(
                f"Zip symlink detected: {info.filename}"
            )
        target = str((dest_path / info.filename).resolve())
        if not target.startswith(dest_str) and target != str(dest_path):
            raise RuntimeError(
                f"Zip path traversal detected: {info.filename}"
            )
    zf.extractall(dest)


def _safe_extract_tar(tf: tarfile.TarFile, dest: str) -> None:
    """Extract tar with path traversal, symlink, and special file protection."""
    # Python 3.12+ has a safe filter — use it if available
    if sys.version_info >= (3, 12):
        tf.extractall(dest, filter="data")
        return

    dest_path = Path(dest).resolve()
    dest_str = str(dest_path) + os.sep
    for member in tf.getmembers():
        # Block special file types (devices, fifos)
        if not (member.isfile() or member.isdir() or member.issym() or member.islnk()):
            raise RuntimeError(
                f"Tar special file blocked: {member.name} (type={member.type})"
            )
        # Block symlinks and hardlinks pointing outside dest
        if member.issym() or member.islnk():
            if Path(member.linkname).is_absolute():
                raise RuntimeError(
                    f"Tar absolute link blocked: {member.name} -> {member.linkname}"
                )
            link_target = (dest_path / member.name).parent / member.linkname
            if not str(link_target.resolve()).startswith(dest_str):
                raise RuntimeError(
                    f"Tar symlink escape detected: {member.name} -> {member.linkname}"
                )
        target = str((dest_path / member.name).resolve())
        if not target.startswith(dest_str) and target != str(dest_path):
            raise RuntimeError(
                f"Tar path traversal detected: {member.name}"
            )
    tf.extractall(dest)


def _download_pandoc() -> str:
    """Download portable pandoc. Returns path to binary."""
    system = platform.system()
    machine = platform.machine().lower()

    if system == "Windows":
        arch = "arm64" if ("arm" in machine or "aarch" in machine) else "x86_64"
        filename = f"pandoc-{PANDOC_VERSION}-windows-{arch}.zip"
    elif system == "Darwin":
        arch = "arm64" if ("arm" in machine or "aarch" in machine) else "x86_64"
        filename = f"pandoc-{PANDOC_VERSION}-macOS-{arch}.zip"
    else:  # Linux
        arch = "arm64" if ("arm" in machine or "aarch" in machine) else "amd64"
        filename = f"pandoc-{PANDOC_VERSION}-linux-{arch}.tar.gz"

    url = (
        f"https://github.com/jgm/pandoc/releases/"
        f"download/{PANDOC_VERSION}/{filename}"
    )

    os.makedirs(PORTABLE_DIR, exist_ok=True)
    download_path = os.path.join(PORTABLE_DIR, filename)

    print(f"Downloading pandoc {PANDOC_VERSION}...")
    print(f"  URL: {url}")
    with urllib.request.urlopen(url, timeout=120) as resp:
        with open(download_path, "wb") as dl:
            dl.write(resp.read())
    print(f"  Downloaded: {download_path}")

    # Extract with path traversal protection
    print("Extracting...")
    if filename.endswith(".zip"):
        with zipfile.ZipFile(download_path, "r") as zf:
            _safe_extract_zip(zf, PORTABLE_DIR)
    elif filename.endswith(".tar.gz"):
        with tarfile.open(download_path, "r:gz") as tf:
            _safe_extract_tar(tf, PORTABLE_DIR)

    os.remove(download_path)

    exe = _get_portable_path()
    if exe is None:
        raise RuntimeError(
            f"pandoc extraction failed — "
            f"binary not found in {PORTABLE_DIR}"
        )

    # Make executable on Unix
    if system != "Windows":
        os.chmod(exe, 0o755)

    print(f"  Pandoc ready: {exe}")
    return exe


def ensure_pandoc() -> str | None:
    """Ensure pandoc is available.

    Returns:
        Path to pandoc binary, or None if unavailable
        and download failed.
    """
    # 1. Check system install
    cmd = _is_pandoc_installed()
    if cmd:
        return cmd

    # 2. Check existing portable
    exe = _get_portable_path()
    if exe:
        return exe

    # 3. Download portable
    try:
        return _download_pandoc()
    except Exception as e:
        print(
            f"Warning: could not download pandoc: {e}",
            file=sys.stderr,
        )
        return None


if __name__ == "__main__":
    result = ensure_pandoc()
    if result:
        print(f"Pandoc available at: {result}")
        subprocess.run([result, "--version"])
    else:
        print("Pandoc not available")
        sys.exit(1)
