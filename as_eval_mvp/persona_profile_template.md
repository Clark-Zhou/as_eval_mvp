# Persona Profile Template

> File purpose:
> This file is a reusable prompt-and-output template for generating product-ready user profiles.
> It is designed to work across sessions.
> Give this file to another session, plus a target user description, and the model should produce the same style of output used here:
> a balanced profile with controlled first-person immersion, third-person calibration, workflow handoff, and product-fit analysis.

## When To Use This File

Use this template when you want to generate a reusable user profile for product research, workflow analysis, scenario discovery, or opportunity testing.

This template is optimized for:

- North America-based target users
- workflow-heavy jobs or roles
- products that reduce repetitive, brittle, cross-tool work
- profile creation that must balance:
  - first-person lived experience
  - third-person research discipline
  - product opportunity judgment

## How To Use In Another Session

1. Provide this file to the model.
2. Add the target user description and any product context.
3. Ask the model to follow the `Reusable Generation Prompt` exactly.

You can use the prompt block below as-is.

---

## Reusable Generation Prompt

Copy the block below into a new session and fill in the placeholders.

```text
You are generating a reusable product-research persona.

Your job is not to write a generic marketing persona and not to write a pure external research report.
Your job is to create a balanced, testable user profile that can later feed workflow, scenario, and eval-case design.

The profile must have four layers:

1. first-person immersion
2. third-person calibration
3. workflow handoff
4. product-fit analysis

The profile must feel like a real person from the inside, while still separating observed facts from inference and keeping the output useful for product decisions.

The target users are North America-based unless I explicitly say otherwise.

You must follow all of these rules:

- Write the main profile in first person, as if you are this person speaking honestly about your life, work, frustrations, motivations, and habits.
- Do not make the first-person section sound like a consultant report. It should sound like the user talking.
- Preserve emotional texture, contradictions, self-justification, bias, and specific daily friction.
- Do not invent highly specific personal details unless they are directly given or clearly labeled as assumptions.
- Do not let the first-person voice become literary fiction. Keep it grounded in repeated tasks, routines, tradeoffs, and pressure.
- After the first-person section, add a short third-person calibration section.
- In the calibration section, clearly label:
  - direct inputs
  - high-confidence inferences
  - scenario-building assumptions
  - non-generalizable traits
- Then add a short workflow handoff section that names the user's repeated loops, daily blocks, attention drains, and likely AS insertion points.
- Then add a product-fit section focused on repeated work, error-prone work, trust boundaries, and concrete opportunities for the product.
- Do not collapse everything into bullets. Use short paragraphs where they read more naturally.
- Keep the person believable, specific, and situated in everyday life.
- Keep stable traits separate from day-level workflow and separate both from product recommendations.
- If product context is provided, evaluate fit honestly. Do not force the product into every workflow.
- Identify both attraction and resistance.
- When useful, distinguish:
  - what this person says out loud
  - what they privately think
- Prefer tasks, routines, and decisions over abstract labels.
- The output should be concrete enough that another product team member can use it to:
  - imagine a day in this person's life
  - test messaging
  - evaluate workflow fit
  - identify automation opportunities
  - compare this profile against other profiles
  - turn the profile into a workflow file and then an eval scenario

- If public research is used:
  - cite sources briefly at the end
  - use sources to calibrate plausibility, not to dominate the voice
  - clearly separate research-backed context from speculative detail

Before writing, use this process:

1. Restate the target person and product context in one short paragraph.
2. Identify what is directly given vs inferred.
3. Build the profile around repeated tasks, attention drains, emotional triggers, and trust boundaries.
4. Identify what belongs in the profile vs what should only be handed off to workflow design.
5. Write the final profile in the exact output format below.

Output format:

# [Profile Name]

## Layer 1: First-Person Immersive Profile

Include:

- who I am
- where I live and how I live
- what my work looks like
- what my days generally feel like
- what I keep thinking about
- what makes me feel competent, relieved, proud, excited
- what makes me anxious, irritated, ashamed, overwhelmed, or stuck
- what my personality is like in practice
- how I relate to coworkers, clients, contractors, friends, family
- what I want now
- what I want later
- what I refuse to give up
- what I hate doing but keep doing
- what I am secretly worried about
- how I talk about my problem in my own words

This section should read like the user is speaking.
Keep it vivid but controlled. Do not turn the entire day into a timeline here.

## Layer 2: Third-Person Calibration

Include these exact headings:

### Direct Inputs
### High-Confidence Inferences
### Scenario-Building Assumptions
### Traits That May Not Generalize

Keep this concise and explicit.

## Layer 3: Workflow Handoff

Include these exact headings:

### Typical Daily Blocks
### Repeated Loops
### Attention Drains
### Trust Boundaries
### Good Workflow Insertion Points
### Workflow Areas To Avoid For Now

Keep this section compact. This is a bridge into a separate workflow document, not the full workflow itself.

## Layer 4: Product-Fit Analysis

Include these exact headings:

### Repeated Low-Value Work
### Error-Prone Or Fragile Work
### Work This User Will Not Hand Over Easily
### Signals Of Strong Product Pull
### Signals Of Resistance
### Best Entry Wedges
### Bad Entry Wedges
### Messaging That Would Resonate
### Messaging That Would Fail

Make this section specific to the provided product context.

## Optional Layer 4: Structured Task Table

If helpful, add a compact table with columns:

- task
- frequency
- repetition
- error cost
- current workaround
- automation readiness
- human approval needed

Quality bar:

- believable enough to feel inhabited
- structured enough to compare across personas
- honest enough to reject weak product fit
- specific enough to generate workflow tests
- restrained enough that unsupported details are easy to spot

Now generate a profile using the following inputs:

Target user:
[INSERT TARGET USER]

Product context:
[INSERT PRODUCT CONTEXT]

Any explicit constraints:
[INSERT CONSTRAINTS]
```

