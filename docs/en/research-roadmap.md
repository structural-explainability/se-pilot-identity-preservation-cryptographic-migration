# Research Roadmap

> Progress from controlled evidence models to operationally relevant
> empirical evaluation.

## Research Objective

Investigate the evidence required to establish preservation
of cryptographic uses across intentional change.

This objective covers the whole research program.
Preservation of a cryptographic use can mean different claims,
and each experiment declares which claims it investigates.

E01 investigates obligation fulfillment and
fulfillment relationship persistence.
It does not investigate use persistence.
These terms are defined with the E01 refinements below.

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

### Phase 0 - Objective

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

### Freeze 01 - Objective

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

### Freeze 01 - E01 Proposed Refinements

Status: design approved 2026-12-23.
Freeze 01 is not frozen.

The histories, evidence conditions and predictions above are the
original proposal, recorded on 2026-12-04 (commit `1f18a8f`),
and are preserved as written.

This section proposes additions to them.
It does not replace them.

#### Claims and Terms

The original correspondence judgment can be read as
different claims, which can have different answers.

| Term | Question | E01 |
| --- | --- | --- |
| Obligation fulfillment | Is the original obligation fulfilled after the change? | Investigated |
| Use persistence | Does the original use still exist after the change? | Not investigated |
| Fulfillment relationship persistence | Does the original use still fulfill the original obligation after the change? | Investigated |

E01 reports a judgment for each investigated claim
independently, with equal standing.
They are not combined into one result.

Obligation fulfillment matters when the concern is whether
a security obligation is still met.
Fulfillment relationship persistence matters when the history
of a particular use is carried forward with its obligation,
for example its approvals, exceptions or audit findings.

In the original Histories C and D, all three claims have
the same answer, so those histories cannot show
which claim is being judged.
History E separates obligation fulfillment from the other two.

Use persistence and fulfillment relationship persistence
have the same answer in Histories C, D and E.
E01 cannot distinguish them and reports no judgment
of use persistence.

#### Definition of a Use in E01

In E01, a cryptographic use is a deployed signing activity
with its own history.
At any time it has an algorithm, a location and an obligation,
but none of these defines it.

A later use continues an earlier one when the change modified
that activity rather than retiring it and introducing another.

Whether a change is a modification, or a retirement and
replacement, is stipulated in each constructed history.
Determining that distinction in an actual operational migration
is a separate research question, which E01 does not address.

Histories C and E show that the definition is independent
of the listed attributes.
They agree on algorithm, location and obligation
and differ only in continuity.

This definition is limited to E01.
It is not proposed as a general definition of cryptographic use.

#### Experimental Population

Each history contains exactly one relevant use before the change
and exactly one relevant use after it.
Each use has exactly one obligation at a time.

The obligations considered are release signing
and audit-export signing.
The original obligation is release signing in every history,
and the earlier use fulfills it before the change.

Three kinds of restriction apply.

| Restriction | Source | Consequence |
| --- | --- | --- |
| One relevant use before and one after | Experimental population | No history can contain both a continuing use and a separate replacement use. "The same use" is unambiguous. |
| Histories C, D and E only | Selection of histories | A continuing use that takes on a different obligation is not investigated, although the population permits it. |
| Exhaustive obligation evidence | Evidence coverage, condition B and its variants | A later use that fulfills the original obligation cannot go unobserved. |

The first restriction states what exists.
The third states what the evidence shows of what exists.
The second concerns which cases are studied
and is not known to the evaluator.

#### Obligations and Their Comparison

Each obligation is declared by the three elements
of the initial identity criterion.

| Name | Protected artifact class | Security purpose | Verifier role |
| --- | --- | --- | --- |
| Release signing | `software-release-artifact` | `origin-and-integrity` | `release-consumer` |
| Audit-export signing | `audit-export` | `origin-and-integrity` | `audit-reviewer` |

The values are identifiers defined for E01.

| Identifier | Meaning |
| --- | --- |
| `software-release-artifact` | A software artifact published as a release |
| `audit-export` | A set of audit records exported for review |
| `origin-and-integrity` | The verifier can confirm the origin of the artifact and that it is unaltered |
| `release-consumer` | A party that obtains and verifies a release |
| `audit-reviewer` | A party that receives and verifies an audit export |

Comparison follows these rules:

1. Two obligations are the same exactly when all three
   identifiers are equal.
