# Local demonstration

Use a new PowerShell window on Windows with Git and Python 3.11 or later. Run from a directory where you can create a checkout. Install the dependencies before presenting. The application binds to localhost. The demonstration uses a bounded deterministic mock and synthetic records. It requires no model credential.

```powershell
git clone https://github.com/Mitchbot404/ai-store-remodel-coordinator.git
cd ai-store-remodel-coordinator
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -q
$env:CANDIDATE_PROVIDER = 'mock_bounded'
$env:OPENAI_LIVE_ENABLED = 'no'
$env:REMODEL_DB = Join-Path (Get-Location) ('data/demo-' + [guid]::NewGuid() + '.sqlite3')
.\.venv\Scripts\python.exe create_demo.py $env:REMODEL_DB
.\.venv\Scripts\python.exe -m streamlit run app.py
```

At the hidden prompt, choose a disposable password of at least 12 characters. Open http://127.0.0.1:8501 or the local address printed in the console. Sign in as **SUPERVISOR** with that password. The seeder creates S1–S5 and refuses to overwrite an existing database. For a fresh rehearsal, stop with Ctrl+C and repeat from the line that assigns a new database path. The first generated version number and the timestamps depend on the database.

| Step | Action | What to show and say |
| --- | --- | --- |
| 1. Establish the blocker | Select the S1 fixture truck delay in **View task**. Read the overview and open an original source. | “The recorded state is BLOCKED and material is DELAYED. The task has no approved owner yet. The report and its timestamp survive any later summary.” |
| 2. Generate a proposal | Select **Generate CANDIDATE summary**. Read a clarification question, a review recommendation and a numbered citation. | “This run is a deterministic mock. Its questions direct attention to evidence. Generating the package did not change the state, owner or approved action.” |
| 3. Evaluate the candidate | Under **Evaluate this candidate**, choose UNRESOLVED. Enter “Need a confirmed delivery time” as the evaluation rationale. Select a supporting shipment source and record the candidate evaluation only. | “This records my judgment about the candidate. The operational record still says BLOCKED.” |
| 4. Record a human decision | Under **Supervisor decision**, choose APPROVED and UNDER_REVIEW. Set owner to “Remodel team” and next action to “Request a confirmed arrival time”. Give the rationale “The delay is documented and the arrival time needs confirmation”. Select a supporting shipment observation and choose **Record human review**. | “Now the supervisor has changed the state. The overview names the owner and next action. The previous candidate is stale because its context changed.” |
| 5. Inspect the history | Open **Human decisions**, **Candidate versions** and **Audit events**. Inspect the evaluation and the operational transition. | “The record identifies who reviewed the evidence, when they acted and which state changed. The earlier source and candidate version are still traceable.” |
| 6. Show the exception | Switch to S4, generate a candidate and follow the conflict citations for MISSING and ARRIVED. Open **Generation options**, enable simulated failure and generate again. | “Both observers remain on the record. A simulated failure produces an error, leaves the existing candidate available, and preserves manual supervisor review.” |

For the archived live comparison, open [Run 03 results](../../evaluation/results/live-run-03.json) or the [technical findings](../evaluation-results.md). Label this evidence as saved output from the earlier pinned model run. The local demo generates no new live result.

The original Final Project brief accepts a reliable local run path. If the instructor separately requests a recording, rehearse using a fresh database, sign in before starting capture, record only the synthetic application window, narrate steps 1–6, and play back the recording to verify legibility and absence of secrets before sharing. The student delivers the presentation and submits the approved files.
