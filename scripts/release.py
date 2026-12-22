"""Package only committed files. Archive and hash are written to dist/."""
import hashlib
import subprocess
import zipfile

from production import production_tree, verify_files
from library import ROOT, VERSION


def build():
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT).decode().strip()

    if git("status", "--porcelain"):
        raise SystemExit("Commit or isolate pending changes before releasing HEAD")
    rev = git("rev-parse", "HEAD")
    prefix = "gavin-agent-skills-" + VERSION
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    path = out / (prefix + ".zip")
    git("archive", "--format=zip", "--mtime=" + git("show", "-s", "--format=%cI", rev), "--prefix=" + prefix + "/", "-o", str(path), production_tree(rev))
    verify_files(path)
    with zipfile.ZipFile(path) as archive:
        if archive.testzip() or prefix + "/README.md" not in archive.namelist():
            raise SystemExit("Invalid archive")
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    path.with_suffix(".zip.sha256").write_text(digest + "  " + path.name + "\n")
    print(rev, digest, path)


if __name__ == "__main__":
    build()