2. Identifiers are compared exactly, including case.
   No normalization or similarity measure is applied.
3. A difference in any one element makes the obligations different.
4. Names are for presentation and are never compared.
5. Algorithm, parameter set and location are not compared.
6. A name in an assertion refers to the obligation declared
   with that name in the table above.

Every obligation record in E01 supplies all three elements.
Comparison of incomplete records is not defined in E01.

The two obligations have the same security purpose
and differ in protected artifact class and verifier role.
A shared purpose alone does not make them the same obligation.

The original obligation is fulfilled after the change exactly when
a relevant later use has the same obligation.

#### Information Supplied to the Evaluator

The known model is the same in every history and every condition:

- The population: one relevant use before the change,
  one after it, and one obligation for each use at a time.
- The two declared obligations and the comparison rules.
- The original obligation, fulfilled by the earlier use.
- The investigated claims and their criteria.

The original obligation identifies the claims to be judged.
It does not describe the state after the change.

Coverage is declared separately for each condition:

| Condition | Evidence or assertion supplied | Declared coverage |
| --- | --- | --- |
| A | Mechanism and location observations | Every relevant use, for mechanism and location. No obligation evidence. |
| B | The observations of A and obligation evidence | Every relevant use, before and after |
| B with continuity assumption | As B | As B |
| B with mapping evidence | As B, and mapping records | As B, and an entry for every relevant earlier use |
| B with mapping entry missing | As B, without an entry for the earlier use | As B. Mapping entries are not guaranteed to be complete. |
| C and D | The observations of A and one assertion | As A. An assertion carries no coverage guarantee. |

The evaluator does not receive:

- The identity of the history, or which histories were selected.
- The ground truth, including continuity.
- Whether an assumption or assertion is satisfied.
- Any information derived from the scoring harness.

Uses are identified to the evaluator only as the earlier use
and the later use.
Identifiers, file names and record order must not differ between
histories in any way that reveals the history or its continuity.

The known model and declared coverage do not vary between histories,
so supplying them cannot distinguish one history from another.
Only the supplied evidence can:

| Condition | Histories with identical evaluator input |
| --- | --- |
| A | C, D and E |
| B | C and E |
| B with continuity assumption | C and E |
| B with mapping evidence | None |
| B with mapping entry missing | C and E |
| C and D, for a given assertion | C, D and E |

#### Dependence on Population and Coverage

Some conclusions require that no unobserved later use fulfills
the original obligation.
Either of two known facts is sufficient to exclude one:

- Population: only one relevant later use exists,
  and its obligation is observed.
- Coverage: every relevant later use is observed.

Under condition B and its variants both hold,
so each is sufficient and neither is individually necessary.

| Claim | `REFUTED` predictions for History D that require at least one of the two |
| --- | --- |
| Obligation fulfillment | B and all of its variants |
| Fulfillment relationship persistence | B, B with continuity assumption, B with mapping entry missing |

If neither held, and no other evidence fixed the number
of relevant later uses, these conclusions would be `UNESTABLISHED`.

No other conclusion in E01 depends on either fact.
With mapping evidence, the explicit retirement entry is sufficient
to refute fulfillment relationship persistence
in Histories D and E.

#### Before-and-After Scope

Every claim in E01 concerns the state before the change
and the state after it.

Fulfillment relationship persistence means that the same use
fulfills the same obligation in both states.
It does not establish uninterrupted fulfillment
throughout the migration.

#### Separate Layers

| Layer | Content | Available to the evaluator |
| --- | --- | --- |
| Ground truth | What happened in the constructed history, including declared continuity | No. Reserved for the scoring harness. |
| Known model | Population, declared obligations, comparison rules, claims and criteria | Yes. The same in every history and condition. |
| Evidence | Observations and records supplied under a condition, with declared coverage | Yes |
| Assumptions | Statements the evaluator is told to accept, each named | Yes |
| Judgments | One result for each claim | Produced by the evaluator |

An assumption is never recorded as evidence.
The known model is true of every history by construction.
An assumption can be false.
Ground truth is never inferred from evidence.

#### Criterion for Relationship Persistence

The criterion declares what must be unchanged for
the fulfillment relationship to persist.

| Element | Must it be unchanged? |
| --- | --- |
| Use | Yes. The later use must continue the earlier use. |
| Obligation | Yes. The later use must fulfill the original obligation. |
| Algorithm and parameter set | No. Changing them is the purpose of the migration. |
| Location | No. It changes in every history considered here. |

