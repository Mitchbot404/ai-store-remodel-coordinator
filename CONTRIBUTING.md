# Contributing

Trace a proposed change to a requirement in the [Solution Design Report](docs/portfolio/solution-design-report.pdf). Describe the workflow it affects, the expected behavior and the evidence a reviewer can use to check it.

## Operational authority

Associates submit task and blocker information. Stocking/support supplies source-linked material updates. Supervisors/managers evaluate candidates and approve consequential operational decisions. The technical/system owner has no operational approval authority. Enforce these boundaries in the service layer as well as in the interface.

Preserve original observations, conflicting evidence, explicit unknowns, candidate provenance and audit history. Candidate generation and evaluation must leave operational state, approved ownership and approved next action under separate human control. Keep manual review available when generation fails.

## Data and testing

Use synthetic cases, temporary test databases and local disposable accounts. Keep credentials, session data, private databases, raw provider journals, personal worksheets and employer information out of commits and issue reports. Use the deterministic demo for routine verification. [Setup and demo](README.md#run-the-synthetic-demo-on-windows)

Run `python -m pytest -q` in the project virtual environment and `git diff --check` before proposing a change. Exercise the affected role, failure path and approval gate when relevant. Record which checks ran and their actual outcomes.

## Documentation and evidence

Update the README or demonstration guide when setup or observable behavior changes. Explain changes to permissions, schema, transitions or validation rules and identify their regression coverage. Preserve dated phase records, frozen references and original evaluation outcomes, including failures. Label new observations with their conditions and scope. [Validation history](docs/validation.md) · [License](LICENSE)
