"""Read public GitHub metadata only. Outputs untrusted data for human review."""
import json
import re
from datetime import datetime, timezone
from urllib.request import urlopen

from library import ROOT


def api(repo, suffix=""):
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
        raise ValueError("Invalid repository")
    with urlopen("https://api.github.com/repos/" + repo + suffix, timeout=8) as response:
        return json.load(response)


def review(item):
    name = item["repository"]
    old = item["sha"]
    if not re.fullmatch("[a-f0-9]{40}", old):
        raise ValueError("Expected full revision")
    meta = api(name)
    license_id = (meta.get("license") or {}).get("spdx_id")
    result = dict(archived=meta["archived"], renamed=meta["full_name"] != name,
                  pushed=meta["pushed_at"], changed=meta["pushed_at"] != item["pushed_at"],
                  license_now=license_id, license_before=item["license"],
                  review_license=not license_id or license_id != item["license"])
    if result["changed"] and not result["archived"]:
        try:
            diff = api(name, "/compare/" + old + "..." + meta["default_branch"])
            files = diff.get("files", [])
            result["commits"] = diff["ahead_by"]
            result["skills"] = [(f["status"], f["filename"]) for f in files
                                if f["filename"].endswith("SKILL.md")]
            result["check_notices"] = [f["filename"] for f in files
                                       if re.search("license|notice", f["filename"], re.I)]
            result["possibly_truncated"] = len(files) >= 300
        except (OSError, ValueError, KeyError) as error:
            result["compare_error"] = str(error)
    return result


def report():
    snapshots = json.loads((ROOT / "research/repository-inventory.json").read_text())
    checks = {item["repository"]: (lambda item=item: review(item)) for item in snapshots}
    workflows = "\n".join(p.read_text() for p in (ROOT / ".github/workflows").glob("*.yml"))
    for repo, pin in set(re.findall(r"uses: (actions/[\w-]+)@([a-f0-9]{40})", workflows)):
        def dependency(repo=repo, pin=pin):
            tag = api(repo, "/releases/latest")["tag_name"]
            latest = api(repo, "/commits/" + tag)["sha"]
            return dict(tag=tag, pinned=pin, latest=latest, needs_review=latest != pin)
        checks[repo] = dependency
    results = {}
    limited = False
    for name, check in checks.items():
        if limited:
            results[name] = {'error': 'Skipped after API rate limit'}
            continue
        try:
            results[name] = check()
        except (OSError, KeyError, ValueError) as error:
            results[name] = {"error": str(error)}
            limited = getattr(error, 'code', None) in (403, 429)
    return dict(checked=datetime.now(timezone.utc).isoformat(), results=results)


if __name__ == "__main__":
    out = ROOT / "dist/review.json"
    out.parent.mkdir(exist_ok=True)
    data = report()
    incomplete = [k for k, v in data["results"].items() if "error" in v or "compare_error" in v]
    if incomplete:
        print(f"::warning::Incomplete metadata for {len(incomplete)} sources. Review errors in report.")
    out.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(out)
