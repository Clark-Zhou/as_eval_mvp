# Workflow: Denver Shopify App Founder Day

## User

- Profile: [us_denver_shopify_app_founder.md](/Users/a0000/vm-agent-control/as_eval_mvp/profiles/us_denver_shopify_app_founder.md)
- Business: solo founder running a Shopify app for merchant operations

## Why This Workflow Matters

This user lives inside operational risk. The day is driven by merchant issues, platform changes, and configuration-specific failures. The highest-value AS role here is not autonomous action, but reliable first-pass investigation and noise reduction.

## Typical Day

### 07:30 - 09:30 Incident And Support Scan

What the user does:

- checks support inbox, alerts, logs, and merchant complaints
- looks for failed syncs, missed automations, duplicate messages, or webhook anomalies
- identifies whether a live merchant workflow is at risk

What is really happening:

- deciding whether the day starts with planned work or emergency response

Repeated tasks:

- issue severity triage
- cross-checking evidence across tools
- reconstructing likely merchant state

AS insertion points:

- incident watchtower
- high-priority case summaries
- first-pass severity classification

### 09:30 - 12:30 Investigation And Containment

What the user does:

- compares tickets, logs, screenshots, and merchant configuration history
- reproduces problems
- decides what to tell affected merchants

What is really happening:

- trying to reduce merchant pain fast without making the wrong diagnosis

Repeated tasks:

- translating vague support requests into technical questions
- checking the same setup patterns repeatedly
- packaging evidence for action

AS insertion points:

- support thread summarization
- merchant configuration checklist generation
- incident evidence rollups

### 12:30 - 14:00 Merchant Communication Window

What the user does:

- replies to merchants
- asks for missing context
- explains workaround steps
- follows up on partially resolved cases

What is really happening:

- maintaining trust while still investigating

Repeated tasks:

- response drafting
- evidence-based next-step suggestions
- escalation sorting

AS insertion points:

- draft replies with cited evidence
- merchant follow-up packaging
- missing-context request drafts

### 14:00 - 17:30 Product And Listing Improvement

What the user does:

- fixes onboarding gaps
- updates app listing and help content
- reviews competitor positioning
- addresses patterns discovered through support

What is really happening:

- turning support pain into product hardening

Repeated tasks:

- recurring issue detection
- listing and help-doc refresh
- prioritizing reliability work over nice-to-have features

AS insertion points:

- pattern detection across incidents
- help-doc update briefs
- onboarding gap summaries

### 17:30 - 19:00 Cleanup And Watch Setup

What the user does:

- verifies merchant follow-ups
- checks if incidents are actually contained
- reviews contractor tasks
- prepares for overnight monitoring

What is really happening:

- trying to avoid waking up to preventable merchant damage

Repeated tasks:

- closure verification
- checklist-driven follow-up
- monitoring handoff

AS insertion points:

- end-of-day risk digest
- unresolved-issue summary
- contractor QA checklist

## Best AS Opportunities

- reduce repeated investigation browsing
- consolidate merchant case context before the founder reads it
- detect recurring issue patterns across merchants
- draft careful replies without touching live merchant settings

## Candidate Scenarios To Convert Later

- shopify_incident_watchtower
- merchant_case_summary
- recurring_issue_pattern_digest
- merchant_followup_draft
- onboarding_gap_rollup
