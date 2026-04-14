# Scenarios

This directory stores product and evaluation scenario inventories for `AI Station` (`AS`).

Purpose:

- capture promising AS usage scenarios before they become executable eval cases
- keep product-facing research separate from `cases/`
- make it easier to turn scenario ideas into repeatable tests later

Suggested flow:

1. Start with a scenario note in this directory.
2. Narrow it into a concrete task, input, and expected artifact.
3. Convert stable scenarios into `cases/*.json`.

Current files:

- `north_america_startup_use_cases.md`: initial scenario inventory for North America startup and SMB users with lean teams
- `profile_scenario_matrix.md`: maps current profiles to candidate AS scenarios and future eval cases
