"""Install data from a reviewed ZIP. Never run code from the fetched archive."""
import argparse
import hashlib
import io
import json
import re
import tempfile
import urllib.request
import zipfile
from pathlib import Path

import install
import library

LIMIT = 32 * 1024 * 1024


def retrieve(config, archive, cache):
    digest = config["sha256"]
    revision = config["version"]
    if (config["repository"] != "paisenpai/gavin-agent-skills"
            or not re.fullmatch("[0-9a-f]{64}", digest)
            or not re.fullmatch("[0-9a-f]{40}", revision)):
        raise ValueError("Expected canonical repository, full commit and SHA-256")
    cached = cache / (digest + ".zip") if cache else None
    local = archive or (cached if cached and cached.is_file() else None)
    url = "https://codeload.github.com/paisenpai/gavin-agent-skills/zip/" + revision
    with (local.open("rb") if local else urllib.request.urlopen(url, timeout=30)) as stream:
        data = stream.read(LIMIT + 1)
    if len(data) > LIMIT or hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("ZIP exceeds limit or digest differs from reviewed bytes")
    if cached and not local:
        cache.mkdir(exist_ok=True, parents=True)
        with cached.open("xb") as stream:
            stream.write(data)
    return data


def unpack(data, root):
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        if sum(item.file_size for item in archive.infolist()) > LIMIT:
            raise ValueError("Oversized archive")
        for item in archive.infolist():
            parts = item.filename.split("/")
            if parts[0].startswith("gavin-agent-skills-"):
                parts = parts[1:]
            if item.is_dir() or not parts or parts[0] not in ("profiles", "skills", "VERSION"):
                continue
            for part in parts:
                if not re.fullmatch("[A-Za-z0-9_-]+(?:[.][A-Za-z0-9_-]+)*", part):
                    raise ValueError("Unsafe ZIP path")
                library.slug(part.split(".")[0].lower().replace("_", "-"))
            path = root.joinpath(*parts)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                stream.write(archive.read(item))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--agent", choices=[*library.PATHS, "all"], default="codex")
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        config = json.loads(args.config.read_text(encoding="utf-8-sig"))
        data = retrieve(config, args.archive, args.cache)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            unpack(data, root)
            # Only data paths change. Agent paths and executable code stay local.
            library.ROOT = root
            install.SKILLS = library.SKILLS = root / "skills"
            install.VERSION = config["version"]
            args.action, args.mode, args.profile = "install", "copy", config["profile"]
            library.slug(args.profile)
            args.skill = config.get("additionalSkills", [])
            args.exclude = config.get("excludedSkills", [])
            args.list = args.backup = args.sync = False
            install.run(args)
    except (OSError, KeyError, TypeError, ValueError, zipfile.BadZipFile) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
