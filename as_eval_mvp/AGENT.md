# AGENT.md

This directory is the local research and evaluation harness for `AI Station` (`AS`), which should be treated as the upgraded successor to OpenClaw for testing purposes.

`AS` is not a simple SaaS agent. It is an independent hardware AI computer that can run on its own, use its own browser, connect to external services, and perform work without depending on the user's host machine.

## Scope

- Use this directory to define user-centered research artifacts and repeatable regression tests against AS.
- Primary workflow:
  1. Define a target user profile.
  2. Map that user's workflow.
  3. Identify repeated, fragile, or high-friction work that AS may solve.
  4. Convert stable scenarios into executable eval cases.
  5. Connect from the local Mac to AS over SSH.
  6. Execute a remote command on AS.
  7. Pull back one artifact.
  8. Run local rule-based checks.
  9. Generate `logs/` and `reports/`.

## Project Purpose

This project exists to answer three questions:

- who should `AS` serve first
- which repeated workflows should `AS` solve first
- how do we verify that `AS` can perform those workflows reliably

The project is not just a test runner. It is a pipeline:

- `profile` -> who the user is
- `workflow` -> how the user actually works
- `scenario` -> where AS can help
- `case` -> how to test that capability

## Target Host

- Product name: `AI Station`
- Short name: `AS`
- Default SSH target: `operator@64.186.239.101`
- Default SSH port: `22033`
- Remote home: `/home/operator`

When discussing this environment, prefer the name `AS`.

## Authentication

- Password auth is currently expected unless the user later sets up SSH keys.
- Local password env var:

```bash
export AS_PASSWORD='...'
```

- Do not write passwords into case files, scripts, logs, or reports.

## Project Layout

- `run_eval.py`: evaluation entrypoint
- `profiles/`: user profiles written from the end-user point of view
- `workflows/`: day or week workflows derived from profiles
- `scenarios/`: research notes and scenario inventories not yet converted into executable cases
- `cases/`: case definitions
- `artifacts/`: pulled artifacts from AS
- `logs/`: raw command output
- `reports/`: generated JSON/HTML reports

## Quick Start For A New Session

If another AI session needs to understand this project quickly, read these files first in this order:

1. `AGENT.md`
2. `README.md`
3. `scenarios/profile_scenario_matrix.md`
4. one representative file from each layer:
   - `profiles/us_austin_solo_saas_founder.md`
   - `workflows/us_austin_solo_saas_founder_day.md`
   - `cases/route_na_traffic_smoke.json`

After reading those files, the new session should understand:

- what `AS` is
- why this directory exists
- how research artifacts connect to executable evals
- how to continue adding profiles, workflows, scenarios, and cases

## Research Structure

Use this sequence when expanding product understanding:

1. `profiles/`: define who the user is
2. `workflows/`: map how that user actually works
3. `scenarios/`: identify where AS can help in that workflow
4. `cases/`: convert stable scenarios into executable evals

When writing user research artifacts:

- prefer the user's point of view over AS feature language
- separate direct facts from inferred traits
- highlight repeated, low-risk, high-friction work first

## Case Authoring Rules

- Every new test should live in `cases/` as a standalone JSON file.
- Keep `case_id` stable and descriptive.
- Prefer smoke-test style checks first, then add stricter assertions later.
- Prefer structured JSON artifacts for agent features such as:
  - route planning
  - search and synthesis
  - scheduling
  - task planning
- Use `.pptx` only when the user explicitly wants slide-generation validation.

## JSON Artifact Guidance

For agent capabilities like North America routing with maps and traffic, prefer a JSON artifact shaped like:

```json
{
  "request": {
    "origin": "Seattle, WA",
    "destination": "Bellevue, WA",
    "region": "north_america"
  },
  "result": {
    "summary": {
      "recommended_route": "I-90 E",
      "eta_minutes": 24,
      "distance_km": 18.4,
      "traffic_level": "moderate"
    },
    "routes": [
      {
        "name": "I-90 E",
        "duration_minutes": 24,
        "traffic_notes": "Downtown approach is slower than normal."
      }
    ]
  }
}
```

Recommended fields:

- request context
- chosen route
- ETA
- distance
- traffic rationale
- alternate routes when available

## Operating Rules

- Prefer minimal, deterministic remote commands.
- Keep remote outputs machine-readable when possible.
- Do not assume AS state is clean; inspect before changing remote files.
- Do not delete unrelated files on AS.
- If a case needs a helper script on AS, document its path clearly in the case.
- If the user asks for exploratory testing, first discover what exists on AS, then codify findings into repeatable cases.

## Reporting Expectations

- Reports should clearly show:
  - whether the remote command succeeded
  - whether the artifact was pulled
  - which checks passed or failed
  - the raw command output tail
- Favor simple rule checks first over subjective scoring.

## Current Gaps

Known limitations in this MVP:

- single-case execution only
- one artifact per case
- no LLM judge
- no batch summary
- no remote environment bootstrap

These are acceptable for now; keep the harness simple unless the user asks to expand it.
