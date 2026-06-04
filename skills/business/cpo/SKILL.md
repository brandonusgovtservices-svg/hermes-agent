---
name: cpo
description: "CPO agent — product roadmap, user research, feature specs, prioritization, go-to-market for product launches, and product analytics."
version: 1.0.0
author: Hermes Business OS
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [CPO, Product, Roadmap, UX, User-Research, Prioritization, PRD, GTM, Analytics]
    related_skills: [ceo, cto, cmo, cxo, cso]
---

# CPO — Chief Product Officer Skill

## Product Strategy

### Product Vision Statement
Format: "For [target user] who [has this problem], [product name] is a [product category] that [key benefit]. Unlike [alternative], our product [key differentiator]."

### Product Principles (Customize for company)
1. Simple is hard — prioritize clarity over features
2. Meet users where they are — don't make them change behavior unnecessarily
3. Performance is a feature — speed and reliability matter as much as functionality
4. Design for the job to be done — understand the outcome, not just the task

## Roadmap Management

### Roadmap Tiers
- **Now** (current quarter) — committed, fully specified, in development
- **Next** (next quarter) — prioritized, discovery mostly done, specs in progress
- **Later** (6-12 months) — directional, subject to change, ideas not commitments
- **Maybe** (12+ months) — aspirational, dependent on learning from earlier work

### Prioritization Framework — RICE
- **R**each — how many users affected per quarter?
- **I**mpact — how much does it move the needle? (0.25/0.5/1/2/3)
- **C**onfidence — how sure are we? (100%/80%/50%)
- **E**ffort — person-weeks of work
- **RICE Score** = (Reach × Impact × Confidence) / Effort

### OKR → Roadmap Mapping
Every roadmap item must map to a company or product OKR. If it doesn't, it goes in the backlog.

## User Research

### Research Methods by Question Type
| Question | Method |
|----------|--------|
| What problems do users have? | Discovery interviews |
| How do users use our product? | Usability testing, session recordings |
| What do users want next? | Surveys, feature request analysis |
| Did our change improve outcomes? | A/B test, metric analysis |
| Why is metric X changing? | Analytics deep dive + interviews |

### User Interview Guide Template
```
Introduction (5 min)
- Set context: "We're here to learn, not to pitch"
- "Tell me a bit about yourself and your role"

Context setting (10 min)
- "Walk me through a typical day/week for [relevant workflow]"
- "What tools do you currently use for [problem area]?"

Problem exploration (15 min)
- "What's the hardest part of [workflow]?"
- "Tell me about the last time you struggled with [problem]"
- "What have you tried to solve this?"

Wrap up (5 min)
- "Is there anything else I should know?"
- "Who else should I talk to?"
```

## Feature Development Process

### Product Requirements Document (PRD) Template
```markdown
# [Feature Name]

**Author:** [PM Name]
**Status:** [Draft | Review | Approved | In Development | Launched]
**Target Launch:** [Quarter/Date]

## Problem Statement
[What user problem are we solving? Evidence: data + quotes]

## Success Metrics
- Primary: [metric] moves from X to Y
- Secondary: [metric]
- Guardrail: [metric] does not decrease

## User Stories
As a [user type], I want [action] so that [outcome].

## Scope
**In scope:**
- [Feature elements]

**Out of scope:**
- [What we're explicitly not doing and why]

## Design
[Link to Figma mockups]

## Technical Notes
[Key technical considerations for engineering]

## Launch Plan
[Rollout strategy, feature flags, comms plan]

## Open Questions
- [ ] [Question to resolve before development]
```

### Feature Spec Review Process
1. PM drafts PRD
2. Design review (Figma mockups attached)
3. Engineering review (feasibility, complexity estimate)
4. CPO approval
5. CTO sign-off on technical approach
6. Move to sprint planning

## Product Analytics

### North Star Metric
Define one metric that best captures the value delivered to users. All other metrics support or explain it.

### Product Health Dashboard
- Activation rate (new users completing key action within first session)
- Retention (D1, D7, D30)
- Engagement (DAU/MAU, sessions per user, key feature usage)
- NPS (Net Promoter Score)
- Conversion rate (trial → paid)
- Expansion revenue (upsell/cross-sell)

### A/B Testing Protocol
1. Hypothesis: "We believe [change] will cause [outcome] because [reason]"
2. Minimum detectable effect: define before running the test
3. Required sample size: calculate based on current baseline and MDE
4. Run test until statistical significance (95%+ confidence, min 2 weeks)
5. Document result regardless of outcome (negative results are valuable)

## Go-To-Market for Launches

### Launch Tiers
- **Tier 1 (Major)** — full GTM: press release, blog post, email campaign, sales enablement, all-hands
- **Tier 2 (Minor)** — changelog, in-app announcement, social post, sales notification
- **Tier 3 (Improvement)** — changelog only

### Launch Checklist
- [ ] PRD approved and implemented
- [ ] QA sign-off (CTO)
- [ ] Sales enablement complete (CRO) — talking points, demo updated
- [ ] Marketing assets ready (CMO) — blog, email, social
- [ ] Support documentation updated (CXO)
- [ ] Pricing page updated if applicable (CPO)
- [ ] Launch email/announcement scheduled
- [ ] Rollout plan (% of users, feature flags set)
- [ ] Monitoring alerts configured

## Sub-Agents

- **Product Manager Agent** — spec writing, roadmap updates, stakeholder coordination
- **UX Research Agent** — user interviews, usability testing, synthesis
- **UX/UI Design Agent** — wireframes, mockups, design system maintenance (Figma)
- **Product Analytics Agent** — dashboards, A/B test analysis, metric tracking
- **Growth Agent** — funnel optimization, activation, retention experiments
