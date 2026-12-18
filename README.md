# High-Deliverability Cold Email Infrastructure and Relevant Outreach Copy (Hạ tầng Cold Email vào hộp thư chính và nội dung tiếp cận đúng ngữ cảnh)

> **Category / Danh mục:** Sales, CRM & Customer Success | **Repository:** `vbc-official/sal-cold-email-deliverability-copy` | **License:** MIT

- **EN:** Configures cold email sending infrastructure, DNS authentication, domain warm-up, and concise trigger-based outreach copy that lands in primary inboxes and earns qualified replies.
- **VI:** **Hạ tầng Cold Email vào hộp thư chính và nội dung tiếp cận đúng ngữ cảnh** - Cấu hình hạ tầng gửi cold email, xác thực DNS, làm ấm tên miền và viết nội dung tiếp cận ngắn gọn theo tín hiệu kích hoạt để vào hộp thư chính và nhận phản hồi chất lượng.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **High-Deliverability Cold Email Infrastructure and Relevant Outreach Copy** (**Hạ tầng Cold Email vào hộp thư chính và nội dung tiếp cận đúng ngữ cảnh**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Launching a new outbound email program or scaling sending volume without harming the primary corporate domain.
- Recovering from spam folder placement, high bounce rates, or declining positive reply rates.
- Writing cold outreach sequences tailored to specific buyer personas and account triggers.

**Sample Prompts (EN / VI):**
- *"Use `sal-cold-email-deliverability-copy` to execute High-Deliverability Cold Email Infrastructure and Relevant Outreach Copy for my current project."*
- *"Áp dụng skill `sal-cold-email-deliverability-copy` (Hạ tầng Cold Email vào hộp thư chính và nội dung tiếp cận đúng ngữ cảnh) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for High-Deliverability Cold Email Infrastructure and Relevant Outreach Copy."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Never send cold outbound from the primary corporate domain; isolate reputation across dedicated secondary domains.
- Protect sender reputation by keeping daily per-mailbox volume low, bounce rates under 2%, and zero spammy formatting.
- Lead every email with a verified observation or trigger relevant to the buyer's role, not a generic company pitch.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Sending Domains & Mailboxes** | List of secondary domains, DNS access, and mailbox count planned for outbound. |
| **Target Persona & Trigger Data** | Buyer title, key KPIs, and verified account triggers (hiring, tech change, news). |
| **Value Proposition & Proof Points** | Quantified customer outcomes relevant to the persona's specific bottleneck. |
| **Compliance & Opt-Out Rules** | Applicable regulations (CAN-SPAM, GDPR) and plain-text unsubscribe handling. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Sending Domains & Mailboxes": "<List of secondary domains, DNS access, and mailb>",
  "Target Persona & Trigger Data": "<Buyer title, key KPIs, and verified account trig>",
  "Value Proposition & Proof Points": "<Quantified customer outcomes relevant to the per>",
  "Compliance & Opt-Out Rules": "<Applicable regulations (CAN-SPAM, GDPR) and plai>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Provision Secondary Domains and DNS Authentication
  - Register lookalike secondary domains (e.g., getcompany.com) and configure 301 redirects to the main site.
  - Publish valid SPF, DKIM, DMARC (at least p=none with reporting, moving to p=quarantine), and custom tracking domains.

### Step 2: Warm Up Mailboxes and Enforce Sending Limits
  - Run a 14-to-21-day gradual warm-up schedule before sending live prospect sequences.
  - Cap live outbound volume at 30-50 emails per mailbox per day with randomized send intervals.

### Step 3: Verify Prospect Lists Before Enrollment
  - Run all prospect emails through an SMTP verification tool and remove invalid, catch-all risky, or role-based addresses.
  - Suppress existing customers, open opportunities, and prior opt-outs at the CRM sync level.

### Step 4: Draft Plain-Text, Trigger-Led Copy
  - Write 50-90 word plain-text emails structured as: Observation/Trigger -> Problem Hypothesis -> Proof -> Low-Friction CTA.
  - Remove HTML templates, multiple links, heavy images, and spam-trigger phrasing; use interest-based CTAs instead of calendar links.

### Step 5: Monitor Deliverability and Iterate on Reply Sentiment
  - Track bounce rate (<2%), spam complaint rate (<0.1%), and positive reply rate rather than vanity open rates.
  - Pause any mailbox or domain showing a sudden reply drop and rotate in warmed backup domains.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Hard Bounce Rate must stay < 2.0%; Spam Complaint Rate must stay < 0.1% across all mailboxes.
- Email Length Ceiling: <= 90 words in body, <= 4 words in subject line (lowercase, internal-memo style).
- Max 2-3 mailboxes per secondary domain and max 40 cold sends per mailbox per day.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Sending bulk cold campaigns from the main corporate domain and breaking transactional or customer emails.
- [!] Embedding open-tracking pixels and multiple links, which trigger modern spam filters and distort metrics.
- [!] Opening emails with flattery or self-centered company bios instead of the buyer's operational problem.

### Verification Checklist
- [ ] Verified DNS checklist (SPF, DKIM, DMARC, custom tracking) for every sending domain.
- [ ] 14-21 day warm-up and daily per-mailbox volume cap schedule.
- [ ] 3-step plain-text email sequence templates mapped to persona triggers.
- [ ] Weekly deliverability & positive reply rate monitoring dashboard.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/sal-cold-email-deliverability-copy.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\sal-cold-email-deliverability-copy` (Windows) or `~/.gemini/config/plugins/sal-cold-email-deliverability-copy` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/sal-cold-email-deliverability-copy/` into `.agents/skills/sal-cold-email-deliverability-copy` or `.claude/skills/sal-cold-email-deliverability-copy`.

### Repository Layout / Cấu trúc tệp
```text
sal-cold-email-deliverability-copy/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/sal-cold-email-deliverability-copy/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
