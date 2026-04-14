# Cases

This directory stores executable evaluation cases for `AI Station` (`AS`).

Cases belong here only after they have already been grounded in:

1. a user `profile`
2. a concrete `workflow`
3. a stable `scenario`

Current cases:

- `ppt_techstyle_smoke.json`
- `route_na_traffic_smoke.json`

Case design rule:

- prefer one clear task and one artifact per case
- prefer structured JSON outputs for agent workflows
- keep checks simple, explicit, and regression-friendly
