
# Phase 6B supervisor dashboard

The dashboard brings the reported blocker, workflow state, approved owner and approved next action into one case overview. The same page contains original evidence, exception flags, the current candidate, supervisor controls and history. On smaller screens, the overview stacks vertically and its section links wrap.

## Reading and reviewing a case

- **Recorded evidence.** Each case numbers its original sources in record order. A flag or candidate citation jumps to the corresponding source card, where the note, timestamp, submitter and material status are visible. Source details retain the stored identifier. Conflicting observations remain individually accessible even when the candidate gives one record less prominence.
- **Uncertainty and CANDIDATE information.** The dashboard identifies the scope of structured missing-field checks. For a current bounded candidate, it displays the validated clarification questions, review recommendations and selected observations. Questions about a specific recorded flag link to that flag's cited sources. The general source-context question carries no inferred citation. The canonical candidate details retain the recorded values and exact proposed next step. The interface labels provider provenance, prior evaluation, stale context and generation failure.
- **Human authority.** Candidate evaluation and operational review have distinct forms and submit actions. Selecting a review outcome or transition updates the visible fields. Workaround activation exposes the inspection evidence selector and the supervisor's safety note. Reassignment exposes destination, return condition and local-work context. Rejected and unresolved operational reviews accept a rationale and supporting evidence. The existing transactional services make the authorization and evidence decisions at submission.
- **History.** Human decisions, candidate versions and audit events have distinct chronological views, newest first. Review details include the original rationale, citations and stored candidate snapshot where applicable. Version history shows provider, generation time, freshness and whether a reviewer evaluated it. Audit records show actor, time and state change.

## Implementation and scope

The active supervisor path is in `coordinator/workbench.py`. Shared read-only views and responsive styles are in `coordinator/dashboard.py` and `coordinator/dashboard.css`. The application entry point uses the same record presentation for the other operational roles. A previously unreachable duplicate supervisor form was removed. Generated and recorded text is escaped in custom HTML. Evidence links use local numeric destinations.

Codex implemented the interface and assisted with automated verification. The evaluation inputs, archived candidate outputs, prompt, validators, permissions, persistence and operational state machine retain their previous versions. The archived outputs used in display tests are offline fixtures. The fresh browser checks use a temporary synthetic database and the deterministic bounded mock. This phase collected no new human timing or usability ratings. [Verification record](validation.md)

## Screenshots from the synthetic browser walkthrough

[Desktop case overview](images/phase6b-desktop.png) · [Phone-width case overview](images/phase6b-phone.png) · [Conflicting evidence in candidate review](images/phase6b-candidate.png)
