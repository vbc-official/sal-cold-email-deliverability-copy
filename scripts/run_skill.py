#!/usr/bin/env python3
"""Python runner and input validator for sal-cold-email-deliverability-copy."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "352",
  "slug": "sal-cold-email-deliverability-copy",
  "title": "High-Deliverability Cold Email Infrastructure and Relevant Outreach Copy",
  "description": "Configures cold email sending infrastructure, DNS authentication, domain warm-up, and concise trigger-based outreach copy that lands in primary inboxes and earns qualified replies.",
  "category": "Sales, CRM & Customer Success",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Sending Domains & Mailboxes",
      "detail": "List of secondary domains, DNS access, and mailbox count planned for outbound."
    },
    {
      "field": "Target Persona & Trigger Data",
      "detail": "Buyer title, key KPIs, and verified account triggers (hiring, tech change, news)."
    },
    {
      "field": "Value Proposition & Proof Points",
      "detail": "Quantified customer outcomes relevant to the persona's specific bottleneck."
    },
    {
      "field": "Compliance & Opt-Out Rules",
      "detail": "Applicable regulations (CAN-SPAM, GDPR) and plain-text unsubscribe handling."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Provision Secondary Domains and DNS Authentication",
      "actions": [
        "Register lookalike secondary domains (e.g., getcompany.com) and configure 301 redirects to the main site.",
        "Publish valid SPF, DKIM, DMARC (at least p=none with reporting, moving to p=quarantine), and custom tracking domains."
      ]
    },
    {
      "stepTitle": "Warm Up Mailboxes and Enforce Sending Limits",
      "actions": [
        "Run a 14-to-21-day gradual warm-up schedule before sending live prospect sequences.",
        "Cap live outbound volume at 30-50 emails per mailbox per day with randomized send intervals."
      ]
    },
    {
      "stepTitle": "Verify Prospect Lists Before Enrollment",
      "actions": [
        "Run all prospect emails through an SMTP verification tool and remove invalid, catch-all risky, or role-based addresses.",
        "Suppress existing customers, open opportunities, and prior opt-outs at the CRM sync level."
      ]
    },
    {
      "stepTitle": "Draft Plain-Text, Trigger-Led Copy",
      "actions": [
        "Write 50-90 word plain-text emails structured as: Observation/Trigger -> Problem Hypothesis -> Proof -> Low-Friction CTA.",
        "Remove HTML templates, multiple links, heavy images, and spam-trigger phrasing; use interest-based CTAs instead of calendar links."
      ]
    },
    {
      "stepTitle": "Monitor Deliverability and Iterate on Reply Sentiment",
      "actions": [
        "Track bounce rate (<2%), spam complaint rate (<0.1%), and positive reply rate rather than vanity open rates.",
        "Pause any mailbox or domain showing a sudden reply drop and rotate in warmed backup domains."
      ]
    }
  ],
  "rules": [
    "Hard Bounce Rate must stay < 2.0%; Spam Complaint Rate must stay < 0.1% across all mailboxes.",
    "Email Length Ceiling: <= 90 words in body, <= 4 words in subject line (lowercase, internal-memo style).",
    "Max 2-3 mailboxes per secondary domain and max 40 cold sends per mailbox per day."
  ],
  "pitfalls": [
    "Sending bulk cold campaigns from the main corporate domain and breaking transactional or customer emails.",
    "Embedding open-tracking pixels and multiple links, which trigger modern spam filters and distort metrics.",
    "Opening emails with flattery or self-centered company bios instead of the buyer's operational problem."
  ],
  "checklist": [
    "Verified DNS checklist (SPF, DKIM, DMARC, custom tracking) for every sending domain.",
    "14-21 day warm-up and daily per-mailbox volume cap schedule.",
    "3-step plain-text email sequence templates mapped to persona triggers.",
    "Weekly deliverability & positive reply rate monitoring dashboard."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
