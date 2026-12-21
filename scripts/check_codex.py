"""Query native discovery in two temporary projects without sending a model prompt."""
import argparse
import json
import shutil
import subprocess
import tempfile
import threading
from pathlib import Path

from library import PATHS, profile


def query(client, method, params, ident=None):
    message = {"method": method, "params": params}
    if ident is not None:
        message["id"] = ident
    client.stdin.write(json.dumps(message) + "\n")
    client.stdin.flush()
    if ident is None:
        return
    for line in client.stdout:
        response = json.loads(line)
        if response.get("id") == ident:
            if "error" in response:
                raise RuntimeError(f"Codex rejected {method}: {response['error']['code']}")
            return response["result"]
    raise RuntimeError(f"Codex closed the connection during {method}")


def verify(row, expected):
    root = Path.home() / PATHS["codex"]
    if row.get("errors"):
        raise ValueError("Codex reported discovery errors")
    for name in sorted(expected):
        matches = [s for s in row["skills"] if s["name"] == name]
        if len(matches) != 1:
            raise ValueError(f"{name}: expected one registration, got {len(matches)}")
        skill = matches[0]
        if not skill["enabled"] or skill["scope"] != "user":
            raise ValueError(f"{name}: disabled or wrong scope")
        if not (root / name / "SKILL.md").samefile(skill["path"]):
            raise ValueError(f"{name}: unexpected source")


def check(expected):
    codex = shutil.which("codex")
    if not codex:
        raise SystemExit("Codex CLI must be on PATH")
    with tempfile.TemporaryDirectory(prefix="codex-discovery-") as tmp:
        projects = [Path(tmp) / name for name in ("first project", "second project")]
        for project in projects:
            subprocess.run(["git", "init", "-q", str(project)], check=True)
        with subprocess.Popen([codex, "app-server"], cwd=tmp, stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE, text=True, encoding="utf-8") as client:
            timeout = threading.Timer(45, client.kill)
            timeout.start()
            try:
                query(client, "initialize", {"clientInfo": {"name": "discovery", "version": "1"}}, 1)
                query(client, "initialized", {})
                result = query(client, "skills/list", {"cwds": list(map(str, projects)),
                                                       "forceReload": True}, 2)
                rows = result["data"]
                if len(rows) != 2 or {Path(r["cwd"]).resolve() for r in rows} != {
                        p.resolve() for p in projects}:
                    raise RuntimeError("Missing project results")
                for row in rows:
                    verify(row, expected)
                    print(Path(row["cwd"]).name, len(expected), "unique enabled user skills verified")
            finally:
                client.stdin.close()
                try:
                    client.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    client.kill()
                timeout.cancel()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", default="standard")
    check(profile(parser.parse_args().profile))
