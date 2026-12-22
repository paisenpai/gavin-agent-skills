"""Keep disposable applications outside the central library, including on nested CI runners."""
import os
from pathlib import Path
import tempfile


TARGET = Path(os.environ.get("SKILLS_TEST_CHECKOUT", Path(__file__).resolve().parents[1]))


def scratch(prefix="skills test "):
    checkout = Path(__file__).resolve().parents[1]
    candidates = [Path(tempfile.gettempdir())]
    if os.name == "nt" and os.getenv("LOCALAPPDATA"):
        candidates.append(Path(os.environ["LOCALAPPDATA"]) / "Temp")
    else:
        candidates.append(Path("/tmp"))
    candidates.append(checkout.parent)
    for candidate in candidates:
        parent = candidate.resolve()
        if parent == checkout or checkout in parent.parents:
            continue
        try:
            return tempfile.TemporaryDirectory(prefix=prefix, dir=parent)
        except OSError:
            continue
    raise OSError("Set TMPDIR to a writable location outside the skills checkout")