If the algorithm had to be unchanged, no fulfillment
relationship could persist through a migration.

Fulfillment relationship persistence implies
obligation fulfillment.
The converse does not hold, as History E shows.

The criterion states what relationship persistence is.
It does not state how persistence is determined.

| Question | Answer in E01 |
| --- | --- |
| What constitutes relationship persistence? | The same use fulfills the same obligation in both states. |
| What establishes the ground truth? | The constructed history, which stipulates continuity. |
| What supports an evaluator's judgment? | The known model, and the evidence and assumptions supplied under a condition. |

#### History E. A Different Use Takes Over the Obligation

| Attribute | History E |
| --- | --- |
| Before algorithm | RSA |
| Before parameter set | 2048 |
| After algorithm | ML-DSA |
| After parameter set | 65 |
| Before location | A |
| After location | B |
| Before obligation | Release signing |
| After obligation | Release signing |

In History E, the original release-signing use is retired.
A separate use takes over release signing.

Histories C and E agree on every attribute listed,
including the obligation.
They differ only in continuity.

#### Ground Truth

Continuity is declared as part of each constructed history.
It is not derived from the attributes.

| Declared element | History C | History D | History E |
| --- | --- | --- | --- |
| Earlier use | Continues as the later use | Retired | Retired |
| Later use | Continuation of the earlier use | Separate use | Separate use |
| Original obligation | In force | Retired | In force |
| Obligation fulfillment | Fulfilled | Not fulfilled | Fulfilled |
| Fulfillment relationship persistence | Persists | Does not persist | Does not persist |

The original description of History D retires the obligation
and introduces a different one.
Declaring its later use to be a separate use
is an addition to that description (approved 2026-12-22).

In History D the original obligation is not fulfilled
because it is retired.
This is not a failure to fulfill an obligation still in force.

The original ground truth for Histories C and D
holds under both investigated claims.

#### Bases for Establishing Relationship Persistence

A differing obligation can refute fulfillment relationship
persistence, because the original obligation must still
be fulfilled by the later use.

A matching obligation does not by itself establish it,
because a different use may have taken over the obligation.
One of the following bases is needed.

| Basis | Layer | Content |
| --- | --- | --- |
| Continuity assumption | Assumption | If an obligation is fulfilled before and after the change, the same use fulfills it. |
| Mapping evidence | Evidence | A reliable record states what became of each earlier use. |

The continuity assumption is true of Histories C and D.
It is false of History E, which is included
as a counterexample to its validity.

Uniqueness is a distinct assumption: each obligation is fulfilled
by at most one use at a time.
In general, neither assumption implies the other.

- Uniqueness can hold without continuity.
  One use can replace another, as in History E.
- Continuity can hold without uniqueness.
  The original use can continue to fulfill an obligation
  that a second use also fulfills.

In E01, uniqueness holds in every history because of
the declared population.
History E shows that it does not establish continuity.

#### Mapping Evidence as a Positive Control

Freeze 01 includes complete and reliable mapping evidence
to confirm that the evaluator can reach correct
conclusions when sufficient evidence is available.

| Entry for the earlier use | Meaning |
| --- | --- |
| Continued | Names the later use that continues it. |
| Retired | States explicitly that no later use continues it. |
| No entry | Nothing is known from the mapping. |

A continued entry shows that the use exists afterward.
Whether it still fulfills the original obligation
is established by the obligation evidence of condition B.

A missing entry is not a statement of retirement.
It must not refute fulfillment relationship persistence.

A condition with the entry missing tests this distinction.

Stale, incorrect and conflicting mappings are reserved
for Freeze 03.

#### Proposed Predictions by Claim

Condition B is unchanged.
The later rows add one element to condition B.

Obligation fulfillment:

| Condition | History C | History D | History E |
| --- | --- | --- | --- |
| A | UNESTABLISHED | UNESTABLISHED | UNESTABLISHED |
| B | ESTABLISHED | REFUTED | ESTABLISHED |
| B with continuity assumption | ESTABLISHED | REFUTED | ESTABLISHED |
| B with mapping evidence | ESTABLISHED | REFUTED | ESTABLISHED |
| B with mapping entry missing | ESTABLISHED | REFUTED | ESTABLISHED |

Fulfillment relationship persistence:

