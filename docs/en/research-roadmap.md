# Research Roadmap

> Progress from controlled evidence models to operationally relevant
> empirical evaluation.

## Research- Objective

Investigate the evidence required to establish preservation
of cryptographic uses across intentional change.

The research distinguishes the mathematical limitations
of an evidence model from empirical limitations of
cryptographic discovery tools.

The roadmap is prospective and may evolve as evidence
and scientific understanding develop.

Formal experimental commitments reside within individual
finalized freeze directories.

## Research Progression

| Phase | Focus |
| --- | --- |
| 0 | Research infrastructure validation |
| Freeze 01 | Controlled histories and identifiability |
| Freeze 02 | Empirical cryptographic discovery |
| Freeze 03 | Evidence augmentation and trust |
| Freeze 04 | Generalization and operational consequences |

Each freeze is independently executable.

A successor freeze may extend an earlier investigation,
introduce revised evidence policies or use updated dependencies
without modifying earlier scientific commitments.

## Phase 0. Research Infrastructure Validation

### - Objective

Establish and validate the mechanisms that preserve the
scientific record.

This phase is engineering validation, not a scientific
experiment concerning cryptographic identity.

### Planned Work

| Step | Deliverable |
| --- | --- |
| 0A | Scientific Record Preservation contract |
| 0B | Integrity checker and disposable-repository tests |
| 0C | Trusted GitHub workflows and repository protections |
| 0D | Bootstrap review and infrastructure validation |

The integrity checker is maintained independently of
the frozen scientific instruments.

Validation includes permitted repository changes,
deliberate integrity violations and cross-platform
checksum verification.

Each rejection test confirms the expected reason
for rejection.

### Completion Criteria

- The applicable preservation contract is documented.
- The integrity checker passes its engineering validation suite.
- Repository protection behavior has been tested.

No formal research freeze is established before
the preservation infrastructure has been bootstrapped.

Full lifecycle validation additionally requires a completed
freeze, registration, execution, finalization and
independent reproduction cycle.

## Freeze 01. Controlled Histories and Identifiability

### Freeze 01- Objective

Investigate which correspondence judgments are supported
under a declared evidence model.

The initial experiments use constructed histories with
independently specified ground truth.

### Freeze 01 - E01. Indistinguishable Migration Histories

Research question:

Can preservation of a cryptographic use be established
from observations of its mechanism and implementation
location alone?

Two histories provide the same evaluator input but
differ in ground-truth correspondence.

| Attribute | History C | History D |
| --- | --- | --- |
| Before algorithm | RSA | RSA |
| Before parameter set | 2048 | 2048 |
| After algorithm | ML-DSA | ML-DSA |
| After parameter set | 65 | 65 |
| Before location | A | A |
| After location | B | B |
| Before obligation | Release signing | Release signing |
| After obligation | Release signing | Audit-export signing |
| Correspondence | Preserved | Not preserved |

In History D, the original release-signing obligation
is retired and a different obligation is introduced.

The initial evaluator receives one shared observation file.

Ground truth is reserved for the scoring harness.

### Freeze 01 - Proposed Evidence Conditions

| Condition | Description |
| --- | --- |
| A | Mechanism and location observations only |
| B | Reliable, exhaustive obligation evidence |
| C | Identical developer assertion under a trusting policy |
| D | Identical assertion under a corroboration-required policy |

### Freeze 01 - Proposed Predictions

| Condition | History C | History D |
| --- | --- | --- |
| A | UNESTABLISHED | UNESTABLISHED |
| B | ESTABLISHED | REFUTED |
| C | ESTABLISHED | ESTABLISHED (false) |
| D | UNESTABLISHED | UNESTABLISHED |

These are proposed predictions, not experimental findings.

The formal predictions will be preserved within Freeze 01
before formal execution.

### Freeze 01 - Information Limitation

If two histories produce identical evaluator inputs
but differ in ground-truth correspondence,
an evaluator relying only on those inputs cannot
distinguish them.

A randomized evaluator using independent randomness
has the same output distribution in both histories.

Consequently, a positive correspondence judgment
has the same probability in the preserved history
as in the non-preserved history.

This consequence follows from the construction.
It is not presented as a novel mathematical result.

The controlled experiment evaluates whether the
implemented evaluator and scoring harness respect
this limitation.

### Freeze 01 - Additional Candidate Experiments

| Experiment | Focus |
| --- | --- |
| E02 | Independent variation of mechanism and location |
| E03 | Correct, incorrect and uncorroborated obligation assertions |

These experiments are candidates for inclusion in Freeze 01.

Their inclusion depends on completion of the applicable
experimental design and engineering validation.

### Freeze 01 - Intended Contribution

Establish the limits of justified correspondence
judgments under explicitly defined evidence conditions.

Constructed observations do not establish how often
real discovery tools exhibit those limitations.

