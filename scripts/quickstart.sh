#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="352"
SKILL_SLUG="sal-cold-email-deliverability-copy"
REPO_URL="https://github.com/vbc-official/sal-cold-email-deliverability-copy.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Sending Domains & Mailboxes" "List of secondary domains, DNS access, and mailbox count planned for outbound."
  printf '  - %s: %s\n' "Target Persona & Trigger Data" "Buyer title, key KPIs, and verified account triggers (hiring, tech change, news)."
  printf '  - %s: %s\n' "Value Proposition & Proof Points" "Quantified customer outcomes relevant to the persona's specific bottleneck."
  printf '  - %s: %s\n' "Compliance & Opt-Out Rules" "Applicable regulations (CAN-SPAM, GDPR) and plain-text unsubscribe handling."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Verified DNS checklist (SPF, DKIM, DMARC, custom tracking) for every sending domain."
  printf '%s\n' "2. [ ] 14-21 day warm-up and daily per-mailbox volume cap schedule."
  printf '%s\n' "3. [ ] 3-step plain-text email sequence templates mapped to persona triggers."
  printf '%s\n' "4. [ ] Weekly deliverability & positive reply rate monitoring dashboard."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