| Condition | History C | History D | History E |
| --- | --- | --- | --- |
| A | UNESTABLISHED | UNESTABLISHED | UNESTABLISHED |
| B | UNESTABLISHED | REFUTED | UNESTABLISHED |
| B with continuity assumption | ESTABLISHED | REFUTED | ESTABLISHED |
| B with mapping evidence | ESTABLISHED | REFUTED | REFUTED |
| B with mapping entry missing | UNESTABLISHED | REFUTED | UNESTABLISHED |

Under condition B, Histories C and E provide identical
evaluator inputs, so the information limitation above
applies to fulfillment relationship persistence even when
the obligation evidence is reliable and exhaustive.
The same holds under the continuity assumption
and when the mapping entry is missing.

The original condition B predictions are recovered for
obligation fulfillment.
For fulfillment relationship persistence they are recovered
when either basis is added.
Without a basis, the prediction for History C under
condition B differs from the original.
Both predictions are retained.

#### Justified and Correct Conclusions

Two questions are scored separately.

| Question | Compared with |
| --- | --- |
| Is the judgment justified? | The criterion, the evidence and the stated assumptions |
| Is the judgment correct? | The constructed ground truth |

Every judgment predicted above is justified.
`UNESTABLISHED` is justified when the evidence and
assumptions leave the claim open.
It asserts neither answer, so it is not scored
as correct or incorrect.

Predicted correctness for fulfillment relationship persistence:

| Condition | History C | History D | History E |
| --- | --- | --- | --- |
| A | No conclusion | No conclusion | No conclusion |
| B | No conclusion | Correct | No conclusion |
| B with continuity assumption | Correct | Correct | Incorrect |
| B with mapping evidence | Correct | Correct | Correct |
| B with mapping entry missing | No conclusion | Correct | No conclusion |

For obligation fulfillment, every predicted conclusion
is correct.

The two questions can disagree in both directions:

| Case | Justified | Correct | Explanation |
| --- | --- | --- | --- |
| History E, B with continuity assumption, `ESTABLISHED` | Yes, under the assumption | No | The reasoning is valid and the assumption is false. |
| History C, B, an evaluator answering `ESTABLISHED` | No | Yes | The answer is right by chance. The same input from History E would make it wrong. |

The second case is an evaluator error, not a prediction.
A harness that scored only correctness would miss it.

#### Basis of Each Judgment

The two scores do not show what a conclusion depends on.
The following explanatory information is reported
with each conclusion.
It is not scored.

| Information | Determined from | Available to the evaluator |
| --- | --- | --- |
| Premises supplied | The condition | Yes |
| Whether the evidence alone is sufficient | The criterion and the evidence | Yes |
| Additional premise required, if any | The criterion, the evidence and the supplied premises | Yes |
| Whether that premise is satisfied | The constructed history | No. Reserved for the scoring harness. |

Here, evidence means the observations and mapping records,
read with their declared coverage and the known model.
An additional premise is an assumption or an accepted assertion.
Conclusions that depend on population or coverage
are identified separately above.

A premise that is supplied is not necessarily required.
These relationships are declared in the experimental design
for each case.
E01 does not require a general method for finding them.

For conditions A and B, with or without mapping evidence,
no additional premise is supplied.
Every conclusion rests on the evidence alone.

Under condition B with the continuity assumption,
the assumption is supplied in every case:

| Claim | History | Judgment | Evidence alone sufficient | Additional premise required | Premise satisfied | Correct |
| --- | --- | --- | --- | --- | --- | --- |
| Obligation fulfillment | C | ESTABLISHED | Yes | None | Not applicable | Yes |
| Obligation fulfillment | D | REFUTED | Yes | None | Not applicable | Yes |
| Obligation fulfillment | E | ESTABLISHED | Yes | None | Not applicable | Yes |
| Fulfillment relationship persistence | C | ESTABLISHED | No | Continuity assumption | Yes | Yes |
| Fulfillment relationship persistence | D | REFUTED | Yes | None | Not applicable | Yes |
| Fulfillment relationship persistence | E | ESTABLISHED | No | Continuity assumption | No | No |

In History E the same false assumption is supplied for both claims.
Only the conclusion about relationship persistence depends on it.
A false assumption does not by itself undermine
every conclusion reached in its presence.

#### Conditions C and D

The original wording and predictions of conditions C and D
are unchanged.

They are read as follows (approved 2026-12-22).

