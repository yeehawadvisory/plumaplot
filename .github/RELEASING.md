# Package releases

Pull requests and changes to main run [Package checks](https://github.com/yeehawadvisory/plumaplot/actions/workflows/verify.yml). CI builds the wheel from the source distribution, checks the Conda package against the same files, reproduces the benchmarks and tests the distributions on Linux, macOS and Windows.

[Release PlumaPlot](https://github.com/yeehawadvisory/plumaplot/actions/workflows/release.yml) runs on request from `main`. Enter the stable version without a leading `v`. The version must match the checkout.

## Release order

1. Confirm that Package checks passed on the release commit. Test the wheel on Python 3.9 with NumPy 1.23 and Matplotlib 3.7. Run the README plot and execute each notebook in a fresh kernel with the wheel installed.
2. **Keep `main` on the release commit until both registries and verification finish.** Select `github`, check the commit and file hashes, then approve the GitHub release. Open the versioned chart and notebook links from the package description.
3. Select `registries` to check the published files and request separate approvals for Anaconda and PyPI. Each registry can also run independently. Check both published file lists and hashes, then test clean installs from each registry.
4. Select `verify` to test the GitHub release files without publishing. For 1.0.0 and later releases, the tag must point to the exact commit running the workflow. After `main` moves, verify archived files locally against the release’s `SHA256SUMS.txt`.

When a release changes colors shared with [Pluma](https://github.com/yeehawadvisory/pluma), update the [guide](https://yeehawadvisory.com/plumaplot/) after the package is available. Compare the deployed colors and accent for every shared catalog ID with the installed package. Update the Pluma repository’s examples and matching version only after that comparison passes.

## Publication controls

Keep the GitHub environments `github-release`, `anaconda` and `pypi` restricted to main with a required reviewer and administrative bypass disabled. Use an environment-scoped `ANACONDA_ORG_TOKEN` on Anaconda.org and a PyPI Trusted Publisher bound to `release.yml` and the `pypi` environment. A matching existing file is left intact. A conflicting checksum stops publication.

The original v0.6.0 tag and checksum file are pinned. The workflow cannot replace that release. A 1.0.0 checkout also rejects a 0.6.0 verification or registry request because the versions differ.
