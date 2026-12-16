"""Validate a pinned release archive and stage the original app plus our overlay."""
from __future__ import annotations

import html
import re
import shutil
import stat
import sys
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
MAX_ENTRIES = 15000
MAX_BYTES = 2 * 1024**3
MAX_FILE_BYTES = 512 * 1024**2
STYLE = '<link rel="stylesheet" href="/zentra/theme.css" data-zentra-theme="1">'
MARKER = 'data-zentra-footer="1"'


def extract_verified_archive(archive: Path, destination: Path) -> None:
    """Validate every member before extracting to an empty, unused directory."""
    if destination.exists() or destination.is_symlink():
        raise ValueError("destination already exists")
    with zipfile.ZipFile(archive) as zf:
        infos = zf.infolist()
        if not infos or len(infos) > MAX_ENTRIES:
            raise ValueError("archive member count outside limits")
        seen = set()
        total = 0
        for info in infos:
            name = info.filename
            p = PurePosixPath(name)
            raw_parts = name.rstrip("/").split("/")
            mode = (info.external_attr >> 16) & 0xFFFF
            kind = stat.S_IFMT(mode)
            if (
                not name or p.is_absolute() or "\\" in name or ":" in name
                or "\x00" in name or any(part in ("", ".", "..") for part in raw_parts)
                or kind not in (0, stat.S_IFREG, stat.S_IFDIR)
                or (kind == stat.S_IFDIR and not info.is_dir())
                or (kind == stat.S_IFREG and info.is_dir())
                or info.flag_bits & 1
            ):
                raise ValueError(f"unsafe archive member: {name!r}")
            normalized = p.as_posix()
            if normalized in seen:
                raise ValueError(f"duplicate archive member: {name!r}")
            seen.add(normalized)
            total += info.file_size
            if info.file_size > MAX_FILE_BYTES or total > MAX_BYTES:
                raise ValueError("archive expansion exceeds limits")
        destination.mkdir(parents=True)
        for info in infos:
            out = destination.joinpath(*PurePosixPath(info.filename).parts)
            if info.is_dir():
                out.mkdir(parents=True, exist_ok=True)
                continue
            out.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as source, out.open("xb") as target:
                shutil.copyfileobj(source, target, length=1024 * 1024)


def decorate_document(document: str) -> str:
    # Never rewrite JS, tool UI markup, form handlers or content outside the simple app.
    if not re.search(r'data-simple-nav\s*=\s*["\']true["\']', document, flags=re.I):
        return document
    if 'data-zentra-theme="1"' in document:
        return document
    if not re.search(r"</head\s*>", document, flags=re.I) or not re.search(r"</body\s*>", document, flags=re.I):
        raise ValueError("expected complete HTML document")
    lang = re.search(r'<html\b[^>]*\blang\s*=\s*["\']([^"\']+)["\']', document, flags=re.I)
    pt = bool(lang and lang.group(1).lower().startswith("pt"))
    nav_label = "Informações da instância" if pt else "Instance information"
    privacy = "Privacidade" if pt else "Privacy"
    terms = "Termos de uso" if pt else "Usage terms"
    source = "Código-fonte" if pt else "Source code"
    footer = (
        f'<nav class="zentra-meta" {MARKER} aria-label="{html.escape(nav_label)}">'
        f'<span class="zentra-credit">Zentra Projects</span>'
        f'<a href="/zentra/privacy.html">{privacy}</a>'
        f'<a href="/zentra/terms.html">{terms}</a>'
        f'<a href="/SOURCE.txt">{source}</a>'
        '</nav>'
    )
    document = re.sub(r"</head\s*>", STYLE + "\n</head>", document, count=1, flags=re.I)
    return re.sub(r"</body\s*>", footer + "\n</body>", document, count=1, flags=re.I)


def prepare(archive: Path, destination: Path) -> int:
    extract_verified_archive(archive, destination)
    if not (destination / "index.html").is_file() or not (destination / "assets").is_dir():
        raise ValueError("release structure missing")
    # An unexpected upstream overlay must not be overwritten silently.
    shutil.copytree(ROOT / "zentra", destination / "zentra")
    if not (destination / "LICENSE").exists():
        shutil.copyfile(ROOT / "LICENSE", destination / "LICENSE")
    shutil.copyfile(ROOT / "SOURCE.txt", destination / "SOURCE.txt")
    shutil.copyfile(ROOT / "llms.txt", destination / "llms.txt")
    shutil.copyfile(ROOT / "robots.txt", destination / "robots.txt")
    modified = 0
    for path in destination.rglob("*.html"):
        if path.is_relative_to(destination / "zentra"):
            continue
        source = path.read_text(encoding="utf-8")
        updated = decorate_document(source)
        if updated != source:
            path.write_text(updated, encoding="utf-8")
            modified += 1
    if not modified or 'data-zentra-theme="1"' not in (destination / "index.html").read_text(encoding="utf-8"):
        raise ValueError("simple homepage overlay was not applied")
    return modified


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: prepare_release.py ARCHIVE OUTPUT")
    count = prepare(Path(sys.argv[1]), Path(sys.argv[2]))
    print(f"Validated archive; applied Zentra overlay to {count} HTML documents")
