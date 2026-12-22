"""Build the production tree without modifying a checkout, branch or real index."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

from library import ROOT, VERSION
from validate import links, packages


def git(*args, **options):
    return subprocess.check_output(["git", *args], cwd=ROOT, **options).decode().strip()


def manifest():
    paths = (ROOT / "production.txt").read_text().splitlines()
    if paths != sorted(set(paths)) or not paths:
        raise ValueError("Expected sorted unique production paths")
    roots = set(".gitattributes .gitignore LICENSE README.md THIRD_PARTY_NOTICES.md VERSION "
                "adapters/paths.json profiles/free.json profiles/subscription.json".split())
    tools = {"scripts/" + name + ".py" for name in
             "bootstrap doctor global_routing install library profile uninstall update".split()}
    skills = {p for p in git("ls-files", "skills").splitlines()
              if not p.startswith("skills/skill-maintenance/")}
    expected = roots | tools | skills
    if set(paths) != expected:
        raise ValueError(f"Review production membership: {set(paths) ^ expected}")
    return paths


def production_entries(rev):
    listing = {line.split("\t")[1]: line for line in git("ls-tree", "-r", rev).splitlines()}
    records = []
    for name in manifest():
        entry = listing[name]
        if not entry.startswith(("100644 blob ", "100755 blob ")):
            raise ValueError(name)
        records.append(entry)
    return records


def production_tree(rev="HEAD"):
    records = production_entries(rev)
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(tmp) / "index"))
        git("read-tree", "--empty", env=env)
        git("update-index", "--index-info", input=("\n".join(records) + "\n").encode(), env=env)
        return git("write-tree", env=env)


def verify_files(archive):
    paths = manifest()
    blobs = {line.split("\t")[1]: line.split()[2] for line in git("ls-tree", "-r", "HEAD").splitlines()}
    algorithm = git("rev-parse", "--show-object-format")
    prefix = archive.stem + "/"
    with zipfile.ZipFile(archive) as package, tempfile.TemporaryDirectory() as tmp:
        files = [n for n in package.namelist() if not n.endswith("/")]
        if sorted(files) != [prefix + p for p in paths]:
            raise ValueError("Archive differs from production list")
        # Extract only listed files and compare against the reviewed sources.
        for name in paths:
            data = package.read(prefix + name)
            header = f"blob {len(data)}\0".encode()
            if hashlib.new(algorithm, header + data).hexdigest() != blobs[name]:
                raise ValueError(f"Content mismatch: {name}")
            package.extract(prefix + name, tmp)
        root = Path(tmp) / archive.stem
        for entry in (root / "skills").iterdir():
            packages(entry)
        for doc in root.glob("*.md"):
            links(doc, root)


def promote(base):
    if git("branch", "--show-current") != "dev" or git("status", "--porcelain"):
        raise SystemExit("Use a clean dev checkout")
    git("fetch", "origin", "main", "dev")
    revision = git("rev-parse", "HEAD")
    if revision != git("rev-parse", "origin/dev") or base != git("rev-parse", "origin/main"):
        raise SystemExit("Push dev first and review current origin/main")
    tree = production_tree()
    if git("rev-parse", base + "^{tree}") == tree:
        print("Already published", base)
        return
    subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests"],
                   cwd=ROOT, check=True)
    for script in ("validate", "release", "smoke_release"):
        subprocess.run([sys.executable, "-X", "utf8", "scripts/" + script + ".py"],
                       cwd=ROOT, check=True)
    if revision != git("rev-parse", "HEAD") or git("status", "--porcelain"):
        raise SystemExit("Sources changed during verification")
    commit = git("commit-tree", tree, "-p", base, "-m",
                 f"Publish production skills {VERSION} from dev {revision}")
    git("push", "origin", commit + ":refs/heads/main")
    if git("ls-remote", "origin", "refs/heads/main").split()[0] != commit:
        raise RuntimeError("Check remote main")
    print("Published", commit, tree)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", metavar="REVIEWED_MAIN_SHA")
    args = parser.parse_args()
    if args.publish:
        promote(args.publish)
    else:
        tree = production_tree()
        print(tree)
        print(git("diff", "--stat", "origin/main", tree))
