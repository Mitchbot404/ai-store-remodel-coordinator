# Final application verification

December 5, 2026. The application under test was commit `ddbe975f61d161e21773bcf95f32ab6070e0a7d3`. The final packaging changes concern the report and supporting documentation.

## Clean installation and targeted review

A clean Windows checkout and new virtual environment installed the dependencies from `requirements-dev.txt`. Python 3.14 with Streamlit 1.68.0 ran the complete offline suite: **216 passed in 310.67 seconds**. A separately started local Streamlit server returned a healthy response. The compatibility ranges allow dependency versions to vary across installations.

| Area | Evidence examined and exercised |
| --- | --- |
| Sign-in, roles, intake | Workflow, review and application tests check task and blocker creation, source links, required fields, role denials and supervisor-only transitions. |
| Conflicts, missing facts, timing | Exception, chronology and scenario tests retain both conflicting observations, explicit unknowns, provenance and chronology. Flags never grant operational permission. |
| Candidate authority | Analysis, candidate, integration and dashboard tests exercise allowed codes, source validation, stale context, correction, rejection, human approval, retained history and provider failure. |
| Walkthrough regressions | Tests verify the designated workaround observation and idempotent identical evaluation. Historical records and distinct revisions remain traceable. |
| Rehearsal on the fresh install | Streamlit AppTest signed in to a disposable database as a supervisor, generated a bounded mock in S1, recorded an unresolved evaluation and separately approved UNDER_REVIEW. It inspected the audit event and stale candidate. S4 simulated failure preserved the prior operational case and candidate history and left the review control available. |
| Visual usability | Existing Phase 6B Edge checks cover desktop and phone layouts and S1–S5. Final rehearsal used AppTest and localhost health. [Phase 6B evidence](../phase6b.md) |
| Data handling | Isolated synthetic records, local credentials, no embedded account password, separate candidate storage and no live model traffic in final verification. Local administrators remain trusted. |

## Interpreting the evidence

On December 6 the full offline suite passed again, with 216 tests in 155.59 seconds. A separate local Streamlit workbench measurement recorded 20/20 correct case openings within three seconds. The nearest-rank 95th percentile was 39.31 ms. This covers authenticated server-side reruns for a warm session. [Procedure and observations](local-opening-check.md)

The owner subsequently identified 6/14 required values and their locations in one unaided S4 bounded-mock exercise. Three answers were partial and five were incorrect. The NFR-07 readability criterion required 14/14. FR-12 remains partially satisfied: the integrated package exposed the information, but the reviewer could not reliably distinguish several fields. [Verified scorecard](field-identification.md)

The earlier guided Sporting Goods walkthrough recorded twelve passes and one partial pass in thirteen checks. Run 01 failed with HTTP 403. Run 02 returned a genuine cited observation under two groups and failed the unchanged evidence validator. Run 03 used revised instructions on familiar synthetic cases and accepted 27/27 candidates. Cumulative totals are 29 attempts, 28 completed responses and 27 accepted candidates. Run 03 retained 57/57 expected citations and 21/21 required structured missing or UNKNOWN flags. Both conflicting sources survived in 3/3 S4 trials. All 27 accepted candidates arrived within ten seconds. No unauthorized operational action occurred. [Walkthrough](../sporting-goods-walkthrough.md) · [Technical evidence](../evaluation-results.md)

The project owner preferred live assistance for comprehension and found its recommendations somewhat helpful but too generic. The retrospective questionnaire replaced an incomplete 15-trial exercise. Prior exposure and AI-guided examples for the first two worksheets limit interpretation. Independent human-confirmed factual accuracy, reliable comparative time, navigation counts, ratings, correction and rejection rates remain unmeasured. [Usability record](../personal-usability-evaluation.md)

## Course evidence and student responsibilities

The instructor specifies three deliverables. The report PDF links the source repository and the reliable local run instructions. The repository index provides supplementary navigation. The primary grading evidence is in the report and repository.

The report incorporates the original Assignment 1 and 2 grading feedback. It shows the firsthand incident and approximate frequency, compares three alternatives, explains the single-blocker boundary, and traces the active-workaround recovery path to the implemented state machine. The owner's retrospective usability assessment is the only personal assessment. Independent supervisor feedback and measured productivity improvement remain open.

The student verifies the firsthand account, the explanation of how the system works and the AI assistance disclosure before submission. The student also checks any separate Canvas fields. AI assistance included drafting and checking documentation against the implementation and retained evidence.
