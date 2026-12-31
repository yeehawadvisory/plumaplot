"""Build a noarch Python Conda artifact from the package in this checkout."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import os
import shutil

from conda_package_handling import api
from setuptools.build_meta import build_wheel

ROOT = Path(__file__).resolve().parents[1]
FILES = ("__init__.py", "_names.py", "_preview.py", "_recommend.py", "py.typed",
         "colors.json", "balanced.json", "names.json", "catalog.json", "ranges.json", "seven.csv")
URL = "https://github.com/yeehawadvisory/plumaplot"


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def build():
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    os.environ.setdefault("SOURCE_DATE_EPOCH", "1798588800")
    with TemporaryDirectory() as folder:
        stage = Path(folder)
        package = stage / "plumaplot"
        package.mkdir()
        for name in FILES:
            shutil.copyfile(ROOT / "plumaplot" / name, package / name)
        metadata = json.loads((package / "catalog.json").read_text(encoding="utf-8"))
        for name, expected in metadata["sha256"].items():
            if digest(package / name) != expected:
                raise ValueError(f"Catalog checksum mismatch for {name}")
        for name in ("LICENSE", "NOTICE.md", "pyproject.toml", "PYPI.md"):
            shutil.copyfile(ROOT / name, stage / name)
        previous = Path.cwd()
        try:
            os.chdir(stage)
            wheel = stage / build_wheel(str(stage))
        finally:
            os.chdir(previous)
        version = wheel.name.split("-")[1]
        tree = stage / "tree"
        site = tree / "site-packages"
        info = tree / "info"
        (info / "licenses").mkdir(parents=True)
        with ZipFile(wheel) as z:
            data = {n for n in z.namelist() if not n.startswith(f"plumaplot-{version}.dist-info/")}
            if z.testzip() or data != {"plumaplot/" + f for f in FILES}:
                raise ValueError("Unexpected Python archive layout")
            z.extractall(site)
        for name in ("LICENSE", "NOTICE.md"):
            shutil.copyfile(stage / name, info / "licenses" / name)

        def write(name, data):
            (info / name).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")

        paths = [
            {"_path": p.relative_to(tree).as_posix(), "path_type": "hardlink",
             "sha256": digest(p), "size_in_bytes": p.stat().st_size}
            for p in sorted(site.rglob("*")) if p.is_file()
        ]
        license_id = "MIT AND CC-BY-4.0 AND CC-BY-3.0"
        write("index.json", {
            "name": "plumaplot", "version": version, "build_number": 0, "build": "py_0",
            "subdir": "noarch", "noarch": "python", "license": license_id,
            "depends": ["python >=3.9", "matplotlib-base >=3.7", "numpy >=1.23"],
            "timestamp": int(os.environ["SOURCE_DATE_EPOCH"]) * 1000,
        })
        write("about.json", {
            "summary": "150 bird-inspired sequential color palettes for Matplotlib",
            "description": "Created by Federico Rubiano and published by Yeehaw Advisory LLC. "
                           "Choose an FP identifier or bird name for a continuous gradient or "
                           "5, 7 or 33 bands. Compare the scales against Viridis, Inferno and Cividis.",
            "home": URL, "dev_url": URL, "doc_url": URL + "#readme", "license": license_id,
            "author": "Federico Rubiano", "maintainer": "Yeehaw Advisory LLC",
        })
        write("link.json", {"noarch": {"type": "python"}, "package_metadata_version": 1})
        write("paths.json", {"paths_version": 1, "paths": paths})
        (info / "files").write_text("".join(p["_path"] + "\n" for p in paths), encoding="utf-8")
        filename = f"plumaplot-{version}-py_0.conda"
        entries = sorted(p.relative_to(tree).as_posix() for p in tree.rglob("*") if p.is_file())
        api.create(str(tree), entries, filename, out_folder=str(stage))
        checked = stage / "checked"
        api.extract(str(stage / filename), dest_dir=str(checked))
        for name in entries:
            if digest(checked / name) != digest(tree / name):
                raise ValueError(f"Archive validation failed for {name}")
        shutil.copyfile(stage / filename, out / filename)
        print(filename, digest(out / filename))


if __name__ == "__main__":
    build()
