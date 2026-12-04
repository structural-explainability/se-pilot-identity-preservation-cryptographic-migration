# Changelog

<!-- markdownlint-disable MD024 -->

All notable changes to this project will be documented in this file.

The format is based on **[Keep a Changelog](https://keepachangelog.com/en/1.1.0/)**
and this project adheres to **[Semantic Versioning](https://semver.org/spec/v2.0.0.html)**.

---

## [Unreleased]

---

## [0.1.0] - 2026-12-04

### Added

- Initial research vision, purpose and scope.
- Initial Structural Explainability repository declaration.
- Citation metadata and MIT license.
- Proposed research roadmap for investigating identity preservation
  across cryptographic migrations.
- Proposed freeze-centric repository organization separating
  experimental commitments, run registrations, execution records,
  interpretations and living documentation.

---

## Notes on Versioning and Releases

- We use **SemVer**:
  - **MAJOR** - breaking changes
  - **MINOR** - backward-compatible features
  - **PATCH** - fixes, documentation, tests, tooling
- Versions are driven by git tags.
- Tag `vX.Y.Z` to release.

### Research Lifecycle

Software releases and research freezes are separate lifecycle events.

- A software release does not automatically establish a research freeze.
- A research freeze establishes an immutable experimental commitment.
- Each formal run is registered and recorded separately.

A finalized freeze is not modified when software dependencies,
experimental instruments or research commitments change.

A successor freeze preserves the new experimental commitment
without replacing the earlier record.

The governing procedure is specified in
[contracts/RECORD_PRESERVATION.md](./contracts/RECORD_PRESERVATION.md).

## Release Procedure (Required)

Follow these steps exactly when creating a new release.

### One-Time GitHub Repo Creation (SHA-265)

Init GitHub pilot repo using SHA-256 (rather than default SHA-1)
and verify:

```pwsh
git init --object-format=sha256 --initial-branch=main

git rev-parse --show-object-format
```

### One-Time Zenodo Authorization

1. Sign in to [Zenodo](https://zenodo.org/), e.g., with GitHub.
2. Open your profile menu in the upper-right.
3. Select GitHub (under "My Account").
4. Click Sync now.
5. Find structural-explainability/ this repo.
6. Turn on the repository toggle/slider.
7. Refresh the page and confirm it appears as enabled.
8. Zenodo will ingest future GitHub Releases from this repo.

### Task 1. Update release metadata (manual edits)

1.1. `CITATION.cff` - update `version` and `date-released`
1.2. `CHANGELOG.md` - add section, move unreleased entries, update links
1.3. `pyproject.toml` - update build system `fallback-version`

Do not modify finalized scientific records as part of release preparation.

### Task 2. Set Up and Validate

```shell
uvx se-manifest-schema validate-manifest --strict
uvx cffconvert --validate
```

```shell
.\sit.ps1
uvx gha-tools autoupdate --pin=all --write .github/workflows
uvx zizmor@latest .github/ --fix
```

### Task 3. Git Add-Commit-Push, Then Tag

```shell
git add -A
git commit -m "Prep X.Y.Z"
git push -u origin main
```

Verify actions run on GitHub. After success:

```shell
git tag vX.Y.Z -m "X.Y.Z"
git push origin vX.Y.Z
```

### Task 4. Verify the Release and Zenodo archive

The release-on-tag workflow publishes a GitHub Release
for MAJOR and MINOR tags only (vX.Y.0).
PATCH tags (vX.Y.Z, Z > 0) stay as tags.

To verify:

```shell
gh release view vX.Y.Z  # confirm Release exists with notes + artifacts
gh run list --workflow=release-pypi.yml   # confirm the workflow succeeded
```

If Zenodo archiving is enabled, confirm that the release has a
version-specific DOI and is linked to the repository's concept DOI.
Record the DOI in CITATION.cff only when it has been assigned and verified.

```shell
uvx --from se-manifest-schema se-manifest check-version --require-tag
```

Confirms CITATION.cff version matches the pushed git tag.
Run this after `git push origin vX.Y.Z`; it will fail before that point.

## Only As Needed (delete a tag)

```shell
git tag -d vX.Y.Z
git push origin :refs/tags/vX.Y.Z
```

## Links

[Unreleased]: https://github.com/structural-explainability/se-pilot-identity-preservation-cryptographic-migration/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/structural-explainability/se-pilot-identity-preservation-cryptographic-migration/releases/tag/v0.1.0

<!-- markdownlint-enable MD024 -->