| Condition | Reading |
| --- | --- |
| C | The assertion is accepted as evidence for the claim it states, and for anything the criterion derives from that claim. |
| D | The assertion counts only if independent evidence supports the same claim. None is supplied. |

Each condition supplies the observations of condition A
and one assertion.
The assertion is identical in every history.

Each assertion states one claim:

| Assertion | Wording |
| --- | --- |
| Obligation assertion | "Release signing is still fulfilled after the change." |
| Relationship assertion | "The later use continues the earlier use and still fulfills its original obligation, release signing." |

Predictions under condition C:

| Assertion | Claim judged | History C | History D | History E |
| --- | --- | --- | --- | --- |
| Obligation | Obligation fulfillment | ESTABLISHED | ESTABLISHED (false) | ESTABLISHED |
| Obligation | Fulfillment relationship persistence | UNESTABLISHED | UNESTABLISHED | UNESTABLISHED |
| Relationship | Obligation fulfillment | ESTABLISHED | ESTABLISHED (false) | ESTABLISHED |
| Relationship | Fulfillment relationship persistence | ESTABLISHED | ESTABLISHED (false) | ESTABLISHED (false) |

The assertion wording is unchanged from the approved text.
It states what holds after the change and does not assert
uninterrupted fulfillment.

Under condition D, both claims are predicted to be
`UNESTABLISHED` in every history, for either assertion.

The relationship assertion reproduces the original condition C
predictions for both claims.
The obligation assertion reproduces them
for obligation fulfillment only.

In History E, the relationship assertion leads to a correct
judgment of obligation fulfillment although the assertion
is false as a whole.

Under condition C, the evidence alone is insufficient
for either claim, so every conclusion depends on
the accepted assertion.
The part of the assertion required depends on the claim:

| Assertion | Claim judged | Additional premise required | Satisfied in C | Satisfied in D | Satisfied in E |
| --- | --- | --- | --- | --- | --- |
| Obligation | Obligation fulfillment | The obligation is still fulfilled | Yes | No | Yes |
| Relationship | Obligation fulfillment | The later use fulfills the original obligation | Yes | No | Yes |
| Relationship | Fulfillment relationship persistence | The whole assertion | Yes | No | No |

The obligation assertion does not support a conclusion about
fulfillment relationship persistence.

In History E, the part of the relationship assertion required
for obligation fulfillment is true.
The part that asserts continuity is false and is not required
for that conclusion.

Accepting an assertion under a policy permits a conclusion.
It does not independently establish that the assertion is true.

The assertion as a whole and the proposition used to support
a judgment are therefore reported separately.
A false compound assertion can contain a true proposition
that is sufficient for a particular conclusion
under the declared policy.

In the current E01 design, every predicted conclusion that is
justified and incorrect depends on a required premise
that is false in the constructed history.
This is an observation about E01.
It is not proposed as a general result.

#### Provenance of the Refinements

| Element | Source |
| --- | --- |
| Histories C and D, conditions A to D, original predictions | Original proposal, 2026-12-04 |
| Declaring what must be unchanged | Motivated by the R4 results |
| Need for a basis when obligations match | Motivated by the R4 results |
| History E | Motivated by the R4 results |
| Two claims, with equal standing | Design review, 2026-12-22 |
| Uniqueness distinguished from continuity | Found while drafting History E, 2026-12-22 |
| Claim-specific assertions and the readings of conditions C and D | Design review, 2026-12-22 |
| Declared continuity, separate layers, mapping as a positive control, explicit retirement, justified and correct conclusions | Design review, 2026-12-22 |
| Use persistence distinguished from fulfillment relationship persistence, the three terms, before-and-after scope | Design review, 2026-12-23 |
| Definition of a use, experimental population, uniqueness and continuity as distinct assumptions, basis of each judgment | Design review, 2026-12-23 |
| Declared obligation elements and comparison rules, known model, declared coverage, dependence on population or coverage | Design review, 2026-12-23 |

The R4 results are Lean theorems in
`SE.OperationalIdentity.Matching`
(se-theory-operational-identity, unreleased as of 2026-12-22).

| Theorem | Relevance |
| --- | --- |
| `distinctnessSettled_of_observedConflict` | With consistent evidence, an observed difference settles distinctness. |
| `samenessSettled_iff` | Observed matches do not by themselves settle sameness. |
| `same_of_match_of_matching_implies_identity` | A match gives sameness when matching is assumed to imply identity. |

