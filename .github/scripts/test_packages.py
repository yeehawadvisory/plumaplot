"""Test the exact archives in an isolated environment, outside the source tree."""
from hashlib import sha256
from pathlib import Path
import os
import subprocess
import sys
import tempfile
import zipfile

root = Path(__file__).resolve().parents[2]
dist = root / "dist"
manifest = (dist / "SHA256SUMS.txt").read_bytes()
if sha256(manifest).hexdigest() != os.environ["CHECKSUM"]:
    raise SystemExit("Unexpected checksum file")
for entry in manifest.decode().splitlines():
    expected, name = entry.split()
    if sha256((dist / name).read_bytes()).hexdigest() != expected:
        raise SystemExit(f"Checksum mismatch for {name}")


def test(cwd, prefix, isolated):
    flags = ["-I"] if isolated else []
    python = [sys.executable, "-B", *flags]
    probe = ("import pathlib, sys, plumaplot as p; print(p.__version__, p.__file__); "
             "assert pathlib.Path(p.__file__).resolve().is_relative_to(pathlib.Path(sys.argv[1]).resolve()); "
             "assert p.__version__ == sys.argv[2]")
    subprocess.run([*python, "-c", probe, str(prefix), version], cwd=cwd, check=True)
    subprocess.run([*python, "-m", "unittest", "discover", "-s", str(root / "tests")],
                   cwd=cwd, check=True)


wheel, = dist.glob("*.whl")
conda, = dist.glob("*.conda")
version = wheel.name.split("-")[1]
with tempfile.TemporaryDirectory() as td:
    work = Path(td)
    with zipfile.ZipFile(wheel) as archive:
        archive.extractall(work / "wheel")
    test(work / "wheel", work / "wheel", False)
    subprocess.run(["micromamba", "install", "-y", "--offline", "--no-deps", "-p",
                    sys.prefix, str(conda)], cwd=work, check=True)
    test(work, sys.prefix, True)
