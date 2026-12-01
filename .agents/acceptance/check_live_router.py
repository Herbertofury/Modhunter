"""Check the current router without treating a historical source tree as immutable."""
import argparse
import hashlib
import json
import re
import time
from urllib.error import HTTPError, URLError
from urllib.request import urlopen
from pathlib import Path
from test_guidance import ROOT

ORIGINAL_SHA256 = "04cf47717bb15f1136fe117dbc788c71b08c06b11f977168cf4e76f468fc0aae"
REQUIRED_CURRENT_ROUTES = (
    "guidance/PRE_RELEASE_OPTIMIZATION.md",
    "guidance/CLI_FIRST_EXECUTION.md",
    "docs/GAME-SYSTEMS-EXCHANGE.md",
    "guidance/DESIGN_QUALITY_STANDARD.md#portfolio-interface-quality-contract",
    "guidance/templates/INTERFACE_QUALITY_RECEIPT.md",
)

UPSTREAM = "https://github.com/Herbertofury/Athena"
MAX_MANIFEST = 32768
SHA256 = re.compile(r"[0-9a-f]{64}")
POLICY_NAME = re.compile(r"[A-Z][A-Z0-9_]*\.md")

def load_upstream(commit: str) -> bytes:
    url = f"https://raw.githubusercontent.com/Herbertofury/Athena/{commit}/guidance/registry/repository-governance.json"
    for delay in (0, 1, 3):
        if delay:
            time.sleep(delay)
        try:
            with urlopen(url, timeout=8) as response:
                if response.geturl() != url:
                    raise ValueError("Canonical manifest redirected unexpectedly")
                return response.read(MAX_MANIFEST + 1)
        except HTTPError as error:
            if error.code not in (429, 500, 502, 503, 504) or delay == 3:
                raise
        except (URLError, TimeoutError):
            if delay == 3:
                raise
    raise ValueError("Unable to read canonical manifest")

def check_live_pin(fetch=load_upstream) -> None:
    lock = json.loads((ROOT / ".athena/governance-lock.json").read_text(encoding="utf-8"))
    if (not isinstance(lock, dict) or lock.get("schemaVersion") != 1
            or lock.get("digestFormat") != "sha256-utf8-lf"
            or lock.get("sourceRepository") != UPSTREAM
            or lock.get("sourceWorkingTreeDirty") is not False):
        raise ValueError("Invalid or dirty Athena guidance lock")
    commit = lock.get("sourceCommit")
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError("Athena guidance must pin an exact source commit")
    raw = fetch(commit)
    if len(raw) > MAX_MANIFEST:
        raise ValueError("Canonical manifest exceeds size limit")
    canonical = json.loads(raw)
    if (not isinstance(canonical, dict)
            or any(canonical.get(key) != lock.get(key) for key in
                   ("schemaVersion", "digestFormat", "sourceRepository", "version"))
            or not isinstance(canonical.get("version"), str)
            or not re.fullmatch(r"\d+\.\d+\.\d+", canonical["version"])):
        raise ValueError("Athena lock metadata does not match the pinned canonical manifest")
    files = canonical.get("files")
    if not isinstance(files, dict) or not files:
        raise ValueError("Canonical manifest has no policy files")
    expected = {}
    for source, digest in files.items():
        if source == "templates/AGENTS.repository.md":
            name = "AGENTS-adapter.md"
        elif POLICY_NAME.fullmatch(source):
            name = source
        else:
            raise ValueError(f"Unexpected canonical policy path: {source}")
        if not isinstance(digest, str) or not SHA256.fullmatch(digest):
            raise ValueError(f"Invalid canonical digest: {source}")
        expected[f".agents/athena/{name}"] = digest
    if lock.get("files") != expected:
        raise ValueError("Local policy lock does not match the complete canonical file set")
    for path, expected_sha in expected.items():
        file = ROOT / path
        if any(p.is_symlink() for p in (file, *file.parents) if ROOT in p.parents):
            raise ValueError(f"Linked policy snapshot: {path}")
        text = file.read_text(encoding="utf-8")
        if hashlib.sha256(text.encode("utf-8")).hexdigest() != expected_sha:
            raise ValueError(f"Policy snapshot digest mismatch: {path}")
    if ((ROOT / "CLAUDE.md").read_text(encoding="utf-8") != "@AGENTS.md\n"
            or not (ROOT / ".agents/skills/modhunter-profile-lifecycle/SKILL.md").is_file()):
        raise ValueError("Modhunter host binding or local skill missing")

def check(original_router: Path, fetch=load_upstream) -> None:
    payload = original_router.read_bytes()
    if hashlib.sha256(payload).hexdigest() != ORIGINAL_SHA256:
        raise ValueError("Historical router does not match its reviewed source hash")
    live = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    # Whole nonblank original lines must remain intact and in order. Unrelated
    # product files may evolve; the historical job independently verifies them.
    it = iter(live.splitlines())
    for idx, expected in enumerate(payload.decode("utf-8").splitlines(), start=1):
        if expected.strip() and not any(line == expected for line in it):
            raise ValueError(f"Original owner routing changed or removed at line {idx}")
    for suffix in REQUIRED_CURRENT_ROUTES:
        required = "https://github.com/Herbertofury/Athena/blob/main/" + suffix
        if live.count(required) != 1:
            raise ValueError(f"Missing or ambiguous live route: {suffix}")
    check_live_pin(fetch)
    print("Current router preserves original ownership, pinned guidance and current links.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original_router", type=Path)
    try:
        check(parser.parse_args().original_router)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
