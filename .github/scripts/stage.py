"""Build packages, or verify a release without repacking its published files."""
from hashlib import sha256
from pathlib import Path
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
import zipfile

from conda_package_handling import api
from setuptools.build_meta import build_sdist

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / "dist"
REPO = "yeehawadvisory/plumaplot"
# This release predates CI. Freeze both the source and the signed-off manifest.
ORIGINAL = "6ded51c6985fc0aadb1a25858566589cb0aa246d"
ORIGINAL_SUMS = "2797be871ded0e379904dceba43398a382f489233bf135a20f352fd262419743"


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def fetch(url):
    with urllib.request.urlopen(url, timeout=60) as response:
        return response.read()


def existing(version, names):
    tag = "v" + version
    expected_commit = ORIGINAL if version == "0.6.0" else os.environ["GITHUB_SHA"]
    origin = f"https://api.github.com/repos/{REPO}"
    commit = json.loads(fetch(f"{origin}/commits/{tag}"))["sha"]
    if commit != expected_commit:
        raise ValueError("Release tag does not match the approved source")
    prefix = f"https://github.com/{REPO}/releases/download/{tag}/"
    manifest = fetch(prefix + "SHA256SUMS.txt")
    if version == "0.6.0" and sha256(manifest).hexdigest() != ORIGINAL_SUMS:
        raise ValueError("The 0.6.0 checksum file changed")
    for name in names:
        (DIST / name).write_bytes(fetch(prefix + name))
    return manifest


def main():
    os.chdir(ROOT)
    version = re.search(r'^__version__ = "([^"]+)"', (ROOT / "plumaplot/__init__.py").read_text(
        encoding="utf-8"), re.M)[1]
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Expected a stable release number")
    if os.getenv("EXPECTED_VERSION") and os.environ["EXPECTED_VERSION"] != version:
        raise ValueError("Requested version differs from the checkout")
    base = f"plumaplot-{version}"
    sdist = DIST / f"{base}.tar.gz"
    wheel = DIST / f"{base}-py3-none-any.whl"
    conda = DIST / f"{base}-py_0.conda"
    names = sorted([sdist.name, wheel.name, conda.name])
    DIST.mkdir(exist_ok=False)
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        manifest = None
        if os.getenv("FROM_RELEASE") == "true":
            manifest = existing(version, names)
        else:
            subprocess.run([sys.executable, "-B", "conda/build.py"], check=True)
            build_sdist(str(DIST))
        if manifest is not None and checksums(names) != manifest:
            raise ValueError("Release checksums differ")
        with tarfile.open(sdist) as archive:
            archive.extractall(tmp, filter="data")
        if manifest is None:
            subprocess.run([sys.executable, "-IB", "-c",
                            "from setuptools.build_meta import build_wheel; "
                            "import sys; build_wheel(sys.argv[1])", str(DIST)],
                           cwd=tmp / base, check=True)
        if sorted(f.name for f in DIST.iterdir()) != names:
            raise ValueError("Unexpected files in dist")
        with zipfile.ZipFile(wheel) as z:
            if z.testzip():
                raise ValueError("Invalid wheel")
            z.extractall(tmp / "wheel")
        api.extract(str(conda), dest_dir=str(tmp / "conda"))
        index = json.loads((tmp / "conda/info/index.json").read_bytes())
        if (index["name"], index["version"], index["subdir"]) != ("plumaplot", version, "noarch"):
            raise ValueError("Incorrect Conda metadata")
        expected = files(ROOT / "plumaplot")
        for path in [tmp / base, tmp / "wheel", tmp / "conda/site-packages"]:
            if files(path / "plumaplot") != expected:
                raise ValueError(f"Package source or data differ in {path.name}")
        for name in ["LICENSE", "NOTICE.md"]:
            for path in [tmp / base, tmp / "wheel" / f"{base}.dist-info/licenses",
                         tmp / "conda/info/licenses"]:
                if digest(path / name) != digest(ROOT / name):
                    raise ValueError(f"License mismatch for {name}")
        (DIST / "SHA256SUMS.txt").write_bytes(checksums(names))
        print(f"Verified {len(expected)} package files and licenses across three formats.")


def checksums(names):
    return "".join(f"{digest(DIST / n)}  {n}\n" for n in names).encode()


def files(path):
    return {p.relative_to(path): digest(p) for p in path.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts}


if __name__ == "__main__":
    main()
