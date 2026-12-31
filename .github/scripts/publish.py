"""Publish only the files tested in this run. Never replace an existing file."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen

REPO = "yeehawadvisory/plumaplot"
CHANNEL = "yeehawadvisory"
DIST = Path("dist")


def read(url, **kwargs):
    with urlopen(Request(url, **kwargs), timeout=45) as response:
        return response.read()


def json_or_none(url):
    try:
        return json.loads(read(url))
    except HTTPError as error:
        if error.code != 404:
            raise
        return None


def files(version):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Expected a stable version number")
    prefix = f"plumaplot-{version}"
    names = [f"{prefix}-py3-none-any.whl", f"{prefix}.tar.gz", f"{prefix}-py_0.conda"]
    checks = {n: sha256((DIST / n).read_bytes()).hexdigest() for n in names}
    manifest = "".join(f"{checks[n]}  {n}\n" for n in sorted(names)).encode()
    if (DIST / "SHA256SUMS.txt").read_bytes() != manifest or (
            sha256(manifest).hexdigest() != os.environ["CHECKSUM"]):
        raise ValueError("Distributions differ from the tested build")
    if sorted(p.name for p in DIST.iterdir()) != sorted([*names, "SHA256SUMS.txt"]):
        raise ValueError("Unexpected files in dist")
    return checks


def confirm(check):
    for attempt in range(12):
        if check():
            print("Registry checksums match the tested files.")
            return
        if attempt < 11:
            time.sleep(10)
    raise RuntimeError("Cannot confirm public checksums. Check registry status before retrying.")


def publish_conda(checks):
    name, = [n for n in checks if n.endswith(".conda")]
    channel = f"https://conda.anaconda.org/{CHANNEL}/noarch"

    def published():
        data = json.loads(read(channel + "/repodata.json"))
        item = data.get("packages.conda", {}).get(name)
        if not item:
            return False
        if item["sha256"] != checks[name] or sha256(read(channel + "/" + name)).hexdigest() != checks[name]:
            raise ValueError("Conflicting package on the channel")
        return True

    if not published():
        if not os.getenv("ANACONDA_API_TOKEN"):
            raise RuntimeError("Missing ANACONDA_ORG_TOKEN in the anaconda environment")
        subprocess.run([sys.executable, "-Im", "binstar_client.scripts.cli", "upload",
                        "--user", CHANNEL, "--no-progress", str(DIST / name)],
                       env={**os.environ, "ANACONDA_CLIENT_FORCE_STANDALONE": "1"}, check=True)
        confirm(published)


def publish_pypi(checks, version):
    targets = {n: h for n, h in checks.items() if n.endswith((".whl", ".tar.gz"))}

    def missing():
        entry = json_or_none(f"https://pypi.org/pypi/plumaplot/{version}/json")
        existing = {r["filename"]: r["digests"]["sha256"] for r in entry["urls"]} if entry else {}
        if any(targets.get(name) != digest for name, digest in existing.items()):
            raise ValueError("Conflicting PyPI distribution")
        return [str(DIST / n) for n in targets if n not in existing]

    paths = missing()
    if not paths:
        return
    # Exchange the GitHub job identity for a short-lived project token.
    identity = json.loads(read(os.environ["ACTIONS_ID_TOKEN_REQUEST_URL"] + "&audience=pypi",
                               headers={"Authorization": "Bearer " + os.environ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]}))
    token = json.loads(read("https://pypi.org/_/oidc/mint-token",
                            data=json.dumps({"token": identity["value"]}).encode(),
                            headers={"Content-Type": "application/json"}))["token"]
    print(f"::add-mask::{token}", flush=True)
    subprocess.run([sys.executable, "-Im", "twine", "upload", "--non-interactive", *paths],
                   env={**os.environ, "TWINE_USERNAME": "__token__", "TWINE_PASSWORD": token}, check=True)
    confirm(lambda: not missing())


def publish_github(checks, version):
    if version == "0.6.0":
        raise ValueError("v0.6.0 is already published on GitHub")
    tag = "v" + version
    url = f"https://api.github.com/repos/{REPO}"
    if json_or_none(f"{url}/git/ref/tags/{tag}") is not None:
        raise ValueError("Tag already exists")
    subprocess.run(["gh", "release", "create", tag, "--repo", REPO, "--title", f"PlumaPlot {version}",
                    "--target", os.environ["GITHUB_SHA"], "--generate-notes",
                    *map(str, sorted(DIST.iterdir()))], check=True)
    for name, digest in checks.items():
        if sha256(read(f"https://github.com/{REPO}/releases/download/{tag}/{name}")).hexdigest() != digest:
            raise ValueError("GitHub release asset mismatch")


if __name__ == "__main__":
    version = os.environ["VERSION"]
    checks = files(version)
    if os.environ["GITHUB_REPOSITORY"] != REPO or os.environ["GITHUB_REF"] != "refs/heads/main":
        raise ValueError("Releases require the upstream main branch")
    if sys.argv[1] == "anaconda":
        publish_conda(checks)
    elif sys.argv[1] == "pypi":
        publish_pypi(checks, version)
    elif sys.argv[1] == "github":
        publish_github(checks, version)
    else:
        raise ValueError("Unknown registry")
