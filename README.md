# GxP & FDA Regulatory Agent Skills (`opvia/gxp-agent-skills`)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Glama MCP Connector](https://glama.ai/mcp/connectors/io.github.opvia/seal-gxp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.opvia/seal-gxp)

Open-source **Agent Skills (`SKILL.md`)** for pharmaceutical, biotech, CDMO, 503B compounding, and medical device QA, regulatory affairs, manufacturing, and validation teams — compatible with **Claude Code**, **OpenAI Codex**, **Cursor**, **Windsurf**, and **Antigravity**.

Every skill grounds its guidance in verified primary-source FDA.gov, openFDA, eCFR, EU GMP, and ISO 13485 data via **[Seal’s free, zero-authentication Remote MCP Server](https://seal.run/agents)** (`https://seal.run/api/mcp`) and **[Seal’s 31 free GxP web tools](https://seal.run/tools)**.

---

## Included Skills (5)

| Skill | Path | What It Automates | Primary Seal Tools / MCP |
|---|---|---|---|
| **FDA Form 483 Readiness & 15-Day Response** | [`skills/fda-483-readiness/SKILL.md`](skills/fda-483-readiness/SKILL.md) | Computes exact 15 US federal business days (5 U.S.C. 6103), benchmarks cited CFR/QMSR clauses, reviews warning letter failure patterns & structures CAPA responses | `search_fda_483_citations`, `search_fda_warning_letters`, [483 Deadline Planner](https://seal.run/tools/fda-483-response-deadline) |
| **FDA QMSR / ISO 13485:2016 Gap Audit** | [`skills/fda-qmsr-iso-13485-gap/SKILL.md`](skills/fda-qmsr-iso-13485-gap/SKILL.md) | Maps legacy 21 CFR 820 procedures to ISO 13485:2016 clauses with live FY2026 FDA QMSR citation counts & prioritizes major transition gaps | `qmsr_clause_crosswalk`, `lookup_gxp_regulation_clause`, [QMSR Crosswalk](https://seal.run/tools/qmsr-crosswalk) |
| **OOS Phase I & II Laboratory Investigation** | [`skills/oos-laboratory-investigation/SKILL.md`](skills/oos-laboratory-investigation/SKILL.md) | Guides FDA May 2022 & MHRA Phase Ia/Ib/II/III OOS assessments, FAR (3-day) & BPDR (45-day) clocks, 15-point checklist & retest/averaging guardrails | `lookup_gxp_regulation_clause`, [OOS Decision Tool](https://seal.run/tools/oos-investigation-workflow) |
| **GxP Computer Software Assurance (CSA) & Part 11** | [`skills/gxp-validation-csa/SKILL.md`](skills/gxp-validation-csa/SKILL.md) | Classifies software functions under FDA CSA (Feb 2026), GAMP 5 (2nd Ed.), 21 CFR Part 11 & EU GMP Annex 11, and locates controlled SOP/protocol templates | `lookup_gxp_regulation_clause`, `search_gxp_templates`, [CSA Planner](https://seal.run/tools/csa) |
| **Supplier, CDMO & 503B FDA Due Diligence** | [`skills/supplier-fda-due-diligence/SKILL.md`](skills/supplier-fda-due-diligence/SKILL.md) | Screens contract manufacturers, API suppliers, labs & 503B facilities across 1,608 FDA warning letters, 15,036 openFDA recalls & 100 active 503B records | `search_fda_warning_letters`, `lookup_openfda_recalls`, `search_fda_503b_facilities` |

---

## Quick Setup

### 1. Connect Seal’s Free Zero-Auth MCP Server (Recommended)
```bash
claude mcp add --transport http seal-gxp https://seal.run/api/mcp
```

### 2. Install Skills
```bash
# Using the open Agent Skills CLI (Claude Code / Codex / Cursor / Windsurf)
npx skills add opvia/gxp-agent-skills

# Or clone directly into your agent skills folder
git clone https://github.com/opvia/gxp-agent-skills.git ~/.claude/skills/gxp-agent-skills
```

---

## Related Open Resources from Seal
- **Remote MCP Server & Stdio Bridge:** [`opvia/seal-gxp-mcp`](https://github.com/opvia/seal-gxp-mcp)
- **Open CC0 FDA & GxP Datasets (CSV/JSON):** [`opvia/fda-gxp-datasets`](https://github.com/opvia/fda-gxp-datasets)
- **2026 State of FDA GxP Enforcement Report:** [seal.run/tools/fda-enforcement-report-2026](https://seal.run/tools/fda-enforcement-report-2026)
- **Try Read-Only Neil (Browser GxP AI Sandbox):** [seal.run/neil/try](https://seal.run/neil/try)
