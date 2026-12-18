#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
