# AI-Assisted Store Remodel Issue and Material Readiness Coordinator

When a fixture shipment misses its delivery window, the next shift needs to know what is missing, who is following up and which temporary changes will need to be reversed. This CEN 4010 prototype keeps the original observations, open questions and supervisor-approved action together on one remodel task.

**[Final Solution Design Report (PDF)](docs/portfolio/solution-design-report.pdf) · [Run the local demonstration](docs/portfolio/demo.md) · [Project portfolio](docs/portfolio/README.md)**

![Phase 6B supervisor dashboard showing a synthetic fixture delay, its recorded state, approved owner and next action](docs/images/phase6b-desktop.png)

## What a reviewer can do

- **Record a blocker.** An associate can create a task and attach an observation. Stocking/support can add shipment evidence. Contradictory observations retain their individual sources and timestamps.
- **Inspect the case.** The dashboard brings the current state, missing information, conflicts, timing flags and approval history into one view. A supervisor can follow a candidate's citation back to the original observation.
- **Evaluate a suggestion and make a decision separately.** A supervisor can correct or reject a candidate while the blocker stays open. An operational change requires a separate supervisor submission with supporting evidence. The audit records the decision and state change.

## Run the synthetic demo on Windows

Use PowerShell with Git, the Python launcher (`py`) and Python 3.11 or later. Dependency installation requires internet access. The seeded demonstration runs on localhost with a deterministic mock and requires no API key or paid requests.

```powershell
git clone https://github.com/Mitchbot404/ai-store-remodel-coordinator.git
cd ai-store-remodel-coordinator
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt

$env:CANDIDATE_PROVIDER = 'mock_bounded'
$env:OPENAI_LIVE_ENABLED = 'no'
$env:REMODEL_DB = Join-Path (Get-Location) ('data/demo-' + [guid]::NewGuid() + '.sqlite3')
.\.venv\Scripts\python.exe create_demo.py $env:REMODEL_DB
.\.venv\Scripts\python.exe -m streamlit run app.py
```

At the setup prompt, choose a disposable password of at least 12 characters. Open [the local app](http://127.0.0.1:8501) and sign in as `SUPERVISOR` with that password. Start with **S1** to trace a delayed shipment through human approval. Switch to **S4** to inspect two conflicting sources and try simulated provider failure. The five seeded scenarios share the new local database. To start over, stop Streamlit with Ctrl+C and rerun from the line that assigns a new database path. [Step-by-step demo and expected results](docs/portfolio/demo.md)

Run the complete offline suite from the repository root in a **new PowerShell window** after installation. The tests use temporary synthetic databases and test providers.

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

## Architecture and authority

The Python/Streamlit interface calls authenticated services in `coordinator/`. The operational store checks the role, evidence and permitted state transition before writing a decision and its audit events together in SQLite. Deterministic exception checks flag incomplete, conflicting or overdue cases for review. Only the supervisor/manager role can approve ownership, next actions, workarounds, reassignment, resolution or completion. The technical/system owner has no operational approval authority. [Workflow controls](docs/phase2.md) · [Completed Phase 6B dashboard](docs/phase6b.md)

The optional candidate service passes bounded case context to a provider. Validation checks the returned selections against eligible evidence and renders cited information locally. Candidate versions are stored separately from operational records. A changed case makes an earlier candidate stale, and provider failure leaves manual review available. In the demo, `mock_bounded` selects evidence and review questions deterministically. The live figures below come from previously recorded GPT-5.4 mini requests on synthetic cases. [AI evaluation evidence](docs/evaluation-results.md)

## Final validation

| Check | Observed result |
| --- | --- |
| Offline regression suite | 216 tests passed. [Final verification](docs/portfolio/verification.md) |
| Archived live evaluation | Run 03 validated 27/27 candidates. Across three runs there were 29 API attempts, 28 completed responses and 27 accepted candidates. Run 01 returned HTTP 403. Run 02 repeated a genuine source ID and failed validation. [Run evidence](docs/evaluation-results.md) |
| Local record opening | 20/20 warm server-side case openings returned the correct dashboard within three seconds. The measurement excludes browser painting and human review time. [Procedure and timings](docs/portfolio/local-opening-check.md) |
| Prompt-free field identification | The owner identified 6/14 fields with both the correct value and location on one S4 mock candidate. The 14/14 target was missed. [Verified scorecard](docs/portfolio/field-identification.md) |
| Personal usability | The owner preferred live assistance for understanding the case and found the recommendations too generic. The retrospective questionnaire leaves comparative productivity and human-confirmed semantic accuracy unmeasured. [Owner's observations](docs/personal-usability-evaluation.md) |

## Scope and limitations

The prototype supports one blocker per task, with multiple observations, candidate versions and review decisions. A candidate can direct attention to evidence or suggest a clarification. Fixture safety and operational approvals remain human decisions. Structured checks can miss uncertainty expressed only in free text.

Use synthetic records only. The app binds to loopback, keeps accounts and sessions local, and trusts the machine administrator. It has no enterprise identity integration, MFA, login throttling or per-project access isolation. Local databases, credentials and personal worksheets belong outside version control. [Source on GitHub](https://github.com/Mitchbot404/ai-store-remodel-coordinator) · [Contribution guidance](CONTRIBUTING.md) · [License](LICENSE)
