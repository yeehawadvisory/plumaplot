# Package releases

Pull requests and changes to main run [Package checks](https://github.com/yeehawadvisory/plumaplot/actions/workflows/verify.yml). CI builds the wheel from the source distribution, checks the Conda package against the same files, reproduces the benchmarks and tests the distributions on Linux, macOS and Windows.

[Release PlumaPlot](https://github.com/yeehawadvisory/plumaplot/actions/workflows/release.yml) runs only on request from main. Enter the stable version without a leading `v`. Selecting `verify` tests existing GitHub release assets without publishing. For a new version, select `github` first. After checking the version, commit and hashes, approve the GitHub release. Then use `registries` to test those published assets and request separate approvals for Anaconda and PyPI. Each registry can also run independently.

Keep the GitHub environments `github-release`, `anaconda` and `pypi` restricted to main with a required reviewer and administrative bypass disabled. Use an environment-scoped `ANACONDA_ORG_TOKEN` on Anaconda.org and a PyPI Trusted Publisher bound to `release.yml` and the `pypi` environment. A matching existing file is left intact. A conflicting checksum stops publication.

The original v0.6.0 tag and checksum file are pinned. It can only be verified or distributed to the registries. The workflow cannot create a replacement GitHub release for that version.
