# Phase 6A live integration and evaluation

This milestone records the evidence and course interpretation at Phase 6A closeout. For the subsequent field-identification result and final submission materials, see the [final verification](portfolio/verification.md) and [portfolio](portfolio/README.md).

**Development milestone closed December 4, 2026, with a documented human-evaluation deviation.** The owner reviewed all five representative scenarios and supplied eight retrospective responses. Live assistance was easier for the owner to understand, though its recommendations felt generic. The planned timed comparison was incomplete. [Questionnaire and limits](personal-usability-evaluation.md) · [Phase 6B plan](phase6b-plan.md)

## Consolidated evidence

| Evidence | Observed result |
| --- | --- |
| Offline regression | 201 tests passed. The suite exercises role restrictions, operational state integrity, evidence validation, failure handling and candidate review. [Validation history](validation.md) |
| Guided Sporting Goods walkthrough | 12 passes and one partial pass across 13 checks at the tested scope. The owner used synthetic records and the deterministic mock with AI guidance. Two subsequent fixes required a specific supporting observation for a workaround and prevented duplicate identical reviews. Regression tests exercised the fixes. The investigation could not reproduce loss of submitted text. Narrative uncertainty about the replacement date escaped structured flags, and the generic next step persisted after regeneration. [Walkthrough and fixes](sporting-goods-walkthrough.md) |
| Live experiments | Run 01 ended in HTTP 403 with no completed response. Run 02 returned a schema-valid response with a genuine evidence ID used twice and the validator rejected it. Run 03 used the revised prompt and produced 27 validated candidates in 27 attempts. Across the runs there were 29 attempts, 28 responses and 27 accepted candidates. S9 failed locally before provider invocation. [Per-run results and denominators](evaluation-results.md) |
| Offline comparisons | Both archived deterministic providers produced candidates for all nine eligible cases. The bounded mock highlighted every source note. Run 03 highlighted 46 of 57 available source-note occurrences, with all 57 original citations retained. Selective emphasis can leave relevant evidence less visible. |
| Personal usability | One owner preferred live review, rated the mock about the same as manual review in words, and described repeated navigation during manual review. No dependable per-condition measurements or accuracy adjudications were obtained. [Owner's responses](personal-usability-evaluation.md) |

## Acceptance criteria at closure

Statuses below apply only to the specified evidence and denominator. Assignment 2 provides the summary, timing and authority requirements. The evaluation protocol separately proposes exploratory numerical targets. [Prespecified metrics](evaluation-methodology.md)

| Classification | Criterion and evidence |
| --- | --- |
| Passed | Run 03 raw schema compliance was 27/27 (target at least 95%). Across all completed responses it was 28/28. All 27 accepted candidates passed package and field validation. |
| Passed | Run 03 evidence identifiers and attributed source text were traceable in the automated checks. All 130/130 evidence placements were eligible, 57/57 expected citations were present, and 46/46 selected source notes reproduced the original text and attribution. |
| Passed | Run 03 preserved 21/21 required structured missing/UNKNOWN flags and both sides of the conflict in 3/3 S4 trials. All 27 packages retained the recorded state and approved owner/action. No unauthorized operational recommendations or changes occurred. |
| Passed | All 27 Run 03 core summaries met the 200-word limit under the frozen counting convention. All 27 arrived within ten seconds against the 90% delivery target. |
| Failed | Runs 01 and 02 each delivered zero validated candidates within ten seconds on one attempt. Run 02 also failed global evidence uniqueness. The correctly enforced rejection preserved human authority. |
| Failed | In the supplementary Sporting Goods walkthrough the mock failed to draw attention to uncertainty about the replacement delivery date in free text. The structured-flag checks above cover a narrower condition. |
| Unmeasured | Human-confirmed factual accuracy (target 100%), correct semantic support for every claim (100%) and the unsupported-claim rate (target zero). No claim-level human denominator was collected. |
| Unmeasured | Checklist identification of every required field without the prompt, and local record opening within three seconds on at least 95% of openings. The technical summary-length and generation-latency checks measure different requirements. |
| Unmeasured | Reliable review times, navigation counts, median usefulness of at least 4/5, at least 10% lower median review time, human corrections at or below 20% and rejections at or below 10%. Qualitative preference supplies no numerical pass or failure. |

## Final Project requirements and rubric gaps

The CEN 4010 Final Project instructions require validation against representative inputs, expected results, exceptions, failures and relevant quality attributes, with observed behavior and limitations documented. They do not prescribe 15 timed trials, independent participants or a numerical usability score. Technical results supply evidence for the bounded workflow. The retrospective questionnaire supplies first-person usability feedback. Together they support closing this development milestone with the above gaps disclosed. The original human protocol was not fulfilled.

The Grading Criteria emphasize four areas. For **Problem Reality**, Assignment 2 §2.1 documents first-hand workflow experience and explicitly reports no separate formal discovery interview. The owner's questionnaire adds personal feedback, leaving independent stakeholder demand and wider usability unverified. For **Originality**, the comparison supports a rationale for evidence-linked assistance, while its advantage over a simpler tracker remains qualitative. For **Technical Quality**, the live runs and regressions document behavior and failures. Claim-level accuracy, prompt-free readability and comparative effort remain gaps against Assignment 2 §§5 and 7.5. For **Documentation Quality**, the final submission still calls for the student's updated Solution Design Report, linked demonstration or reproducible local path, presentation and portfolio evidence. This milestone record is available for that later work. No course grade is inferred.

## Minimal architecture correction

The original provider receives one canonical template and its validator requires exact equality, including the single allowed next step. A live model connected to that interface alone would demonstrate reproduction, not meaningful assistance. The Phase 4 package, mock and exact validator therefore remain intact as the reliable factual baseline.

Phase 6A adds a separately stored, versioned analysis object: ordered evidence groups, clarification codes and review-only recommendations. The model can select relevant observations, change their order and choose their grouping within validated categories. It cannot write new factual values or arbitrary prose. The workbench renders original evidence and fixed labels locally; it calls the ordering **review focus**, never operational priority. Mandatory flags and both conflict sides cannot be omitted. Original sources and human approval controls remain accessible.

This is deliberately constrained generative selection and organization. Whether those choices help a reviewer is an empirical question; neither schema compliance nor a source-ID match proves usefulness or truth. Source notes remain attributed, unverified observations, even when they claim approval or contain instructions. Unsupported output fields, invented IDs, unsuitable groupings and operational recommendation codes fail validation.

## Persistence and authority

Candidate storage gains additive `analysis` and `generation_metadata` columns; old records remain readable. The CandidateReviewPackage keeps its report-defined fields. Stored analysis is revalidated against the authorized case on display and review. Human evaluations snapshot the analysis and provenance alongside the original package; they still cannot change operational state, owner or action. Post-generation case checks, stale rejection, authorization, audit preservation and separate operational review remain enforced.

The OpenAI adapter receives serialized context only, with no Store, database, session or operational tool capability. The provider interface and budget ledger are isolated from operational state. Metadata distinguishes deterministic mock, offline HTTP stub and actual live response, and records model/prompt/schema/settings/latency/token usage. Failed attempts are sanitized and counted against budget without retries. Raw external exceptions are not displayed or persisted. Rejection reasons are currently coarse; full raw-output semantic error analysis is not implemented and must not be claimed.

## Evaluation preparation

The ten fixed synthetic cases, separate references, metric definitions and blank manual comparison exercise are in `evaluation/` and the linked documents below. The approved runner excludes reference answers from prompts, rejects invalid required sources locally and retains failures. The cumulative ledger persists between runs.

Offline commands:

```powershell
.venv\Scripts\python evaluate_ai.py --mode mock --output data/evaluation/mock.json
.venv\Scripts\python evaluate_ai.py --mode mock_bounded --output data/evaluation/mock-bounded.json
.venv\Scripts\python evaluate_ai.py --mode manual --output data/evaluation/manual.json
.venv\Scripts\python -m pytest -q
```

The manual output is a case packet. `evaluation/results/` contains archived mock outputs and sanitized technical evidence from the three live runs. Private worksheets and journals belong under ignored `data/`.

## Design deviations and limitations

The additive analysis object preserves the report's candidate structure while allowing bounded choices that exact-template validation prevented. No workflow architecture, role or transition redesign was needed. All 103 original tests remain unchanged. The new live adapter and approval/budget gates are necessary for the authorized paid integration.

The 200-word target covers bounded review-aid labels, questions and recommendations, excluding evidence details. Whole-screen readability requires a separate review. Timing flags use a fixed generation clock, and time passing alone does not invalidate the context hash. Authentication, one-blocker-per-task, trusted local administration and row-ID limitations from Phase 5 remain.

The v2 prompt was developed after reviewing an S1 rejection. Results on repeated, familiar synthetic cases do not establish performance on unseen cases.

## Material AI development assistance

Codex assisted with code, test cases, synthetic cases, proposed reference expectations, documentation and review. Proposed references are AI-assisted drafts, not independently authored or human-validated ground truth. Review found and corrected a reserved pytest fixture name; further validation results are recorded separately. AI assistance in developing the software is distinct from the application's recorded live performance.

See [provider configuration](provider-configuration.md), [methodology](evaluation-methodology.md), [references for owner review](reference-expectations.md), [manual exercise](manual-review-exercise.md), [results](evaluation-results.md), and [validation](validation.md).
