# SE Pilot: Identity Preservation in Cryptographic Migration

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24844171.svg)](https://doi.org/10.5281/zenodo.24844171)
[![Docs Site](https://img.shields.io/badge/docs-site-blue?logo=github)](https://structural-explainability.github.io/se-pilot-identity-preservation-cryptographic-migration/)
[![Repo](https://img.shields.io/badge/repo-GitHub-black?logo=github)](https://github.com/structural-explainability/se-pilot-identity-preservation-cryptographic-migration)
[![Python 3.15](https://img.shields.io/badge/python-3.15%2B-blue?logo=python)](./pyproject.toml)
[![License](https://img.shields.io/badge/license-MIT-yellow.svg)](./LICENSE)

[![CI](https://github.com/structural-explainability/se-pilot-identity-preservation-cryptographic-migration/actions/workflows/ci-python-zensical.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-pilot-identity-preservation-cryptographic-migration/actions/workflows/ci-python-zensical.yml)
[![Docs Deploy](https://github.com/structural-explainability/se-pilot-identity-preservation-cryptographic-migration/actions/workflows/deploy-zensical.yml/badge.svg?branch=main)](https://github.com/structural-explainability/se-pilot-identity-preservation-cryptographic-migration/actions/workflows/deploy-zensical.yml)

> A feasibility pilot investigating the evidence required to establish
> identity preservation across cryptographic migrations.

## Vision

Enable justified, transparent and reproducible judgments about
what is preserved when cryptographic systems change.

Organizations must replace cryptographic mechanisms as security
requirements, algorithms, implementations and operational environments
evolve.

A successful migration requires more than the introduction of a
recommended cryptographic algorithm. It also requires preservation
of the applicable security obligations.

Cryptographic inventories provide evidence about cryptographic assets
and their use. Whether that evidence is sufficient to establish
preservation across a migration is an empirical research question.

## Purpose

This repository investigates whether preservation of a cryptographic
use can be established from available evidence when its algorithm,
implementation, location or representation changes.

The research separates:

- Observations and their acquisition methods.
- Criteria, evidence requirements and trust policies.
- Correspondence judgments and independent ground truth.

The initial domain is cryptographic migration, including migration
to post-quantum cryptography.

The research is not restricted to a particular cryptographic algorithm,
inventory standard or discovery tool.

## Research Question

> What evidence is necessary and sufficient to establish that a
> cryptographic use has been preserved across intentional change,
> under a declared identity criterion and stated trust assumptions?

This question covers the whole research program.
The first experiment investigates two claims within it:
whether the original security obligation is still fulfilled after
the change, and whether the original use still fulfills it.
Whether the original use still exists, considered by itself,
is not investigated in the first experiment.

Supporting questions include:

- What distinctions do cryptographic discovery tools preserve?
- Which correspondence judgments cannot be established from
  available observations?
- What additional evidence supports justified correspondence judgments?
- How do evidence quality, coverage and trust affect those judgments?
- What are the operational consequences of incorrect or
  unestablished correspondence?

## Research Approach

The study progresses from controlled experiments to empirical
investigation using existing cryptographic discovery tools.

Engineering validation is distinguished from scientific evaluation.

Identity criteria, experimental inputs, evidence policies,
predictions and scoring procedures are established before formal
execution.

The evaluator receives only the evidence permitted by the
experimental protocol. Ground truth is reserved for independent
scoring.

An unestablished correspondence is not treated as a refuted
correspondence.

Successful discovery of a cryptographic asset is not, by itself,
evidence of preservation of its security obligation.

## Proposed Research Roadmap

The following progression is prospective.
Freeze boundaries and experimental commitments are established
individually as the research develops.

| Freeze | Research focus                                           |
| ------ | -------------------------------------------------------- |
| 01     | Controlled histories and limits of identifiability       |
| 02     | Empirical cryptographic discovery and generator evidence |
| 03     | Evidence augmentation, reliability and trust             |
| 04     | Generalization and operational consequences              |

## Current Status

Research design and infrastructure preparation.

The design of the initial experiment is approved
but not yet frozen or implemented.
It investigates three constructed migration histories
with identical mechanism and location observations
but different ground truth.
Two histories are from the original proposal,
and the third was added during refinement.

No research freeze has been established.
No formal experimental results are claimed.

The record integrity checker is implemented and passes its
engineering validation suite.
The preservation contract remains a draft.
This repository holds the current version, 0.2.0,
and does not yet have the trusted workflow it requires.
The [Research Roadmap](docs/en/research-roadmap.md#current-status)
lists the outstanding infrastructure work.

## Role in Structural Explainability

This pilot is motivated by the SE-210 Operational Identity framework:

- [Paper: SE-210 Operational Identity](https://arxiv.org/abs/2607.20729)
- [Repo: Executable verification of the finite mathematical core of SE-210](https://github.com/structural-explainability/se-verification-operational-identity)

The study builds on methodological experience from the
[SE Pilot: Identity Preservation in Software Supply Chains](https://github.com/structural-explainability/se-pilot-identity-preservation-supply-chain-software).

The earlier pilot investigates preservation across transformations
of software supply-chain representations.

This pilot investigates preservation across intentional changes
to cryptographic uses and their implementations.

The pilot does not assume that every cryptographic security
obligation defines an SE-210 identity relation.

Empirical investigation precedes claims that SE-210 or other
Structural Explainability machinery provides additional structural
or operational value.

## Scientific Record Preservation

Finalized commitments and observations are immutable.
Interpretations may be revised, and each recorded revision
identifies what it supersedes. The scientific record grows
by addition, never by silent replacement.

Each freeze is an independently executable experimental commitment
with its own instrument, dependencies, inputs and predictions.

Formal runs are registered before execution.
Each registration receives a recorded terminal disposition.

Finalized results are preserved, including failed and aborted runs.

See the proposed Scientific Record Preservation contract in
`contracts/RECORD_PRESERVATION.md`.

## Proposed Repository Structure

```text
contracts/
docs/
freezes/
    freeze-01/
        contracts/
        experiments/
        fixtures/
        policies/
        src/
        tests/
        .python-version
        pyproject.toml
        uv.lock
        README.md
        RUN.md
        SHA256SUMS
registrations/
    freeze-01/
results/
    freeze-01/
interpretations/
```

Each freeze is a self-contained research project.

Experimental results accumulate outside the freeze directory.
Recorded interpretations are append-only.

The integrity verification infrastructure is maintained independently
of the frozen scientific instruments, in
[se-scientific-record-kit](https://github.com/structural-explainability/se-scientific-record-kit).

## Development

This repository uses `uv` for Python project and dependency management.

Each freeze maintains its own Python version, dependency
specification and lockfile.

Dependencies may be updated during preparation of a new freeze.

After finalization, the freeze's dependency resolution and
scientific artifacts remain unchanged.

Reproduction uses the recorded dependency resolution rather
than resolving current package versions.

Software releases, research freezes and formal experimental
runs are distinct lifecycle events.

## Changelog

[Changelog](./CHANGELOG.md)

## Citation

[CITATION.cff](./CITATION.cff).

## License

[MIT](./LICENSE)

## Repository Manifest

[SE_MANIFEST.toml](./SE_MANIFEST.toml) - repository's role, scope, and dependencies
