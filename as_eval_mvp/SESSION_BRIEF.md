# Session Brief

## What This Project Is

This directory is a research-and-eval workspace for `AI Station` (`AS`).

`AS` is an independent hardware AI computer, not a simple SaaS agent. It can run on its own, use its own browser, connect to external services, and perform tasks without depending on the user's host machine.

## What We Are Trying To Achieve

The goal is to identify:

- which North America user profiles are best suited for `AS`
- which repeated, fragile, high-friction tasks in their workflow should be solved first
- how to convert those tasks into repeatable evaluations against the actual `AS` machine

In short:

- `profile` tells us who the user is
- `workflow` tells us how they work
- `scenario` tells us where AS should enter
- `case` tells us how to test it

## How To Continue The Work

Preferred project flow:

1. add or refine a `profile`
2. add or refine a matching `workflow`
3. add candidate opportunities in `scenarios/`
4. convert stable opportunities into `cases/*.json`
5. run `run_eval.py` against the real AS target

## Current AS Target

- host: `64.186.239.101`
- port: `22033`
- user: `operator`
- password auth is currently expected via local env var `AS_PASSWORD`

## Minimum Files To Read

If you are a new session, read these first:

1. [AGENT.md](/Users/a0000/vm-agent-control/as_eval_mvp/AGENT.md)
2. [README.md](/Users/a0000/vm-agent-control/as_eval_mvp/README.md)
3. [profile_scenario_matrix.md](/Users/a0000/vm-agent-control/as_eval_mvp/scenarios/profile_scenario_matrix.md)

Then inspect one example chain:

- [us_austin_solo_saas_founder.md](/Users/a0000/vm-agent-control/as_eval_mvp/profiles/us_austin_solo_saas_founder.md)
- [us_austin_solo_saas_founder_day.md](/Users/a0000/vm-agent-control/as_eval_mvp/workflows/us_austin_solo_saas_founder_day.md)
- [route_na_traffic_smoke.json](/Users/a0000/vm-agent-control/as_eval_mvp/cases/route_na_traffic_smoke.json)

## Current Profiles

- Austin solo SaaS founder
- Chicago iOS subscription app founder
- Denver Shopify app founder

## Current Executable Cases

- `ppt_techstyle_smoke`
- `route_na_traffic_smoke`

## Current Gap

Research artifacts are ahead of executable coverage.

Most important next step:

- convert profile-driven opportunities into new eval cases, especially support triage, overnight digest, Shopify incident watchtower, and App Store review clustering
