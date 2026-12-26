# Changelog

<!-- markdownlint-disable MD024 -->

All notable changes to this project will be documented in this file.

The format is based on **[Keep a Changelog](https://keepachangelog.com/en/1.1.0/)**
and this project adheres to **[Semantic Versioning](https://semver.org/spec/v2.0.0.html)**.

---

## [Unreleased]

### Added

- Phase 0B record integrity checker, developed in `tools/record-integrity/`:
  SHA256SUMS generation and verification, tag and content agreement,
  registration-before-run, references, and trusted-base comparison.
- Disposable SHA-256 repository tests for the contract's Must Fail
  and Must Pass cases, each rejection asserting its reason code.
- E01 refinements in the research roadmap, design approved 2026-12-23:
  obligation fulfillment and fulfillment relationship persistence
  reported independently for the before-and-after states,
  use persistence defined and not investigated,
  declared criterion and continuity, History E,
  the continuity assumption and mapping evidence as separate conditions,
  claim-specific developer assertions,
  and justified conclusions distinguished from correct ones.
  The original E01 predictions and conditions are unchanged.
- E01 definition of a cryptographic use, declared experimental
  population, and basis of each judgment: whether the evidence alone
  is sufficient, which additional premise is required, and whether
  that premise is satisfied in the constructed history.
- Proposed E03 research question on successful, claim-specific
  and partial corroboration.
- E01 obligation elements and comparison rules, the information
  supplied to and withheld from the evaluator, declared coverage
  for each condition, and the conclusions that depend on
  population or coverage.
- Proposed E09 research question on relaxing population
  and coverage guarantees, accounting for population information
  obtainable through other evidence.

### Changed

- The record integrity checker and its tests moved to
  [se-scientific-record-kit](https://github.com/structural-explainability/se-scientific-record-kit),
  which now owns the checker and the canonical preservation contract.
  This repository no longer holds the checker or runs its tests.
- Preservation contract updated from draft 0.1.0 to draft 0.2.0,
  a byte-identical copy of the canonical contract in se-scientific-record-kit.
- Pre-freeze hit list in `contracts/TODO.md`.
- Program research objective distinguished from the claims
  investigated in E01, in the roadmap, Study Overview and README.
- Infrastructure status reports checker implementation, engineering
  validation, contract adoption, repository protections
  and lifecycle validation separately.

### Fixed

- README title and earlier-pilot link.
- `pyproject.toml` description, development status and fallback version.
- `.gitattributes` and `prek.toml` now protect `freezes/`,
  `registrations/`, `results/` and `interpretations/`
  (previously carried SBOM pilot paths).
- Roadmap heading and changelog typos; main ruleset is a branch ruleset.
- Draft E01 text no longer describes uniqueness as weaker than continuity;
  in general, neither implies the other.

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
- Draft Scientific Record Preservation contract.
- Research methodology lessons distilled from the earlier SBOM pilot.
- SHA-256 Git repository initialization.
- Repository rulesets protecting main and scientific finalization tags.
- Hybrid development and scientific finalization workflow.
- Initial Python package, CLI and smoke test.
- Automated CI checks and Zensical documentation infrastructure.
- Zenodo integration for independent archival preservation.

### Research Status

- Repository and research infrastructure established.
- Preservation contract implementation and validation pending.
- No finalized research freezes.
- No formal experimental results.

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

### One-Time GitHub Repo Creation (SHA-256)

Init GitHub pilot repo using SHA-256 (rather than default SHA-1)
and verify:

```pwsh
git init --object-format=sha256 --initial-branch=main

git rev-parse --show-object-format
```

### GitHub Repo Protect Main Ruleset

1. Open the GitHub repository.
2. Select Settings / Rules / Rulesets.
3. Select New ruleset / New branch ruleset.
4. Name it **Protect main**.
5. Set Enforcement status to Active.
6. On Branch targeting criteria, click
   **Add target/**, **Include default branch**.
7. Leave other defaults unchanged.
8. Click **Create** to create the ruleset.
9. Verify that the ruleset is active.

#### GitHub Repo Tag Ruleset: Protect Scientific Tags

1. Open the GitHub repository.
2. Select Settings / Rules / Rulesets.
3. Select New ruleset / New tag ruleset.
4. Name it **Protect scientific tags**.
5. Set Enforcement status to Active.
6. Configure the ruleset as follows.

| Setting            | Value              |
| ------------------ | ------------------ |
| Bypass list        | Empty              |
| Target tags        | Include by pattern |
| Tag pattern        | freeze-\*          |
| Restrict creations | Disabled           |
| Restrict updates   | Enabled            |
| Restrict deletions | Enabled            |
| Block force pushes | Enabled            |

1. Leave all other rules disabled.
2. Click **Create** to create the ruleset.
3. Verify that the ruleset is active.

The pattern protects all scientific finalization tags,
including:

- Freeze commitment tags: `freeze-NN-aNN`
- Run finalization tags: `freeze-NN-run-RUN_ID-aNN`
- Rejected finalization attempt tags.

New scientific tags may be created.

Published scientific tags MUST NOT be moved, deleted or reused.

Software release tags (`vX.Y.Z`) are not affected by this ruleset.

Verify the effectiveness of tag protection before
establishing the first research freeze.

See:

- [Scientific Record Preservation](./contracts/RECORD_PRESERVATION.md)
- [GitHub Available Rules for Rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)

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

uvx gha-tools@latest autoupdate --version-strategy=specific --pin=all --write .github/workflows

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
