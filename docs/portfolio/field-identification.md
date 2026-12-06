# Could the reviewer identify the fields without the prompt?

**6 of 14 fields earned credit.** The worksheet required the correct value (or an identifying excerpt) and its dashboard location for every field. The 14/14 target was missed. Three responses identified part of the requested value or omitted the location. Five identified a different field. Neither group earns strict credit.

The project owner reported completing one unaided exercise on December 6, 2026 using synthetic S4 and a bounded deterministic mock. Verification matched the submitted task ID to its blocker, all original sources and the candidate history. Candidate 4 was the latest of four versions. Its saved snapshot and context hash matched the operational case, and no review decision existed. Both local SQLite files were opened read-only and their content hashes were unchanged after inspection. Dashboard locations were checked against the [case view](../../coordinator/dashboard.py) and [candidate and history views](../../coordinator/workbench.py). The original answers are retained separately in the student's local supplementary folder.

| # | Requested field | Assessment | What the saved case and dashboard established |
| ---: | --- | --- | --- |
| 1 | Task identifier | Correct | The submitted ID matched the saved task. **Task and blocker details** displays it. |
| 2 | Blocker identifier | Incorrect | “Synthetic fixture exception” was the blocker **type**. The distinct blocker ID appeared in the same section. |
| 3 | Supported status | Partial | MISSING correctly identified recorded material status. The candidate's supported status also contained BLOCKED, the approved fields and both observations. The response pointed to the blocker details rather than identifying the candidate status in **Candidate details and source citations**. |
| 4 | Candidate review state | Incorrect | UNRESOLVED was the blocker's review state. The candidate package carried CANDIDATE, identified by the **CANDIDATE review** section. |
| 5 | Cited original sources | Partial | The three submitted IDs matched the blocker's list, including both conflicting records. The candidate cited four sources, including the initial task observation. Its complete set appeared as links in **Candidate details and source citations**. |
| 6 | Missing fields | Correct | The saved list was empty. “None recorded” was the displayed value in **Candidate details and source citations**. |
| 7 | Conflict | Correct | The description and both cited IDs matched the saved conflict in **Candidate details and source citations**. The candidate called for supervisor reconciliation. |
| 8 | Uncertainty note | Incorrect | The response located exception flags. The separate note in **CANDIDATE review** explained that recorded values lack independent verification, UNKNOWN remains unknown, conflicts need human review and the candidate grants no approval. |
| 9 | Candidate next step | Incorrect | The named section did contain the step. Its value asked an authorized supervisor to reconcile the conflicting updates before deciding. “Unassigned” described an operational field. |
| 10 | Generation timestamp | Incorrect | 04:21:16 UTC was the blocker report time. Candidate 4 was generated at 13:32:17 UTC, displayed to seconds in the candidate header and history. The correct time supplied under item 14 was scored only there. |
| 11 | Open clarification questions | Correct | All three questions matched the stored codes rendered in **CANDIDATE review**: check source context, ask what evidence would reconcile the conflict, and verify delay and target timing. |
| 12 | Approved owner | Correct | The candidate's supported status displayed UNASSIGNED in **Candidate details and source citations**. No operational approval existed. |
| 13 | Approved next action | Partial | The candidate snapshot also held UNASSIGNED for approved next action. The submitted answer did not establish its location. |
| 14 | Most recent relevant history | Correct | **Case history** showed version 4, bounded mock, current context and awaiting review. The latest operational audit entry independently matched the reported source addition, actor, BLOCKED state and Source 4 at the displayed time. |

## Interpretation

The strict subtotal was 3/10 candidate-package fields and 3/4 additional workbench fields. A correct section alone earned no credit when the response named a different field's value.

**NFR-07:** The prompt-free identification criterion failed for this reviewer and case. The earlier 27/27 technical summary-length checks retain their own result. **FR-12:** The integrated package, history and citations were present. The human readability component missed its target, so FR-12 is partially satisfied at the tested scope.

The reviewer found the conflict, open questions and history, yet mixed the blocker's type, review state, material status and report time with candidate-level fields. The blocker's citations also looked like a complete answer until compared with the candidate's fourth citation. These observations suggest testing adjacent labels for blocker versus candidate fields, an explicit candidate source count, and clearer separation of the uncertainty note, proposed step and approved action.

This was one familiar scenario, one project-owner reviewer and one mock version. The inspection verifies field values and reported locations. It cannot reconstruct the reviewer's navigation or independently observe the unaided session. The preliminary assessment and later explanations supplied no qualifying answers. The result measures field identification in this exercise. It supplies no estimate of productivity, live-model semantic accuracy or performance for other supervisors.
