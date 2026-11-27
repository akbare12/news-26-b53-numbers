#!/usr/bin/env python3
"""Copy the pre-rendered entry.png for news-image-20261126 (account b53) to MAKEFUN_OUTPUT_DIR.

The image is rendered at build time by gen.py (Pillow) and committed as
entry.png next to this file. This program is standard-library only: it just
copies that file, verifies the copy byte for byte, and exits. It never runs
gen.py and never touches the network. The pinned sha256/size in this file
must match the committed entry.png; re-rendering the image means updating
the two EXPECTED_ constants above and re-running the stdlib-venv sim.
"""
import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "47b1d293fac8aaa27596fbf010b3bd3787288fbf019f47dc77eaa79b8f1baa32"
EXPECTED_SIZE = 187126
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def _repo_root():
    return os.path.dirname(os.path.abspath(__file__))


def _source_path():
    return os.path.join(_repo_root(), "entry.png")


def _dest_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, "entry.png")


def _sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def _check_source(path):
    if not os.path.isfile(path):
        raise SystemExit("missing entry image next to main.py: %s" % path)
    size = os.path.getsize(path)
    if size != EXPECTED_SIZE:
        raise SystemExit("entry.png size %d != expected %d" % (size, EXPECTED_SIZE))
    if size > MAX_BYTES:
        raise SystemExit("entry.png %d bytes exceeds 1 MiB cap" % size)
    with open(path, "rb") as handle:
        magic = handle.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG file")
    sha = _sha256_of(path)
    if sha != EXPECTED_SHA256:
        raise SystemExit("entry.png sha256 %s != expected %s" % (sha, EXPECTED_SHA256))
    return size, sha


def _copy_entry(src, dst):
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copied file size mismatch: %s" % dst)
    if _sha256_of(dst) != _sha256_of(src):
        raise SystemExit("copied file sha256 mismatch: %s" % dst)
    return dst


def _verify_copy(dst):
    size = os.path.getsize(dst)
    sha = _sha256_of(dst)
    if size != EXPECTED_SIZE or sha != EXPECTED_SHA256:
        raise SystemExit("output failed verification: %s (%d bytes, %s)" % (dst, size, sha))
    if size > MAX_BYTES:
        raise SystemExit("output exceeds 1 MiB cap: %d bytes" % size)
    return size, sha


def _report(dst, size, sha):
    print("copied entry.png -> %s" % dst)
    print("bytes=%d" % size)
    print("sha256=%s" % sha)
    return 0


def main(argv=None):
    src = _source_path()
    dst = _dest_path()
    _check_source(src)
    _copy_entry(src, dst)
    size, sha = _verify_copy(dst)
    return _report(dst, size, sha)


if __name__ == "__main__":
    sys.exit(main())
