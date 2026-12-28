# Build from source

Use an environment with Python 3.13, setuptools 77 or newer and conda-package-handling 2.6 or newer. The build reads only the files in this checkout. From the repository root, run

```sh
python -B conda/build.py
```

The build validates the palette data, stages only the Python module and its metadata, and checks each file after extracting the archive. The resulting noarch Python package is in `dist/`. Its runtime dependencies are Python, NumPy and Matplotlib. Install from a channel for automatic dependency resolution. Installing a local archive directly requires those dependencies in the target environment first.

## Check an installation

From outside the source directory, run

```sh
python -I -c "import plumaplot as pp; print(pp.__version__, len(pp.available()), pp.cmap('FP080', 7).N)"
```

The last two values should be 150 and 7. From the source directory, run the complete tests and scientific checks with

```sh
python -B -m unittest discover -s tests -v
python -B benchmarks/study.py
```
