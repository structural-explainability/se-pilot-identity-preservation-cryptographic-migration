# Lessons from the SBOM Pilot

> Preserve methodological knowledge as well as experimental evidence.

## Purpose

The Structural Explainability pilot on identity preservation
in software supply chains established experience in designing,
validating, freezing and executing computational experiments.

The cryptographic migration pilot builds on that experience.

This document records methodological lessons informing the
design of the new pilot.

It is a living synthesis of earlier research experience,
not a replacement for the original scientific records.

## Earlier Pilot

[SE Pilot: Identity Preservation in Software Supply Chains](https://github.com/structural-explainability/se-pilot-identity-preservation-supply-chain-software)

The earlier pilot investigates whether identity-bearing
information is preserved across transformations of software
supply-chain representations.

Its initial commitment concerns Package URL (PURL)
representation preservation across SPDX and CycloneDX.

The research developed through four freeze designs.

| Freeze | Focus |
| --- | --- |
| 01 | Preservation commitment and evaluator |
| 02 | Held-out corpus and transformation execution |
| 03 | Alternative missing-value semantics |
| 04 | Reference and IdentityOps-assisted evaluation under alternative evidence policies |

Each freeze addresses a distinct scientific or methodological
question.

The original repository remains the authoritative source
for the status, execution evidence and findings of those freezes.

## Lesson 1. Declare the Identity Criterion

Identity preservation cannot be evaluated meaningfully
without specifying what identity-bearing information matters.

A representation change is not necessarily an identity change.

Likewise, an implementation change is not necessarily a change
in the security obligation fulfilled by that implementation.

Application to this pilot:

- Declare the applicable identity criterion.
- Distinguish identity-bearing attributes from implementation attributes.
- Evaluate preservation relative to that criterion.

## Lesson 2. Distinguish Engineering Validation from Generalization

Cases examined during instrument design are valuable for
engineering validation.

They are not independent evidence of generalization.

The earlier pilot used historical converter behavior and known
preservation defects to validate its evaluator.

A separate corpus was prepared for held-out generalization.

Application to this pilot:

- Maintain separate engineering fixtures and experimental populations.
- Record prior examination of experimental cases.
- Do not describe constructed or design-informed cases as held-out evidence.

## Lesson 3. Establish Predictions Before Execution

Predictions constrain retrospective interpretation.

The applicable predictions, experimental conditions and scoring
rules should be established before formal observations are produced.

Application to this pilot:

- Freeze predictions with the experimental instrument.
- Preserve predictions that are disconfirmed.
- Distinguish unevaluable predictions from disconfirmed predictions.

## Lesson 4. Separate Execution Outcomes from Scientific Judgments

A tool may fail to process an input.

An input may be unsupported.

A completed execution may produce insufficient evidence
for a scientific judgment.

These outcomes are not interchangeable.

The earlier pilot recorded transformation execution,
target validation and preservation evaluation separately.

Application to this pilot:

- Record generator execution status independently.
- Record inventory validity independently.
- Record correspondence judgments independently.

A discovery failure is not evidence that cryptography is absent.

## Lesson 5. Make Correspondence Evidence Explicit

A judgment concerning preservation requires evidence relating
the relevant observations.

Equality of an observed attribute does not automatically
establish correspondence.

The earlier pilot explicitly investigated anchoring coverage
and alternative admissibility policies for correspondence evidence.

Application to this pilot:

- Declare admissible correspondence evidence.
- Record the evidence supporting each judgment.
- Separate the identity criterion from the evidence used
  to establish correspondence.

An unchanged implementation location is not sufficient,
by itself, to establish preservation of a security obligation.

## Lesson 6. Preserve Insufficient-Evidence Outcomes

Not every observation supports a decisive judgment.

The earlier pilot distinguished preservation and violation
from unsupported, unanchorable and underdetermined outcomes.

Application to this pilot:

- Distinguish established from refuted correspondence.
- Preserve ambiguous and unestablished outcomes.
- Report judgment coverage separately from correctness.

An evaluator should not be required to produce a decisive
judgment when the available evidence is insufficient.

## Lesson 7. Investigate Evidence Policies

A change in admissible evidence can alter a judgment even
when the underlying observations remain unchanged.

The earlier pilot investigated alternative correspondence
policies through baseline and restricted anchoring conditions.

Application to this pilot:

- Encode evidence policies separately from observations.
- Compare judgments under explicitly declared policies.
- Record the assumptions governing each judgment.

A change in policy must not be confused with a change
in the underlying system.

## Lesson 8. Investigate Missing Information

Missing information requires explicit semantics.

The earlier pilot compared alternative missing-value policies.

It also identified a prediction that could not be evaluated
because the required missing-value condition did not occur
in the selected population.

Application to this pilot:

- Construct controlled cases exercising missing-information conditions.
- Record whether each prediction is evaluable.
- Do not infer absence from missing inventory evidence.

## Lesson 9. Preserve Original Evidence

Derived summaries are useful for analysis but may omit
information needed for later interpretation.

The earlier pilot retained source artifacts, generated targets,
validator output, evaluator results and execution records.

Application to this pilot:

- Preserve original generator outputs.
- Record normalization and projection procedures.
- Retain complete judgments and supporting evidence.

CSV summaries are analytical projections, not substitutes
for the complete scientific record.

## Lesson 10. Freeze Execution Conditions

Reproducibility depends on more than the evaluator's source code.

The earlier pilot recorded converter versions, executable artifacts,
runtime environments, commands, timeouts and dependency information.

Application to this pilot:

- Preserve dependency specifications and lockfiles.
- Identify external tools and relevant execution conditions.
- Record artifact hashes and provenance.

A lockfile alone does not guarantee future reproducibility.

## Lesson 11. Compare Individual Judgment Transitions

Aggregate counts can conceal differences in which observations
receive particular classifications.

The earlier pilot's comparison apparatus records
per-occurrence transitions and disagreements.

Application to this pilot:

- Preserve individual correspondence judgments.
- Compare judgment transitions between evidence conditions.
- Report disagreements as well as aggregate totals.

Identical aggregate counts do not establish identical behavior.

## Lesson 12. Preserve the Unit of Analysis

Counts must be interpreted relative to the population
and unit of analysis.

The earlier pilot distinguished source artifacts,
transformation routes and component occurrences.

Application to this pilot:

- Declare the unit of analysis before execution.
- Distinguish applications, histories, transitions and cryptographic uses.
- Avoid assuming that observations from the same system
  are statistically independent.

## Lesson 13. Organize Freezes as Self-Contained Projects

The earlier pilot accumulated multiple frozen instruments,
corpora, verification procedures and execution conditions
within one evolving repository.

Reconstructing a particular freeze can require locating
artifacts distributed across the repository.

The new pilot adopts physical colocation.

Each freeze contains its own:

- Instrument, dependencies and engineering tests.
- Experimental inputs, ground truth and predictions.
- Governing contracts and execution instructions.

Intentional duplication is permitted.

Historical instruments must not depend on mutable shared
research code.

## Lesson 14. Separate Commitments, Runs and Interpretations

Scientific commitments precede formal execution.

Execution records document what happened.

Interpretations document what the researcher concludes
from the available evidence.

These artifacts have different lifecycles.

Application to this pilot:

| Location | Role |
| --- | --- |
| `freezes/` | Experimental commitments |
| `registrations/` | Prospective execution records |
| `results/` | Finalized execution records |
| `interpretations/` | Recorded findings and corrections |
| `docs/` | Living explanatory documentation |

The scientific record grows by addition.

## Lesson 15. Preserve Bytes Across Platforms

The earlier pilot encountered the practical importance
of preserving exact artifact bytes across environments.

Automatic line-ending conversion and formatting operations
can invalidate recorded artifact hashes.

Application to this pilot:

- Disable line-ending conversion for preserved research records.
- Exclude finalized records from modifying automation.
- Verify checksums on Windows and Linux.

Reproduction must not modify the frozen scientific instrument.

## Lesson 16. Validate the Preservation Infrastructure

The new pilot proposes explicit automated protection
of finalized scientific records.

This extends the earlier pilot's experience with
artifact-hash verification and freeze-integrity checks.

Application to this pilot:

- Validate the integrity checker before establishing Freeze 01.
- Test both permitted and prohibited repository changes.
- Verify trusted workflow execution and repository protections.

The preservation conventions remain proposed until
their implementation has been tested.

## Lesson 17. Preserve the Declared Experimental Population

Unsupported cases are part of the experimental record.

The earlier pilot distinguished unsupported routes identified
before execution from failures occurring during execution.

Excluding unsuccessful or unsupported cases after observing
outcomes can distort the interpretation of results.

Application to this pilot:

1. Declare the experimental population and eligibility rules
   before formal execution.
2. Retain unsupported cases and record their disposition.
3. Report planned, attempted, completed and evaluable cases
   separately.

Experimental coverage is itself informative.

## Lesson 18. Establish Prediction Evaluability

A prediction can be scientifically meaningful but unevaluable
under the selected experimental conditions.

The earlier pilot encountered a missing-value prediction
that could not be evaluated because the required condition
did not occur in the selected population.

Application to this pilot:

1. Identify the conditions necessary to evaluate each prediction.
2. Exercise those conditions using engineering fixtures.
3. Record prediction evaluability independently of confirmation
   or disconfirmation.

Absence of a required experimental condition does not
constitute evidence for or against its prediction.

## Lesson 19. Separate Independent Commitments

Satisfaction of one commitment does not establish
satisfaction of another.

The earlier pilot distinguished PURL representation preservation
from whole-document SPDX validity.

A transformation could preserve a PURL while producing
a document containing other conformance defects.

Application to this pilot:

1. Evaluate inventory validity independently of discovery coverage.
2. Evaluate correspondence independently of algorithm conformance.
3. Evaluate obligation preservation independently of
   overall migration success.

Report each judgment under its own declared criterion.

## Lesson 20. Separate Generation, Execution and Verification

Artifact generation changes the experimental environment.

Execution produces new observations.

Verification examines existing artifacts without replacing them.

The earlier pilot required increasingly careful restrictions
on preparation scripts after dependent experimental artifacts
had been generated.

Application to this pilot:

1. Generation commands prepare new artifacts.
2. Execution commands produce new run records.
3. Verification commands inspect existing records without
   modifying them.

Verification of a finalized freeze MUST NOT regenerate
or modify its scientific artifacts.

## Lesson 21. Distinguish Observation from Causal Explanation

An evaluator may identify an observed violation without
establishing its underlying cause.

The earlier pilot distinguished matching a known defect shape
from establishing that the same implementation defect
caused the observed behavior.

Application to this pilot:

1. Record what the evidence establishes.
2. Distinguish observed relationships from inferred causes.
3. Require additional evidence for causal claims.

Similar observations do not necessarily have the same cause.

## Lesson 22. Treat Tools as Experimental Instruments

Discovery, conversion and validation tools have their own
capabilities, assumptions and limitations.

The earlier pilot observed differences across tool versions,
dependent library versions and transformation directions.

Application to this pilot:

1. Record tool identities, versions and configurations.
2. Establish relevant tool capabilities before formal execution.
3. Distinguish instrument limitations from properties of
   the system being investigated.

A limitation of a discovery instrument is not necessarily
a limitation of the underlying cryptographic system.

## Lesson 23. Control Experimental Variation

Changing multiple experimental factors simultaneously
can obscure the explanation for observed differences.

Application to this pilot:

1. Declare the experimental factor being varied.
2. Hold other relevant conditions fixed where possible.
3. Record unavoidable differences and their implications.

When comparing evidence policies, use the same observations.

When comparing evaluators, use the same permitted inputs
and applicable judgment criteria.

When comparing discovery tools, use the same source system
and equivalent declared discovery conditions where possible.

## Lesson 24. Distinguish Software and Scientific Lifecycles

Software releases, experimental commitments and formal
executions serve different purposes.

A software release records a version of research software.

A freeze establishes an experimental commitment.

A run records the disposition of a registered execution.

Application to this pilot:

1. Maintain distinct software release and research identifiers.
2. Do not equate a software release with a scientific freeze.
3. Preserve earlier instruments when dependencies or
   implementations evolve.

Scientific reproducibility does not require ongoing development
to remain constrained by historical dependencies.

## Summary

The earlier pilot informs both the scientific questions
and the organization of the new research.

The principal methodological commitments are:

- Declare before observing.
- Preserve before interpreting.
- Explain before generalizing.

The cryptographic migration pilot provides a second
empirical setting in which to evaluate and refine
these research practices.

## Related Resources

- [Study Overview](index.md)
- [Research Roadmap](research-roadmap.md)
- [References](references.md)
