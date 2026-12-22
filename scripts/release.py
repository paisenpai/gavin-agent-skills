"""Package only committed files. Archive and hash are written to dist/."""
import hashlib
import io
import os
import time
import subprocess
import zipfile

from production import git, production_entries, verify_files
from library import ROOT, VERSION


def write_archive(path, rev):
    # Read canonical blobs without worktree conversion or git archive filters.
    entries = []
    for line in production_entries(rev):
        meta, name = line.split("\t", 1)
        mode, _, oid = meta.split()
        entries.append((name, int(mode, 8), oid))
    request = "".join(oid + "\n" for _, _, oid in entries).encode("ascii")
    blobs = io.BytesIO(subprocess.check_output(
        ["git", "cat-file", "--batch"], input=request, cwd=ROOT))
    stamp = time.gmtime(int(git("show", "-s", "--format=%ct", rev)))[:6]
    with zipfile.ZipFile(path, "w") as archive:
        for name, mode, oid in entries:
            actual, kind, size = blobs.readline().decode("ascii").split()
            if actual != oid or kind != "blob":
                raise ValueError(f"Unexpected Git object for {name}")
            data = blobs.read(int(size))
            if blobs.read(1) != b"\n":
                raise ValueError(f"Incomplete Git object for {name}")
            item = zipfile.ZipInfo(f"{path.stem}/{name}", stamp)
            item.create_system = 3
            item.external_attr = mode << 16
            archive.writestr(item, data, compress_type=zipfile.ZIP_DEFLATED)


def build():
    changes = git("status", "--porcelain")
    if changes:
        print(changes)
        raise SystemExit("Commit or isolate pending changes before releasing HEAD")
    rev = git("rev-parse", "HEAD")
    prefix = "gavin-agent-skills-" + VERSION
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    path = out / (prefix + ".zip")
    write_archive(path, rev)
    verify_files(path)
    with zipfile.ZipFile(path) as archive:
        if archive.testzip() or prefix + "/README.md" not in archive.namelist():
            raise SystemExit("Invalid archive")
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    path.with_suffix(".zip.sha256").write_text(digest + "  " + path.name + "\n")
    print(rev, digest, path)


if __name__ == "__main__":
    try:
        build()
    except (Exception, SystemExit) as exc:
        if os.getenv("GITHUB_ACTIONS") == "true":
            print("::error::Packaging failed - " + str(exc).splitlines()[0])
        raise