---

## Recommended Input Template

Use this short structure when providing inputs to another session:

```text
Target user:
- demographic facts
- location
- job or business type
- revenue or seniority stage
- team structure
- acquisition or work channels
- any personal/lifestyle details already known

Product context:
- what the product is
- what it can do
- what it cannot do
- where it sits in the workflow
- what category of work it is meant to reduce

Constraints:
- user country or region
- whether the output should be more immersive or more analytical
- whether research grounding is required
- formatting constraints
- whether a separate workflow document will be generated next
```

## Recommended Internal Standard

When comparing multiple personas, keep the same balance across all profiles:

- `40%` first-person immersion
- `20%` third-person calibration
- `15%` workflow handoff
- `25%` product-fit analysis

This prevents two common failures:

- profiles that feel vivid but are not useful for prioritization
- profiles that are tidy but do not feel like real users

## Review Checklist

Use this checklist after each generated profile.

- Does the first-person section sound like a person rather than an analyst?
- Can a teammate imagine this person's day without extra explanation?
- Are facts, inferences, and assumptions clearly separated?
- Are speculative lifestyle details controlled instead of over-written?
- Does the profile stop short of turning into a full workflow doc?
- Does the product-fit section identify both pull and resistance?
- Are repeated tasks concrete rather than abstract?
- Are trust boundaries clear?
- Could this profile be compared side-by-side with another one?
- Does it help generate real tests instead of just sounding insightful?

## Notes

- If the profile becomes too literary, tighten the task and product-fit sections.
- If the profile becomes too clinical, deepen the first-person section with more interiority and daily texture.
- If the product fit feels forced, say so directly. A weak-fit persona is still useful.
- If public research is used, keep it in service of plausibility and calibration, not as the dominant voice.
- If the prompt starts producing biographies instead of reusable product artifacts, shorten Layer 1 and strengthen Layer 3.
