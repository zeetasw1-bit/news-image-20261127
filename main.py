"""Ship the finished front page for the news-image-20261127 bounty.

The picture itself is rendered ahead of time (see the README): this
program only moves the finished entry.png into the directory the
grader points at, without touching a single byte. Before it writes
anything it checks the PNG magic bytes, and after the copy it reads
the destination back and compares SHA-256 digests, so a truncated or
mistyped file can never pass as a good run. Standard library only,
no network, no third-party packages, Python 3.13.
"""

import hashlib
import os
from pathlib import Path

PNG_MAGIC = bytes((0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A))


def _digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(65536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def _looks_like_png(path: Path) -> bool:
    with path.open("rb") as stream:
        return stream.read(len(PNG_MAGIC)) == PNG_MAGIC


def main() -> int:
    folder = Path(__file__).resolve().parent
    source = folder / "entry.png"
    if not source.is_file():
        print("entry.png is missing beside main.py")
        return 1
    if not _looks_like_png(source):
        print("entry.png does not start with the PNG magic bytes")
        return 1
    target_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    target.write_bytes(source.read_bytes())
    if not _looks_like_png(target):
        print("the copied entry.png lost its PNG magic bytes")
        return 1
    if _digest(source) != _digest(target):
        print("the copied entry.png does not match the original")
        return 1
    print(f"wrote {target} ({target.stat().st_size} bytes, sha256 {_digest(target)[:12]})")
    return 0


raise SystemExit(main())
