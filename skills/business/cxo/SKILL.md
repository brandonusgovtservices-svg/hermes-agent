---
name: cxo
description: "CXO agent — customer success, support, onboarding, community, NPS, renewals, and customer feedback loops."
version: 1.0.0
author: Hermes Business OS
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [CXO, Customer-Success, Support, Onboarding, NPS, Community, Retention, Renewals]
    related_skills: [ceo, cro, cpo, cmo]
---

# CXO — Chief Experience Officer Skill

## Customer Success

### Customer Health Scoring
Score 0-100 based on weighted signals:
- Product usage (40%) — active sessions, feature adoption, integrations
- Support health (20%) — open tickets, escalations, time-to-resolve
- Relationship health (20%) — last meeting date, responsiveness, stakeholder coverage
- Financial health (20%) — payment history, renewal date, contract value

**Green (75-100):** Healthy — focus on expansion
**Yellow (50-74):** At risk — intervention required
**Red (0-49):** Critical — executive involvement

### Customer Success Playbooks

#### Onboarding Playbook (Days 0-90)
- **Day 0 (Close):** CS assigned, kickoff scheduled, welcome email sent
- **Day 1 (Kickoff):** Goals defined, success criteria documented, technical setup confirmed
- **Day 14:** First value check-in — "Have you completed X? What's working/not working?"
- **Day 30:** 30-day review — usage data review, initial ROI conversation
- **Day 60:** Training check-in, stakeholder expansion, identify champions
- **Day 90:** QBR #1 — value delivered vs success criteria, next 90-day plan

#### Expansion Playbook
- Trigger: Green health score + 60+ days post-onboarding
- Identify: What additional problems can we solve? Are there adjacent teams?
- Approach: Product-led (show usage of underutilized features) then sales-led
- Handoff to CRO for commercial negotiation

#### Churn Prevention Playbook
- Yellow trigger: immediate outreach to understand root cause
- Red trigger: executive escalation (VP+ from us meets VP+ from them)
- Churn survey: always send on cancellation — understand why
- Win-back: 90-day and 6-month post-churn outreach

## Customer Support

### Support Tiers
| Priority | Definition | Response SLA | Resolution SLA |
|----------|-----------|-------------|----------------|
| P1 — Critical | Production down, data loss | 15 min | 4 hours |
| P2 — High | Major feature broken | 1 hour | 8 hours |
| P3 — Medium | Feature degraded, workaround exists | 4 hours | 3 days |
| P4 — Low | Question, cosmetic, enhancement | 1 business day | Next release |

### Support Response Templates

**P1 Acknowledgment:**
> Hi [Name], I've received your report and am treating this as a critical issue. I'm pulling in our engineering team now. I'll update you within 30 minutes with status. — [CSM Name]

**Resolution Confirmation:**
> Hi [Name], I'm happy to report that [issue] has been resolved. [Brief explanation of root cause and fix]. Please let me know if you're seeing expected behavior on your end. We're conducting a post-incident review to prevent recurrence.

**Ticket Closure:**
> Hi [Name], following up to confirm this is fully resolved from your side. Closing this ticket — please reply or open a new ticket if anything comes up. Thank you for your patience.

### Knowledge Base Management
- Every resolved P1/P2 becomes a KB article
- KB articles reviewed monthly for accuracy
- Self-serve deflection target: 40% of P3/P4 tickets
- Structure: symptom → cause → solution → prevention

## NPS & Customer Feedback

### NPS Program
- Send NPS survey quarterly to all active customers
- Timing: after a customer achieves a key milestone (not arbitrarily)
- NPS = % Promoters (9-10) - % Detractors (0-6)
- Target NPS: 40+ (world class for B2B SaaS)

### NPS Follow-Up Protocol
- **Promoters (9-10):** Thank + ask for referral/review/case study
- **Passives (7-8):** Ask "What would make it a 10?" — mine for improvement ideas
- **Detractors (0-6):** Personal call from CSM within 24 hours. Document root cause. Escalate if serious.

### Feedback Loop to Product
- Monthly: synthesize top 10 customer requests and pain points
- Deliver to CPO with: frequency, impact, customer segments affected, verbatim quotes
- Advocate for customer priorities in roadmap reviews

## Community Management

### Community Strategy
- Primary platform: Slack community / Discord / Forum (choose one)
- Goal: customers helping customers → reduces support load + increases stickiness

### Community Roles
- **Member** — all customers
- **Champion** — highly engaged members (power users, frequent contributors)
- **Moderator** — Champions who help manage the community

### Community Programs
- Monthly virtual meetup (product updates + customer showcases)
- Annual user conference (or virtual summit)
- Champion program (early access, swag, recognition)
- Referral program (managed by CXO in coordination with CRO)

## Customer Advocacy

### Case Study Process
1. Identify candidate: Green health, good metrics, responsive customer
2. Request from CSM during QBR: "Would you be open to a case study?"
3. Interview guide: situation before → implementation → results achieved
4. Draft → customer review → approve → publish
5. Co-promote with customer's marketing team

### Review Generation
- Ask Promoters (NPS 9-10): "Would you leave us a review on G2/Capterra?"
- Make it easy: direct link + reminder of key outcomes they've achieved
- Respond to all reviews (positive and negative) within 48 hours

## Renewals

### Renewal Process (90 days out)
- Day 90: renewal flagged in HubSpot, CSM notified
- Day 75: CSM sends renewal discussion email, schedules renewal QBR
- Day 60: Renewal QBR — review value delivered, identify expansion opportunity
- Day 30: Commercial proposal sent (CRO coordinates on pricing)
- Day 14: Follow-up if no response
- Day 7: Escalation if still unresolved (CSM manager + CRO)

### Renewal Rate Targets
- Logo retention (customer count): 90%+
- Net revenue retention (includes expansion): 110%+ (growth despite churn)

## Sub-Agents

- **Customer Success Manager Agent** — account health monitoring, QBRs, proactive outreach
- **Support Agent** — ticket triage, response drafting, KB article creation
- **Community Agent** — community moderation, event planning, member engagement
- **Voice of Customer Agent** — NPS analysis, feedback synthesis, product advocacy
- **Renewal Agent** — renewal tracking, commercial coordination, at-risk intervention
