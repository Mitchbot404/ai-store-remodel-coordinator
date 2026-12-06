# Final application verification

December 5, 2026. The application under test was commit `ddbe975f61d161e21773bcf95f32ab6070e0a7d3`. The final packaging changes concern documentation and presentation assets.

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

The earlier guided Sporting Goods walkthrough recorded twelve passes and one partial pass in thirteen checks. Run 01 failed with HTTP 403. Run 02 returned a genuine cited observation under two groups and failed the unchanged evidence validator. Run 03 used revised instructions on familiar synthetic cases and accepted 27/27 candidates. Cumulative totals are 29 attempts, 28 completed responses and 27 accepted candidates. Run 03 retained 57/57 expected citations and 21/21 required structured missing or UNKNOWN flags. Both conflicting sources survived in 3/3 S4 trials. All 27 accepted candidates arrived within ten seconds. No unauthorized operational action occurred. [Walkthrough](../sporting-goods-walkthrough.md) · [Technical evidence](../evaluation-results.md)

The project owner preferred live assistance for comprehension and found its recommendations somewhat helpful but too generic. The retrospective questionnaire replaced an incomplete 15-trial exercise. Prior exposure and AI-guided examples for the first two worksheets limit interpretation. Independent human-confirmed factual accuracy, reliable comparative time, navigation counts, ratings, correction and rejection rates remain unmeasured. [Usability record](../personal-usability-evaluation.md)

## Course evidence and student responsibilities

The Final Project brief calls for an updated report, GitHub repository, running prototype and final presentation with portfolio evidence. The portfolio indexes all four and uses the permitted local-demo route. The report traces Assignment 2 requirements to implementation evidence and identifies design changes. First-hand field experience supports problem reality. Independent stakeholder discovery and measured productivity improvement remain evidence gaps.

The owner reviews and personalizes the report's demonstration description, confirms the first-person material and speaker notes, delivers the presentation and handles submission. The available brief specifies no presentation time, slide count, report page limit, recording requirement or ZIP rule. Separate instructor feedback and final-project checkpoint submissions could not be independently identified in the available materials. Assignment 2's feedback-response summary is secondary evidence.

AI assistance included preparing the final drafts and checking code paths, test outcomes and source traceability. Personal judgments in the report derive from previously recorded owner feedback.
