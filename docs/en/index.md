# Identity Preservation in Cryptographic Migration

> Establish what is preserved when cryptographic systems change.

## Vision

Enable justified, transparent and reproducible judgments about
identity preservation across intentional technological change.

Cryptographic mechanisms change as algorithms, security requirements,
implementations and operational environments evolve.

Organizations undertaking these changes must determine not only
whether new mechanisms have been introduced, but whether existing
security obligations continue to be fulfilled.

Cryptographic inventories provide evidence for these judgments.
The sufficiency of that evidence is an empirical research question.

## Motivation

Migration to post-quantum cryptography provides a timely setting
for investigating identity preservation.

Organizations must discover existing cryptographic uses,
assess their exposure, plan replacements and verify migration outcomes.

Cryptography Bill of Materials (CBOM) representations provide
structured information about cryptographic assets and relationships.

However, identifying a cryptographic asset is distinct from
establishing that a particular cryptographic use has been preserved
across a migration.

This distinction motivates the pilot.

## Research Question

> What evidence is necessary and sufficient to establish that a
> cryptographic use has been preserved across intentional change,
> under a declared identity criterion and stated trust assumptions?

The investigation distinguishes:

- What actually happened.
- What the available evidence reveals.
- What judgments that evidence supports.

## Initial Identity Criterion

The initial investigation considers preservation of a security
obligation independently of its cryptographic implementation.

An experimental security obligation is characterized by:

- Protected artifact class.
- Security purpose.
- Verifier role.

Changes to algorithms and implementation locations do not,
by themselves, establish or refute preservation.

This criterion is proposed for the initial controlled experiments.
It is not intended as a universal definition of cryptographic identity.

Subsequent experiments may investigate alternative criteria,
including changes to the verifier and the protected artifact.

## Evidence and Judgment

Different discovery methods provide different kinds of evidence.

| Evidence source     | Potential observation                              |
| ------------------- | -------------------------------------------------- |
| Dependency analysis | Available cryptographic capabilities               |
| Source analysis     | References to cryptographic mechanisms             |
| Binary analysis     | Cryptographic material present in an artifact      |
| Runtime analysis    | Cryptographic operations observed during execution |
| Attestation         | An asserted cryptographic use or obligation        |

The scope, quality, coverage and reliability of an observation
limit the judgments it can support.

The research separates observations, evidence policies,
correspondence judgments and independent ground truth.

An assertion is not necessarily established fact.
An unobserved use is not necessarily absent.
An unestablished correspondence is not necessarily refuted.

## Research Approach

The study begins with constructed histories whose ground truth
is known independently of the evaluator.

These histories support investigation of the information
required to establish or refute correspondence.

Subsequent research examines evidence produced by existing
cryptographic discovery tools and evaluates the effects of
additional evidence, alternative trust policies and incomplete
coverage.

The mathematical limitations of an evidence model are
distinguished from empirical findings about actual tools.

## Role in Structural Explainability

This pilot investigates operational identity in a practical
cybersecurity setting.

It is motivated by SE-210 Operational Identity and builds on
experience from the earlier software supply-chain
identity-preservation pilot.

The earlier pilot investigates preservation across
representations.

This pilot investigates preservation across intentional changes
to underlying mechanisms and their representations.

Both investigate the relationship between declared identity
criteria, available evidence and justified judgments.

The pilot does not assume that a particular Structural
Explainability formalism is necessary or sufficient for
the proposed investigation.

## Scientific Record

The research is organized as a series of independently
executable experimental freezes.

Each freeze preserves its own scientific commitments,
instrument, inputs, dependencies and predictions.

Formal executions and recorded interpretations accumulate
without replacing earlier records.

The proposed governing contract is available in the repository:

[Scientific Record Preservation](https://github.com/structural-explainability/se-pilot-identity-preservation-cryptographic-migration/blob/main/contracts/RECORD_PRESERVATION.md)

## Study Status

Research design and infrastructure preparation.

The initial experimental commitment is under development.

No research freeze has been established.
No formal experimental findings are claimed.

## Explore the Research

- [Lessons from the SBOM Pilot](lessons-from-sbom.md)
- [Research Roadmap](research-roadmap.md)
- [References](references.md)