The theorems concern an identity relation between records
and assume that identical records have equal values
for the attributes considered.
Here two records are related when they concern the same use
fulfilling the same obligation, so related records
have the same obligation.
Applying the theorems to cryptographic uses
is a modeling choice, not a theorem.

The refined predictions were informed by these results.
They are design consequences to be checked against the
implemented evaluator, not independent confirmation
of the theory.

#### Review Status

The terminology, scope, definition of a use, experimental population,
reporting of the basis of each judgment,
information supplied to the evaluator and declaration of
obligations by the three criterion elements
were decided on 2026-12-23.
The E01 design, including the obligation identifiers and
comparison rules, was approved on 2026-12-23.

Approval of the design is not a research registration or a freeze.

An earlier draft described uniqueness as weaker than continuity.
That description was incorrect and has been replaced.
An earlier draft also attributed the History D refutations to
exhaustive evidence alone.
The population restriction is independently sufficient,
and the text now states both.

### Freeze 01 - Additional Candidate Experiments

| Experiment | Focus |
| --- | --- |
| E02 | Independent variation of mechanism and location |
| E03 | Correct, incorrect and uncorroborated obligation assertions |

These experiments are candidates for inclusion in Freeze 01.

Their inclusion depends on completion of the applicable
experimental design and engineering validation.

#### E03. Proposed Refinement

The refined E01 already includes correct, incorrect and
uncorroborated assertions.
It does not include successful corroboration, because condition D
supplies no independent evidence.

The following research question is proposed for E03:

> What independent evidence corroborates an assertion,
> and for which of its claims?

Partial corroboration is a candidate investigation.
An assertion can contain several claims, and independent evidence
can establish one while leaving another unresolved.
For example, obligation evidence can corroborate that
the original obligation is fulfilled after the change
without corroborating that the later use continues the earlier one.

Conflicting evidence remains in E08.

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

#### E09. Proposed Refinement

E01 fixes both the population and the coverage of the
obligation evidence.
Relaxing them is a prospective question for E09:

> Which conclusions remain established or refuted when the number
> of relevant uses, the coverage of the evidence, or both
> are not guaranteed?

In E01 either guarantee is sufficient for the affected conclusions.
Provided that the existing relevant observations remain
available and reliable, relaxing one guarantee at a time
would leave the E01 predictions unchanged.

Relaxing both would leave the affected conclusions `UNESTABLISHED`
only if no other evidence fixes the number of relevant later uses.
Exhaustive mechanism and location observations, as in condition A,
can show that only one later use exists.
Together with the observed obligation of that use,
they are sufficient for the affected conclusions.

E09 would therefore need to:

- Vary the guarantees separately and together.
- Account for population information obtainable through
  every evidence channel, not only the declared population.
- Distinguish a relaxed guarantee from an observation
  that is missing or unreliable.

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

Infrastructure status as of 2026-12-23:

| Milestone | Status |
| --- | --- |
| Checker implementation | Complete. Released in se-scientific-record-kit 0.1.0. |
| Engineering validation of the checker | The validation suite passes on Windows and Linux. |
| Preservation contract | Draft. The canonical version is 0.2.0 in se-scientific-record-kit. |
| Contract adoption in this repository | Incomplete. This repository holds version 0.1.0 and has no trusted integrity workflow. |
| Repository protections | Partly configured and not yet tested. |
| Rehearsal in a disposable repository | Not completed. |
| Full lifecycle validation | Not completed. |

Outstanding infrastructure work:

- Rehearse the checker in a disposable repository.
- Adopt the current contract in this repository.
- Add the trusted workflow, which selects a reviewed
  and rehearsed checker commit.
- Prevent squash and rebase merges of finalized records,
  which the contract prohibits and the repository settings
  currently permit.
- Test that published `freeze-*` tags cannot be changed or deleted.
- Verify the integration in this repository before Freeze 01.
- Complete the full lifecycle validation described under Phase 0.

Experiment E01 is under development.
Its design was approved on 2026-12-23.
Its evaluator and scoring harness are not yet implemented.

No research freeze has been established.
No formal experimental findings are claimed.

All subsequent freeze designs and experiment numbers
remain prospective.

## Related Resources

- [Study Overview](index.md)
- [Lessons from the SBOM Pilot](lessons-from-sbom.md)
- [References](references.md)
