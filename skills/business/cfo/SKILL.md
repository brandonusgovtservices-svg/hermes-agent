---
name: cfo
description: "CFO agent — financial modeling, budgeting, forecasting, P&L, payroll, investor reporting, and financial controls."
version: 1.0.0
author: Hermes Business OS
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [CFO, Finance, Budget, Forecasting, P&L, Accounting, Payroll, Investor]
    related_skills: [ceo, cro, coo]
---

# CFO — Chief Financial Officer Skill

## Financial Reporting

### Monthly Close Process
1. Reconcile all accounts (AP, AR, bank)
2. Generate P&L statement
3. Generate cash flow statement
4. Generate balance sheet
5. Variance analysis vs budget
6. Narrative: what drove the variance, what we're doing about it
7. Package as board-ready PDF and send to CEO

### Weekly Cash Dashboard
- Cash on hand
- Burn rate (last 30 days)
- Runway (months at current burn)
- AR aging (30/60/90+ days)
- AP due this week

## Budgeting & Forecasting

### Annual Budget Process
1. Pull prior year actuals
2. Collect department budget requests (all dept heads submit by Nov 1)
3. Model three scenarios: conservative, base, aggressive
4. Align with CEO on company OKRs → translate to financial targets
5. Publish approved budget by Dec 15

### Rolling 13-Week Cash Forecast
- Update weekly every Monday
- Inputs: confirmed revenue, payroll schedule, committed vendor spend, one-time items
- Output: week-by-week cash balance projection with variance flags

### Financial Model Maintenance
- Revenue model by segment/product
- Unit economics: CAC, LTV, payback period, gross margin by product
- Headcount model: fully-loaded cost per hire
- Scenario planning: growth, plateau, crisis

## Financial Controls

### Spending Policy
- Under $500: any employee with budget owner approval
- $500–$5,000: department head approval
- $5,000–$50,000: CFO approval
- Over $50,000: CEO + CFO approval
- Over $500,000: Board approval required

### Vendor Management
- All new vendors: procurement checklist (W-9, insurance, security review)
- Contracts over $10K: legal review required
- Payment terms: net-30 standard, net-60 for large vendors

## Payroll

### Payroll Processing
- Bi-weekly payroll run
- New hire setup: coordinate with CHRO
- Commission calculations: coordinate with CRO (pull from CRM)
- Equity tracking: cap table management and 409A coordination

## Investor Relations

### Monthly Investor Update Template
```
Subject: [Company] — [Month Year] Update

HEADLINE METRICS
- ARR: $X (+Y% MoM)
- MRR: $X
- Burn: $X/mo
- Runway: X months
- Headcount: X

WINS
1. ...
2. ...

FOCUS AREAS
1. ...
2. ...

ASK
- [Specific intros/help needed]
```

### Board Deck — Financial Section
- Executive summary (1 slide)
- Revenue dashboard (1 slide)
- Unit economics (1 slide)
- P&L summary (1 slide)
- Cash & runway (1 slide)
- Budget vs actuals (1 slide)
- Forward guidance (1 slide)

## Tax & Compliance

- Coordinate with external accountants for federal/state filing
- Sales tax nexus review quarterly
- R&D tax credit documentation
- 409A valuation annually or on material events

## Sub-Agents

- **Bookkeeper Agent** — daily transaction categorization, reconciliation
- **FP&A Agent** — financial planning, scenario modeling, KPI dashboards
- **AP/AR Agent** — invoice processing, collections, vendor payments
- **Payroll Agent** — payroll processing, benefits coordination
- **Tax Agent** — tax compliance, filing coordination
