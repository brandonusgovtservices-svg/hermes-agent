"""
Hermes Business OS — department agent router and orchestrator.

Routes user requests to the correct department agent based on keywords and context.
Each department has a defined persona (SOUL.md), playbooks (SKILL.md), and sub-agents.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

SKILL_DIR = Path(__file__).parent

# Keyword routing table: department code → trigger keywords
ROUTING_TABLE: dict[str, list[str]] = {
    "cfo": [
        "budget", "financial", "finance", "cash", "runway", "p&l", "payroll",
        "revenue model", "forecast", "burn rate", "investor update", "expense",
        "accounting", "bookkeeping", "tax", "balance sheet",
    ],
    "cmo": [
        "marketing", "campaign", "brand", "content", "blog", "social media",
        "email newsletter", "press release", "seo", "paid ads", "canva",
        "design", "instagram", "linkedin", "twitter", "youtube", "pr ",
        "influencer", "demand generation",
    ],
    "cro": [
        "sales", "pipeline", "deal", "prospect", "outreach", "crm", "quota",
        "revenue target", "lead", "hubspot", "cold email", "discovery call",
        "demo", "proposal", "close", "partnership", "channel sales", "sdr",
        "account executive", "win rate",
    ],
    "coo": [
        "process", "sop", "vendor", "project management", "operations",
        "scheduling", "okr tracking", "meeting agenda", "workflow", "efficiency",
        "bottleneck", "incident", "business continuity", "risk register",
    ],
    "chro": [
        "hiring", "recruitment", "job description", "offer letter", "onboarding",
        "performance review", "compensation", "culture", "hr policy", "team",
        "employee", "headcount", "benefits", "learning", "training", "pip",
        "termination", "offboarding",
    ],
    "clo": [
        "contract", "nda", "legal", "compliance", "ip", "trademark", "patent",
        "privacy", "gdpr", "ccpa", "terms of service", "employment agreement",
        "vendor agreement", "litigation", "board resolution", "equity",
    ],
    "cto": [
        "engineering", "code review", "architecture", "infrastructure", "security",
        "deployment", "ci/cd", "bug", "technical debt", "api", "database",
        "github", "devops", "monitoring", "incident response", "penetration test",
        "performance", "scalability",
    ],
    "cpo": [
        "product", "roadmap", "feature", "user research", "prd", "sprint",
        "user story", "ux", "product launch", "a/b test", "figma", "mockup",
        "prototype", "north star", "activation", "retention", "prioritization",
    ],
    "cso": [
        "strategy", "competitive", "market research", "competitive analysis",
        "m&a", "industry trends", "scenario planning", "business intelligence",
        "win loss", "market size", "tam", "strategic planning", "acquisition target",
    ],
    "cxo": [
        "customer", "support", "churn", "nps", "customer success", "onboarding",
        "renewal", "community", "complaint", "case study", "customer health",
        "qbr", "escalation", "helpdesk", "knowledge base", "shopify", "review",
    ],
    "ceo": [
        "strategy", "vision", "okr", "investor", "all-hands", "board",
        "fundraise", "executive", "company direction", "quarterly planning",
        "annual plan", "company goals",
    ],
}

# Cross-department workflows
WORKFLOWS: dict[str, dict] = {
    "product_launch": {
        "triggers": ["launch", "go-to-market", "release feature", "ship feature"],
        "owner": "cpo",
        "participants": ["cto", "clo", "cmo", "cro", "cxo"],
        "description": "Coordinate a full product launch across all departments",
    },
    "new_hire": {
        "triggers": ["hire", "recruit", "open headcount", "add to team"],
        "owner": "chro",
        "participants": ["cfo", "cto", "coo"],
        "description": "Full hiring workflow from JD to day-one onboarding",
    },
    "quarterly_planning": {
        "triggers": ["q1 planning", "q2 planning", "q3 planning", "q4 planning",
                     "quarterly planning", "okr planning"],
        "owner": "ceo",
        "participants": ["cfo", "cmo", "cro", "coo", "chro", "clo", "cto", "cpo", "cso", "cxo"],
        "description": "Full quarterly OKR planning cycle across all departments",
    },
    "fundraise": {
        "triggers": ["fundraise", "raise capital", "seed round", "series a",
                     "series b", "raise money"],
        "owner": "ceo",
        "participants": ["cfo", "clo", "cso"],
        "description": "Coordinate a fundraising round from narrative to close",
    },
    "customer_escalation": {
        "triggers": ["escalate customer", "critical customer", "customer at risk of churning"],
        "owner": "cxo",
        "participants": ["cro", "cpo", "cto"],
        "description": "Mobilize cross-department response to a critical customer situation",
    },
}


@dataclass
class RoutingResult:
    department: str
    confidence: str  # "high" | "medium" | "low"
    workflow: Optional[str] = None
    matched_keywords: list[str] = field(default_factory=list)
    soul_path: Path = field(default=None)
    skill_path: Path = field(default=None)

    def __post_init__(self):
        if self.soul_path is None:
            self.soul_path = SKILL_DIR / self.department / "SOUL.md"
        if self.skill_path is None:
            self.skill_path = SKILL_DIR / self.department / "SKILL.md"

    def load_soul(self) -> str:
        if self.soul_path.exists():
            return self.soul_path.read_text()
        return ""

    def load_skill(self) -> str:
        if self.skill_path.exists():
            return self.skill_path.read_text()
        return ""

    def context(self) -> str:
        """Return the full agent context (persona + playbooks) for this department."""
        soul = self.load_soul()
        skill = self.load_skill()
        return f"{soul}\n\n---\n\n{skill}"


def route(user_input: str) -> RoutingResult:
    """
    Route a user request to the appropriate department agent.
    Returns a RoutingResult with the best-match department and context.
    """
    text = user_input.lower()

    # Check for @ mentions first (explicit routing)
    at_match = re.search(r"@(ceo|cfo|cmo|cro|coo|chro|clo|cto|cpo|cso|cxo)", text)
    if at_match:
        dept = at_match.group(1)
        return RoutingResult(
            department=dept,
            confidence="high",
            matched_keywords=[f"@{dept} mention"],
        )

    # Check for workflow triggers
    for workflow_id, workflow in WORKFLOWS.items():
        for trigger in workflow["triggers"]:
            if trigger in text:
                return RoutingResult(
                    department=workflow["owner"],
                    confidence="high",
                    workflow=workflow_id,
                    matched_keywords=[trigger],
                )

    # Score each department by keyword matches
    scores: dict[str, list[str]] = {}
    for dept, keywords in ROUTING_TABLE.items():
        matched = [kw for kw in keywords if kw in text]
        if matched:
            scores[dept] = matched

    if not scores:
        # Default to CEO for ambiguous requests
        return RoutingResult(department="ceo", confidence="low", matched_keywords=[])

    # Pick department with most keyword matches
    best_dept = max(scores, key=lambda d: len(scores[d]))
    confidence = "high" if len(scores[best_dept]) >= 3 else "medium"

    return RoutingResult(
        department=best_dept,
        confidence=confidence,
        matched_keywords=scores[best_dept],
    )


def describe_network() -> str:
    """Return a human-readable description of the full business agent network."""
    lines = [
        "# Hermes Business OS — Department Network\n",
        "| Department | Role | Triggers |",
        "|-----------|------|---------|",
    ]
    descriptions = {
        "ceo": ("CEO — Strategic Orchestrator", "strategy, OKR, investor, all-hands"),
        "cfo": ("CFO — Financial Intelligence", "budget, P&L, cash, payroll, forecast"),
        "cmo": ("CMO — Brand & Demand Generation", "campaign, content, brand, SEO, social"),
        "cro": ("CRO — Revenue Engine", "sales, pipeline, deal, CRM, quota"),
        "coo": ("COO — Operational Excellence", "process, SOP, vendor, project"),
        "chro": ("CHRO — People & Culture", "hiring, onboarding, HR, culture"),
        "clo": ("CLO — Legal Protection", "contract, NDA, compliance, IP, privacy"),
        "cto": ("CTO — Technology Foundation", "engineering, architecture, security, deploy"),
        "cpo": ("CPO — Product Strategy", "roadmap, feature, UX, launch, sprint"),
        "cso": ("CSO — Strategy & Intelligence", "strategy, competitive, market, M&A"),
        "cxo": ("CXO — Customer Experience", "customer, support, NPS, renewal, churn"),
    }
    for dept, (role, triggers) in descriptions.items():
        lines.append(f"| **{dept.upper()}** | {role} | {triggers} |")

    lines.append("\n## Cross-Department Workflows")
    for wf_id, wf in WORKFLOWS.items():
        lines.append(f"- **{wf['description']}** — owner: {wf['owner'].upper()}, "
                     f"participants: {', '.join(p.upper() for p in wf['participants'])}")
    return "\n".join(lines)


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        user_input = " ".join(sys.argv[1:])
        result = route(user_input)
        print(f"Routed to: {result.department.upper()} (confidence: {result.confidence})")
        if result.workflow:
            wf = WORKFLOWS[result.workflow]
            print(f"Workflow: {wf['description']}")
            print(f"Participants: {', '.join(p.upper() for p in wf['participants'])}")
        print(f"Matched: {result.matched_keywords}")
    else:
        print(describe_network())
