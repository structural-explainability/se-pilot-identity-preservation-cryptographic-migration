# References

> Research foundations, cryptographic standards,
> operational guidance and discovery technologies.

## Purpose

This page identifies resources informing the investigation
of identity preservation across cryptographic migrations.

It is a living research bibliography.

Inclusion does not indicate that a resource has been
fully reviewed, adopted as a scientific commitment
or experimentally validated.

Each finalized freeze records the exact sources,
versions and artifacts applicable to its experiments.

## Structural Explainability

### Structural Explainability Research Organization

- [Structural Explainability](https://github.com/structural-explainability)

Research organization investigating explicit structural
conditions supporting interpretation, explanation
and justified judgments.

### SE-210 Operational Identity

- [SE-210 Operational Identity](https://arxiv.org/abs/2607.20729)
- [Executable Verification of Operational Identity](https://github.com/structural-explainability/se-verification-operational-identity)

Provides the theoretical motivation for investigating
identity relative to explicitly declared criteria.

The cryptographic migration pilot does not assume
that every operational security obligation defines
an SE-210 identity relation.

### Earlier Empirical Pilot

- [SE Pilot: Identity Preservation in Software Supply Chains](https://github.com/structural-explainability/se-pilot-identity-preservation-supply-chain-software)

Investigates identity-bearing information across
software supply-chain representation transformations.

Provides methodological experience in preservation
commitments, engineering validation, held-out evaluation,
evidence policies and research freezes.

### Research Software

- [IdentityOps](https://github.com/structural-explainability/se-identity-ops)

Research software relevant to explicit identity operations
and potential future evaluator comparisons.

IdentityOps is not initially a required dependency
of this pilot.

## Post-Quantum Cryptography

### NIST Post-Quantum Cryptography Project

- [Post-Quantum Cryptography](https://csrc.nist.gov/Projects/Post-Quantum-Cryptography)
- [PQC Publications](https://csrc.nist.gov/Projects/post-quantum-cryptography/publications)

Provides standards development history,
algorithm selection information and related publications.

### Finalized Algorithm Standards

NIST published its first three principal post-quantum
cryptographic standards on 2024-08-13.

| Standard | Mechanism | Purpose            |
| -------- | --------- | ------------------ |
| FIPS 203 | ML-KEM    | Key establishment  |
| FIPS 204 | ML-DSA    | Digital signatures |
| FIPS 205 | SLH-DSA   | Digital signatures |

Primary references:

- [FIPS 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard](https://doi.org/10.6028/NIST.FIPS.203)
- [FIPS 204: Module-Lattice-Based Digital Signature Standard](https://doi.org/10.6028/NIST.FIPS.204)
- [FIPS 205: Stateless Hash-Based Digital Signature Standard](https://doi.org/10.6028/NIST.FIPS.205)

These standards provide reference mechanisms
for constructing migration histories.

The research investigates preservation judgments,
not the mathematical security of these mechanisms.

### Additional Algorithm Standardization

- [NIST IR 8545: Status Report on the Fourth Round of the NIST Post-Quantum Cryptography Standardization Process](https://csrc.nist.gov/pubs/ir/8545/final)

Published 2025-03-11.

Records NIST's selection of HQC for additional
key-encapsulation mechanism standardization.

Provides context for continued evolution of
the post-quantum cryptographic portfolio.

Selection for standardization is distinct from
publication of a finalized standard.

## Cryptographic Migration and Crypto-Agility

### NIST Transition Guidance

- [NIST IR 8547: Transition to Post-Quantum Cryptography Standards](https://csrc.nist.gov/pubs/ir/8547/final)

Final publication dated 2026-10-27.

Identifies transition requirements for
quantum-vulnerable cryptographic mechanisms
and their quantum-resistant replacements.

Relevant to defining versioned migration policies
for experimental evaluation.

### NIST NCCoE Migration Project

- [Migration to Post-Quantum Cryptography](https://www.nccoe.nist.gov/applied-cryptography/migration-to-pqc)
- [Frequently Asked Questions about Post-Quantum Cryptography](https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/)

Provides operational context for cryptographic
discovery, inventory, risk assessment, migration
planning and interoperability.

Particularly relevant to understanding the decisions
made by consumers of cryptographic evidence.

### Crypto-Agility

- [NIST CSWP 39upd1: Considerations for Achieving Crypto Agility: Strategies and Practices](https://doi.org/10.6028/NIST.CSWP.39-upd1)

Updated publication dated 2026-06-29.

Discusses approaches to replacing cryptographic
mechanisms while maintaining security and operations.

Provides context for identity preservation across
successive migrations rather than a single
post-quantum transition.

## Cryptographic Discovery and Inventory

### IETF Cryptographic Asset Discovery and Inventory

- [Cryptographic Asset Discovery and Inventory](https://datatracker.ietf.org/doc/draft-liu-cadi/)
- [Revision 03, November 2026](https://datatracker.ietf.org/doc/html/draft-liu-cadi-03)

Status: Internet-Draft, not a finalized Internet standard.

Describes cryptographic asset discovery, inventory
management, acquisition methods and related gaps.

Relevant to investigating how different discovery
paths affect available evidence.

This resource should be reviewed for existing approaches
to correlation and continuity before asserting
a research gap.

## Cryptography Bill of Materials

### CycloneDX

- [CycloneDX Specification Overview](https://cyclonedx.org/specification/overview/)
- [Cryptography Bill of Materials](https://cyclonedx.org/capabilities/cbom/)
- [CycloneDX v1.7 JSON Reference](https://cyclonedx.org/docs/1.7/json/)

CycloneDX provides structured representations
for cryptographic assets and their relationships.

Relevant specification elements include:

- Cryptographic properties and asset types.
- Evidence, acquisition techniques and occurrences.
- Declarations, claims and supporting evidence.

The investigation distinguishes identification
of a cryptographic asset from correspondence
between cryptographic uses across histories.

The presence of a schema element does not establish
that an actual generator populates it sufficiently
for a particular operational judgment.

### ECMA-424

- [ECMA-424: CycloneDX Bill of Materials Specification](https://ecma-tc54.github.io/ECMA-424/)

Formal specification of CycloneDX.

Provides a reference for representation semantics,
schema interpretation and conformance.

### CycloneDX Evidence and Attestations

- [Evidence Management](https://cyclonedx.org/use-cases/evidence-management/)
- [Attestations](https://cyclonedx.org/use-cases/attestations/)

Describes approaches to representing supporting
evidence and attested claims.

Relevant to separating observations from assertions,
evaluations and assurance judgments.

## CBOM Profiles and Consumer Requirements

### PKI Consortium

- [CBOM Profiles Working Group](https://pkic.github.io/cbom/)
- [CBOM Profiles Methodology](https://pkic.github.io/cbom/methodology/)
- [CBOM Use Cases](https://pkic.github.io/cbom/use-cases/)

The developing CBOM profiles work addresses information
requirements for different cryptographic inventory
consumers and operational decisions.

Particularly relevant topics include:

- Evidence quality, coverage and provenance.
- Cryptographic asset relationships and interfaces.
- Policy evaluation and limits of conformance judgments.

These resources represent developing work.
Their status and applicability should be established
before adoption within a formal experiment.

### Tooling Registry

- [CBOM Tooling Registry](https://pkic.github.io/cbom/tooling/)

Catalog of tools that generate, consume,
validate or analyze CBOM representations.

Provides a starting point for identifying
candidate instruments for empirical discovery.

Registry inclusion does not establish experimentally
demonstrated discovery coverage.

### Research and Reference Collection

- [PKI Consortium CBOM References](https://pkic.github.io/cbom/references/)

Additional resources related to cryptographic inventory,
discovery, migration and CBOM profiles.

Useful for extending the literature review
without restricting it to a single tool or standard.

## Research Questions for Source Review

The literature review investigates existing approaches
before making claims of novelty.

For each relevant source, consider:

### Identity

- What is the identified entity?
- What attributes determine its identity?
- What changes are permitted without loss of identity?

### Evidence

- How is evidence acquired?
- What is the scope of the observation?
- What limitations and trust assumptions apply?

### Correspondence

- How are observations related across system versions?
- What evidence establishes or refutes continuity?
- How are unresolved correspondences represented?

### Operational Decisions

- Who consumes the evidence?
- What judgments are required?
- What are the consequences of incorrect judgments?

### Reproducibility

- Which instrument and data versions are used?
- Can the observations and evaluations be reproduced?
- Are limitations and unsuccessful executions preserved?

## Experimental Source Records

References used normatively by an experiment
will be recorded within its finalized freeze.

Source records should identify, as applicable:

- Exact publication, specification or software version.
- Persistent identifier or acquisition location.
- Artifact checksum and acquisition provenance.

The living bibliography may evolve.

It does not replace the source records
preserved within an experimental commitment.

## Related Resources

- [Study Overview](index.md)
- [Lessons from the SBOM Pilot](lessons-from-sbom.md)
- [Research Roadmap](research-roadmap.md)