That question belongs to the subsequent empirical investigation.

## Freeze 02. Empirical Cryptographic Discovery

### Freeze 02 - Objective

Investigate the evidence produced by existing
cryptographic discovery tools.

Determine which operational distinctions are preserved,
omitted or obscured by their observations.

### Freeze 02 - Candidate Experiments

| Experiment | Focus |
| --- | --- |
| E04 | Characterize generator discovery capabilities |
| E05 | Evaluate real generator outputs for controlled migration histories |
| E06 | Investigate information loss across discovery methods |

### Freeze 02 - Candidate Discovery Methods

- Manifest and dependency analysis.
- Source-code and binary analysis.
- Runtime and configuration analysis.

Individual discovery methods may support different
claims about availability, presence, reference and execution.

Their actual capabilities will be evaluated rather
than inferred solely from tool descriptions.

### Freeze 02 - Experimental Controls

Preserve the original generator outputs independently
of normalized evaluator inputs.

Record generator versions, configuration, execution
commands, build targets and relevant environment information.

Any normalization or evidence projection must be
explicitly specified.

Incidental identifiers, timestamps and other metadata
must not inadvertently reveal ground truth to the evaluator.

Distinguish:

- Identical original generator outputs.
- Identical outputs after a declared evidence projection.
- Different outputs that are insufficient to establish correspondence.

These are distinct empirical findings.

### Freeze 02 - Intended Contribution

Determine whether evidence produced by actual
cryptographic discovery tools exhibits the information
limitations identified in the controlled investigation.

## Freeze 03. Evidence Augmentation and Trust

### Freeze 03 - Objective

Investigate which additional evidence supports
justified correspondence judgments and under what
trust assumptions.

### Freeze 03 - Candidate Experiments

| Experiment | Focus |
| --- | --- |
| E07 | Sufficient additional correspondence evidence |
| E08 | Stale, incorrect and conflicting evidence |
| E09 | Incomplete coverage and absence claims |

### Freeze 03 - Candidate Evidence Sources

- Explicit mappings between cryptographic uses.
- Operational obligation descriptions.
- Independently corroborated attestations.

An asserted mapping is evidence of a claim.
It is not automatically evidence that the claim is true.

Evidence policies distinguish the acquisition method,
scope, quality, coverage and applicable trust assumptions.

### Freeze 03 - Intended Contribution

Identify evidence conditions that improve judgment
correctness without merely increasing decisiveness.

Investigate the consequences of accepting incorrect,
incomplete or insufficiently corroborated evidence.

## Freeze 04. Generalization and Operational Consequences

### Freeze 04 - Objective

Evaluate the applicability and practical consequences
of the preceding investigations beyond design-informed cases.

### Freeze 04 - Candidate Experiments

| Experiment | Focus |
| --- | --- |
| E10 | Previously unused migration histories |
| E11 | Effects on migration assessment and progress reporting |
| E12 | Independent or IdentityOps-assisted evaluator comparison |

A held-out population must be selected using
predeclared eligibility and sampling rules.

Cases previously used to develop or validate
the instrument are not held-out evidence.

### Freeze 04 - Candidate Operational Questions

- Which migration assessments depend on established correspondence?
- How does insufficient evidence affect migration progress reporting?
- What are the consequences of incorrect correspondence judgments?

A comparison with Structural Explainability machinery
is conditional on an appropriate scientific question
and independently specified comparison protocol.

Its value is not assumed in advance.

### Freeze 04 - Intended Contribution

Assess whether the investigated evidence requirements
have practical value for cryptographic migration
and crypto-agility processes.

## Research Boundaries

The pilot does not attempt to:

- Establish the mathematical security of cryptographic algorithms.
- Certify organizational post-quantum readiness.
- Establish general correctness of cryptographic discovery tools.

Algorithm conformance and identity preservation
are distinct judgments.

The presence of a recommended algorithm does not
establish that an original security obligation survives.

Preservation of an obligation does not establish
that its implementation satisfies a security policy.

## Scientific Record

Each freeze will establish the applicable:

- Scientific criterion, evidence model and predictions.
- Experimental population, instrument and scoring protocol.
- Dependencies, execution conditions and governing contract.

Formal executions are registered and recorded separately.

Failed, aborted and not-executed runs receive
preserved terminal dispositions.

Recorded interpretations identify their supporting runs
and any earlier interpretations they supersede.

## Current Status

Phase 0: research design and infrastructure preparation.

The preservation contract is proposed,
not yet implemented or validated.

Experiment E01 is under development.

No research freeze has been established.
No formal experimental findings are claimed.

All subsequent freeze designs and experiment numbers
remain prospective.

## Related Resources

- [Study Overview](index.md)
- [Lessons from the SBOM Pilot](lessons-from-sbom.md)
- [References](references.md)
