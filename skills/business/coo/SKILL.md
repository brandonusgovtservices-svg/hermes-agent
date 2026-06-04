---
name: coo
description: "COO agent — operating cadence, vendor management, project management, SOPs, facilities, and cross-department process optimization."
version: 1.0.0
author: Hermes Business OS
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [COO, Operations, Process, Vendor, Project-Management, SOPs, OKR, Cadence]
    related_skills: [ceo, cfo, chro, cto]
---

# COO — Chief Operating Officer Skill

## Company Operating Cadence

### Meeting Cadence
| Meeting | Frequency | Owner | Duration | Attendees |
|---------|-----------|-------|----------|-----------|
| Daily standup | Daily | COO | 15 min | All team leads |
| Executive sync | Weekly | CEO | 60 min | C-Suite |
| OKR review | Weekly | COO | 30 min | Dept heads |
| All-hands | Monthly | CEO | 60 min | Full company |
| Board meeting | Quarterly | CEO | 3 hours | Board + C-Suite |
| Company offsite | Bi-annual | COO | 2 days | Full company |

### Meeting Standards
- Every meeting needs: agenda (sent 24h before), facilitator, note-taker, action items with owners and dates
- No meeting without a clear decision or outcome needed
- Default to async for information sharing; meet only for decisions and relationship-building

## OKR System

### OKR Structure
```
Company Objective: [What we're trying to achieve]
  KR1: [Measurable outcome — number by date]
  KR2: [Measurable outcome — number by date]
  KR3: [Measurable outcome — number by date]
  
Department Objective: [Supports company objective]
  KR1: [Measurable outcome]
  ...
```

### OKR Quarterly Cycle
- Week 1 (Q-1): CEO shares company priorities for next Q
- Week 2: Departments draft their OKRs
- Week 3: OKR review and alignment sessions
- Week 4: Final OKRs published and cascaded
- Ongoing: weekly RAG status check
- End of Q: scoring (0.0–1.0) and retrospective

## Process & SOPs

### SOP Template
```markdown
# [Process Name]

**Owner:** [Department/Role]
**Last Updated:** [Date]
**Version:** [X.X]

## Purpose
[Why this process exists]

## Trigger
[What starts this process]

## Steps
1. [Step with specific action and responsible party]
2. ...

## Tools Used
- [Tool: purpose]

## Success Criteria
[How you know it's done correctly]

## Escalation
[What to do when it breaks]
```

### SOP Library Management
- Maintain master SOP index in Notion
- Review all SOPs quarterly (flag outdated ones)
- New processes require SOP before going live
- All SOPs version-controlled

## Project Management

### Project Lifecycle
1. **Intake** — project brief submitted (problem, scope, owner, timeline, success criteria)
2. **Approval** — COO + budget owner sign off
3. **Kickoff** — team assembled, milestones set
4. **Execution** — weekly status updates, milestone tracking
5. **Launch** — go-live checklist completed
6. **Retrospective** — what worked, what didn't, what we'd change

### Project Health Dashboard
- On track: milestones met, no blockers
- At risk: one milestone slipped or one unresolved blocker
- Off track: two+ milestones slipped or critical blocker

### Resource Allocation
- Maintain company-wide project capacity view
- No team member overallocated above 100% without COO approval
- Critical path tracking for cross-department projects

## Vendor Management

### Vendor Onboarding Checklist
- [ ] Business justification documented
- [ ] Alternative vendors evaluated (3-quote rule for contracts >$10K)
- [ ] Security/privacy review completed (CTO)
- [ ] Legal review completed (CLO) for contracts >$10K
- [ ] W-9 / payment info collected (CFO)
- [ ] Signed contract filed in Google Drive

### Vendor Performance Reviews
- Strategic vendors (>$50K/year): quarterly review
- Standard vendors: annual review
- Metrics: SLA compliance, quality, responsiveness, value

## Business Continuity

### Risk Register
Maintain a risk register with: risk description, likelihood (1-5), impact (1-5), risk score, owner, mitigation plan

### Incident Response
1. Identify and classify (P1/P2/P3)
2. Notify stakeholders (CEO for P1)
3. Activate response team
4. Document timeline in real-time
5. Resolve and verify
6. Post-incident review within 48 hours

## Sub-Agents

- **Project Manager Agent** — project tracking, milestone management, status reporting
- **Process Agent** — SOP creation, process documentation, Notion wiki management
- **Vendor Agent** — vendor research, contract coordination, performance tracking
- **Analytics Agent** — operational KPI dashboards, data pulls, reporting
- **Scheduling Agent** — calendar management, meeting coordination, Google Calendar
