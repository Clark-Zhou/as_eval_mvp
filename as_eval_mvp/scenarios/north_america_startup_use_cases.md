# AS Use Cases For North America Startup Teams

This note lists practical `AI Station` (`AS`) usage scenarios for North America founders and lean operating teams.

These scenarios are inferred from recent SMB and go-to-market AI adoption reports, especially where small teams are using AI to compress headcount-heavy work in support, sales, marketing, back office, and operations. They are not a claim that every company wants the same product surface; they are a prioritized scenario inventory for product testing and eval design.

## Ideal Early User Profile

AS looks most relevant for teams with these traits:

- founder-led or manager-led operations
- under 50 employees
- high coordination load, low process maturity
- frequent repeatable workflows across email, documents, forms, CRM, and web tools
- strong need to save time rather than build internal tooling

## Priority Scenario Inventory

### 1. Founder Inbox And Daily Prioritization

Problem:
Founders and small leadership teams drown in email, Slack, calendar changes, investor messages, and customer escalations.

What AS can do:

- triage inbound messages
- group items by urgency and topic
- draft replies
- build a daily action queue
- surface blockers, deadlines, and follow-ups

Why this fits lean teams:
This is constant, high-frequency work with low leverage when done manually.

Testable artifact ideas:

- `json` summary of urgent items, suggested replies, and next actions
- calendar proposal for the day

### 2. Customer Support Triage Agent

Problem:
Small teams cannot staff support around the clock, but fast responses still matter for retention.

What AS can do:

- classify tickets
- answer simple requests from help-center content
- escalate billing, outage, or refund issues
- draft responses with tone and SLA awareness

Why this fits lean teams:
Support is one of the clearest early agent use cases and usually has structured inputs and measurable outcomes.

Testable artifact ideas:

- ticket routing JSON
- reply drafts
- escalation labels

### 3. Sales Lead Qualification And Follow-Up

Problem:
Founders and early sales hires lose pipeline because inbound leads are not qualified or followed up consistently.

What AS can do:

- enrich company and contact context
- score fit
- recommend next step
- draft outbound follow-ups
- prepare founder call briefs

Why this fits lean teams:
Early-stage pipeline is small enough to inspect but important enough to justify automation.

Testable artifact ideas:

- lead scorecard
- follow-up email drafts
- call brief with account summary

### 4. Marketing Content Repurposing

Problem:
Small teams need continuous content output but usually have only one marketer or founder time.

What AS can do:

- turn one webinar, memo, launch note, or customer story into many channel-specific assets
- draft landing page copy
- draft email and social variants
- maintain consistent positioning

Why this fits lean teams:
The same source material must be stretched across channels with little editorial bandwidth.

Testable artifact ideas:

- multi-channel content package
- campaign brief
- landing page copy set

### 5. Route Planning For Field Visits And Meetings

Problem:
Teams doing field sales, site visits, pop-up retail, service ops, or multi-meeting founder travel need practical route decisions, especially in North American metro regions.

What AS can do:

- plan routes based on map distance and traffic
- recommend departure times
- reorder stops
- flag schedule risk
- provide alternates when traffic worsens

Why this fits lean teams:
This is a concrete and defensible agent task with measurable outputs and direct time savings.

Testable artifact ideas:

- route recommendation JSON
- ETA and traffic summary
- ordered meeting plan

### 6. SOP Copilot For Repetitive Back-Office Tasks

Problem:
Small companies often have fragile processes for refunds, onboarding, invoice follow-up, vendor setup, and compliance reminders.

What AS can do:

- read internal SOP notes
- execute checklist-like workflows
- draft standard messages
- collect missing information
- produce completion logs

Why this fits lean teams:
This work is repetitive, error-prone, and usually spread across non-specialists.

Testable artifact ideas:

- step-by-step execution log
- checklist completion report
- exception summary

### 7. Recruiting Coordinator For Small Teams

Problem:
Hiring overhead is large even when the company is only hiring a few people.

What AS can do:

- screen inbound applications
- schedule interviews
- draft candidate updates
- summarize interview feedback
- maintain a hiring tracker

Why this fits lean teams:
Founders and hiring managers often coordinate this manually across email and calendars.

