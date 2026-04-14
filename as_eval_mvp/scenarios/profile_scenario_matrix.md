# Profile Scenario Matrix

This file connects user profiles to workflow-derived scenario opportunities and current eval coverage.

## Current Profiles

### 1. Austin Solo SaaS Founder

- Profile: [us_austin_solo_saas_founder.md](/Users/a0000/vm-agent-control/as_eval_mvp/profiles/us_austin_solo_saas_founder.md)
- Workflow: [us_austin_solo_saas_founder_day.md](/Users/a0000/vm-agent-control/as_eval_mvp/workflows/us_austin_solo_saas_founder_day.md)
- Best-fit AS roles:
  - overnight digest
  - support triage
  - user feedback synthesis
  - trial qualification
  - failed payment follow-up
- Candidate case IDs:
  - `founder_overnight_digest_smoke`
  - `support_ticket_triage_smoke`
  - `trial_qualification_smoke`
  - `failed_payment_followup_smoke`

### 2. Chicago iOS Subscription Founder

- Profile: [us_chicago_ios_subscription_founder.md](/Users/a0000/vm-agent-control/as_eval_mvp/profiles/us_chicago_ios_subscription_founder.md)
- Workflow: [us_chicago_ios_subscription_founder_day.md](/Users/a0000/vm-agent-control/as_eval_mvp/workflows/us_chicago_ios_subscription_founder_day.md)
- Best-fit AS roles:
  - app health digest
  - review and refund clustering
  - response drafting
  - competitor listing watch
  - screenshot brief generation
- Candidate case IDs:
  - `ios_overnight_health_digest_smoke`
  - `app_store_review_cluster_smoke`
  - `refund_reason_digest_smoke`
  - `competitor_listing_watch_smoke`

### 3. Denver Shopify App Founder

- Profile: [us_denver_shopify_app_founder.md](/Users/a0000/vm-agent-control/as_eval_mvp/profiles/us_denver_shopify_app_founder.md)
- Workflow: [us_denver_shopify_app_founder_day.md](/Users/a0000/vm-agent-control/as_eval_mvp/workflows/us_denver_shopify_app_founder_day.md)
- Best-fit AS roles:
  - incident watchtower
  - merchant case summarization
  - recurring issue detection
  - merchant follow-up drafting
  - onboarding gap rollup
- Candidate case IDs:
  - `shopify_incident_watchtower_smoke`
  - `merchant_case_summary_smoke`
  - `recurring_issue_pattern_smoke`
  - `merchant_followup_draft_smoke`

## Current Executable Coverage

Implemented cases today:

- `ppt_techstyle_smoke`
- `route_na_traffic_smoke`

Gap:

- current executable coverage is still behind the research layer
- most profile-driven scenarios are identified but not yet converted to `cases/*.json`

## Suggested Next Conversion Order

1. `support_ticket_triage_smoke`
2. `founder_overnight_digest_smoke`
3. `shopify_incident_watchtower_smoke`
4. `app_store_review_cluster_smoke`
5. `route_na_traffic_smoke` refinement for a more realistic field-ops persona
