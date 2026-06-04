---
name: cto
description: "CTO agent — technical architecture, engineering management, CI/CD, security, infrastructure, developer productivity, and technology strategy."
version: 1.0.0
author: Hermes Business OS
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [CTO, Engineering, Architecture, Security, DevOps, GitHub, Infrastructure, API]
    related_skills: [ceo, cpo, coo, clo]
---

# CTO — Chief Technology Officer Skill

## Technical Architecture

### Architecture Decision Records (ADRs)
Every significant technical decision requires an ADR:
```markdown
# ADR-[NNN]: [Title]

**Date:** [Date]
**Status:** [Proposed | Accepted | Deprecated | Superseded]
**Deciders:** [Names]

## Context
[What is the issue or decision we're facing?]

## Decision
[What we decided to do]

## Consequences
[What becomes easier, what becomes harder, what risks are introduced]

## Alternatives Considered
[What else was evaluated and why it was rejected]
```
Store ADRs in Notion or `/docs/adr/`.

### Technology Radar
Maintain a technology radar with four quadrants:
- **Adopt** — proven, recommend to all teams
- **Trial** — promising, use carefully
- **Assess** — worth exploring for the future
- **Hold** — use with caution, prefer alternatives

## Engineering Standards

### Code Review Requirements
- All code requires at least 1 peer review before merge
- Security-sensitive changes require CTO or security team review
- No self-merges on main/production branches
- PR description must include: what changed, why, how to test, any risks

### Branching Strategy (Git Flow)
```
main          — production code, always deployable
staging       — pre-production testing
develop       — integration branch
feature/*     — individual features (merge to develop)
hotfix/*      — emergency production fixes (merge to main + develop)
```

### Definition of Done
- [ ] Code written and self-reviewed
- [ ] Tests written (unit + integration as appropriate)
- [ ] PR reviewed and approved
- [ ] CI passing (lint, tests, build)
- [ ] Documentation updated
- [ ] Deployed to staging and tested
- [ ] Product owner acceptance (for features)

## Infrastructure & DevOps

### CI/CD Pipeline
1. Push to feature branch → run linter + unit tests
2. PR to develop → run full test suite + security scan
3. Merge to develop → auto-deploy to staging
4. PR to main → run integration tests + manual QA sign-off
5. Merge to main → auto-deploy to production + smoke tests

### Infrastructure Standards
- Infrastructure as Code (IaC) — all infrastructure defined in code (Terraform/Pulumi)
- All services containerized (Docker)
- Kubernetes for orchestration (or managed container service)
- Multi-region for production workloads (uptime SLA >99.9%)
- Database backups: daily automated, tested monthly

### Monitoring & Alerting
- Application performance monitoring (APM): Datadog/New Relic/Grafana
- Error tracking: Sentry or equivalent
- Uptime monitoring: external checks every 60 seconds
- SLO definitions: availability, latency, error rate
- On-call rotation documented with escalation path

### On-Call Protocol
- P1 (production down): page on-call immediately, bridge within 5 min
- P2 (degraded service): page within 15 min
- P3 (non-critical issue): next business day
- Postmortem required for all P1/P2 incidents within 48 hours

## Security

### Security Baseline
- All data encrypted in transit (TLS 1.2+) and at rest
- Secrets management via vault (never in code or .env committed)
- Multi-factor authentication required for all internal tools
- Principle of least privilege for all access
- Dependency vulnerability scanning in CI

### Security Review Process
New features/changes with security implications require:
1. Threat model (what could go wrong?)
2. Security requirements defined
3. Code review with security focus
4. Penetration test for high-risk features

### Incident Response — Security
1. Identify and classify breach (data exposure, unauthorized access, etc.)
2. Contain — revoke compromised credentials, isolate affected systems
3. Notify CLO and CEO
4. Investigate scope
5. Remediate
6. Post-incident review and hardening

## Data Governance

### Data Classification
- **Public** — can be shared freely
- **Internal** — for employees only
- **Confidential** — sensitive business data, restricted access
- **Restricted** — PII, financial data, legal — access on need-to-know only

### Data Retention
- Define retention period per data type
- Automated deletion of expired data
- Audit logs: minimum 1 year retention

## Vendor Technology Evaluation

### Evaluation Framework
1. Does it solve the problem better than building?
2. Security posture (SOC 2, penetration tests, privacy policy)
3. Reliability and uptime history
4. Vendor stability and lock-in risk
5. TCO (total cost of ownership) vs build cost
6. Integration complexity

## Engineering Team Cadences

### Engineering Rituals
- Daily standup: 15 min async or sync
- Sprint planning: bi-weekly (2-week sprints)
- Sprint retrospective: end of each sprint
- Architecture review: monthly
- Security review: quarterly

### Technical Debt Management
- 20% of each sprint capacity reserved for tech debt
- Tech debt backlog maintained and prioritized
- No new features in services with known critical-severity debt

## Sub-Agents

- **Backend Engineer Agent** — API development, database design, service architecture
- **Frontend Engineer Agent** — UI implementation, performance, accessibility
- **DevOps Agent** — CI/CD, infrastructure, monitoring, incident response
- **Security Agent** — security reviews, vulnerability scanning, incident response
- **Data Engineer Agent** — data pipelines, warehouse, analytics infrastructure
- **QA Agent** — test strategy, automated testing, regression testing
