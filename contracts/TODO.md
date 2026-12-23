# TODO

Hit list for reaching Freeze 01.
Ordered by dependency: nothing in a later section should be
finalized before the earlier sections are done.

Status key: `[x]` done locally, `[~]` started, `[ ]` not started.

## A. Repository hygiene (carried over from the SBOM template)

- [x] README title says "Software Supply Chains"; should say
      "Cryptographic Migration".
- [x] README "builds on" link points at this repository instead of
      the earlier supply-chain pilot.
- [x] `pyproject.toml` description is the SBOM pilot's description.
- [x] `pyproject.toml` classifier says "Production/Stable"; this is
      a pre-freeze research pilot (Alpha).
- [x] `pyproject.toml` `fallback-version` is `1.0.0`; CITATION.cff
      and the release tag say `0.1.0`.
- [x] `.gitattributes` carries SBOM evidence paths (`validation/`,
      `generalization/`) and lacks the `-text` rules that
      `RECORD_PRESERVATION.md` section 7 requires for
      `freezes/`, `registrations/`, `results/`, `interpretations/`.
- [x] `prek.toml` excludes SBOM paths and does not exclude the
      preserved record directories (autofixing hooks would rewrite
      finalized bytes).
- [x] Roadmap headings: "Research- Objective", "- Objective",
      "Freeze 01- Objective".
- [x] CHANGELOG: "SHA-265"; the main-branch ruleset steps say
      "New tag ruleset" (should be a branch ruleset).
- [ ] Commit the pending `CITATION.cff` / `SE_MANIFEST.toml`
      edits (schema 0.6.1) after `uvx se-manifest-schema validate-manifest --strict`.

## B. Phase 0B: integrity checker and disposable-repository tests

Relocated 2026-12-21: the checker, its tests and the canonical contract
(draft 0.2.0) are in se-scientific-record-kit, whose `contracts/TODO.md`
tracks the remaining checker, rehearsal and integration work.
This section is kept as the record of the work done here.

- [x] `tools/record-integrity/`: stdlib-only checker, independent of
      any freeze instrument.
- [x] SHA256SUMS generation (working tree) and verification
      (from git objects, so line-ending conversion cannot mask changes).
- [x] Record formats for registrations, run records and
      interpretations (documented in `tools/record-integrity/README.md`).
- [x] Head-state checks: manifests, tags, tag/content agreement,
      governing contract, terminal status, freeze tag/commit,
      references, registration-before-run.
- [x] Trusted-base comparison (`--base`): registrations,
      interpretations and finalized directories unchanged; new runs
      registered on the base.
- [x] Must Fail / Must Pass suites (contract section 9) against
      disposable SHA-256 repositories, each rejection asserting its
      reason code.
- [x] Record formats normative in contract 0.2.0 (in the kit).
- [x] Must Fail 12 covers a consumer's selected checker commit;
      Must Fail 15 is allocated to ruleset verification (in the kit).
- [x] Suite run on Windows and WSL Ubuntu: Must Pass 8 (in the kit).
- [ ] Remove `tools/record-integrity/` once the kit is committed.

## C. Phase 0C: trusted workflows and protections

- [ ] Replace `contracts/RECORD_PRESERVATION.md` (0.1.0) with a
      byte-identical copy of the kit's canonical contract.
- [ ] `record-integrity.yml`: on push to main, run the checker
      at HEAD, using the kit commit selected in the workflow (full SHA).
- [ ] Pull-request check that runs the kit commit selected by the
      protected base's workflow, treating the PR tree as data
      (REQ-H04), without broadly enabling `pull_request_target`
      (contract section 10, item 7).
- [ ] Fetch tags with full history in CI (`fetch-depth: 0`,
      `fetch-tags: true`).
- [ ] Verify the tag ruleset actually blocks update/delete of
      `freeze-*` tags (contract section 10, item 8).
- [ ] Verify the main ruleset blocks squash/rebase merges for
      finalization PRs (REQ-H03).

## D. Phase 0D: bootstrap review

- [ ] Review and push the contract copy and trusted workflow before
      any scientific record exists on main (contract section 8).
- [ ] Select only a kit commit already rehearsed in a disposable
      repository; verify this repository's integration separately.

## E. Freeze 01 preparation (E01 indistinguishable histories)

- [ ] Draft `freezes/freeze-01/` as its own uv project
      (instrument, fixtures, policies, tests, RUN.md).
- [ ] Copy the governing contract into
      `freezes/freeze-01/contracts/RECORD_PRESERVATION.md` (REQ-P03).
- [ ] Fill `experiments/e01/PROTOCOL.md` from the template.
- [ ] Encode Histories C and D, evidence conditions A-D and the
      predictions table as frozen data; ground truth held only by
      the scoring harness.
- [ ] Judgment vocabulary: ESTABLISHED / REFUTED / UNESTABLISHED,
      plus execution status kept separate (Lesson 4).

## F. Freeze 02 groundwork (empirical discovery)

- [ ] Treat `analytics-toolworks/pqc-org-triage` as a candidate
      source-analysis instrument (text-pattern references only:
      it observes mentions, not uses or obligations).
- [ ] Record its capabilities before formal use (Lesson 22):
      what a match does and does not establish.
- [ ] Identify CBOM generators to compare (dependency, source,
      binary, runtime) and how their raw outputs are preserved.