Testable artifact ideas:

- ranked candidate summary
- interview scheduling plan
- candidate communication drafts

### 8. Finance Ops Assistant

Problem:
Lean teams often have weak finance ops and inconsistent collections, invoice tracking, and expense review.

What AS can do:

- summarize overdue invoices
- draft payment reminders
- categorize expense anomalies
- prepare month-end handoff notes

Why this fits lean teams:
The pain is high, dedicated staffing is low, and workflows are structured enough for automation.

Testable artifact ideas:

- receivables summary
- collections outreach drafts
- month-end finance memo

### 9. CRM Hygiene And Pipeline Cleanup

Problem:
Early teams let CRM data decay quickly, which hurts forecasting and follow-up.

What AS can do:

- detect stale opportunities
- fill missing fields from recent notes
- suggest stage changes
- summarize pipeline risk

Why this fits lean teams:
Nobody owns CRM hygiene full-time, but bad data creates immediate downstream damage.

Testable artifact ideas:

- pipeline cleanup report
- suggested field updates
- risk summary

### 10. Partner And Vendor Coordination

Problem:
Founders spend too much time managing agencies, freelancers, suppliers, and channel partners.

What AS can do:

- summarize threads
- track commitments and deadlines
- draft nudges
- compare quotes and deliverables

Why this fits lean teams:
External coordination creates fragmentation and missed follow-ups.

Testable artifact ideas:

- partner status digest
- deadline tracker
- quote comparison table

### 11. Customer Research And Voice-Of-Customer Synthesis

Problem:
Small teams collect customer notes everywhere but rarely synthesize them into product insight.

What AS can do:

- cluster interview notes
- extract recurring objections
- summarize feature requests
- draft product insight briefs

Why this fits lean teams:
This creates leverage for roadmap and messaging without hiring a dedicated research function.

Testable artifact ideas:

- VOC theme summary
- objection taxonomy
- product feedback memo

### 12. Board, Investor, And Weekly Update Drafting

Problem:
Founder updates take too much time and often require pulling data from many fragmented sources.

What AS can do:

- gather KPI snippets
- draft weekly updates
- summarize wins, risks, asks, and metrics
- tailor versions for internal team, board, and investors

Why this fits lean teams:
This is recurring communication work with high value and predictable structure.

Testable artifact ideas:

- weekly update draft
- board memo outline
- investor status digest

## Most Promising Initial AS Eval Tracks

If the goal is to find strong early AS value with clear evalability, start here:

1. customer support triage
2. route planning with traffic context
3. founder inbox prioritization
4. sales lead qualification
5. SOP execution for back-office workflows

These are strong because the input and output shapes are constrained enough to evaluate, while still matching real pain in lean teams.

## Suggested Conversion Path To Executable Cases

- `route_na_traffic_smoke`
- `support_ticket_triage_smoke`
- `founder_inbox_digest_smoke`
- `lead_qualification_smoke`
- `invoice_followup_smoke`

Each case should define:

- business context
- input payload
- remote command on AS
- expected artifact format
- concrete rule checks

## Source Notes

These priorities are based on recent public material about SMB AI adoption and agent usage. The scenario ranking above is an inference from those sources, not a direct vendor ranking.

- QuickBooks: U.S. small businesses increasingly use AI regularly and report time savings and productivity gains. https://quickbooks.intuit.com/r/ai/ai-used-by-us-small-businesses/
- Salesforce: SMBs using AI report stronger growth and use AI across sales, marketing, service, and operations. https://www.salesforce.com/news/stories/smb-growing-with-ai/
- Salesforce Agentic Enterprise Index: customer service, internal productivity, and sales are leading agent investment areas. https://www.salesforce.com/news/stories/agentic-enterprise-index/
- Salesforce State of Marketing: teams are under pressure to deliver more personalized, scalable engagement. https://www.salesforce.com/resources/research-reports/state-of-marketing/

## Notes For Future Expansion

- Split this file later by persona:
  - founder
  - operations lead
  - GTM lead
  - field operator
- Add a scoring column later:
  - frequency
  - pain severity
  - evalability
  - monetization fit
- Promote stable scenarios into `cases/` only after the input and artifact contract is clear.
