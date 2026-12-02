# GxP, FDA & EU Regulatory Agent Skills (`opvia/gxp-agent-skills`)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Glama MCP Connector](https://glama.ai/mcp/connectors/io.github.opvia/seal-gxp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.opvia/seal-gxp)
[![Seal GxP MCP](https://seal.run/api/badge?metric=mcp)](https://seal.run/agents)

Open-source **Agent Skills (`SKILL.md`)** for pharmaceutical, biotech, CDMO, 503B compounding, and medical device QA, regulatory affairs, manufacturing, and validation teams — compatible with **Claude Code**, **OpenAI Codex**, **Cursor**, **Windsurf**, and **Antigravity**.

Every skill grounds its guidance in verified primary-source `fda.gov`, `openFDA`, `eCFR`, `EU MDR`, `EU GMP`, and `ISO 13485` data via **[Seal’s free, zero-authentication Remote MCP Server (`v1.7.0`, 27 tools)](https://seal.run/agents)** (`https://seal.run/api/mcp`) and **[Seal’s 47 free GxP web tools](https://seal.run/tools)**.

---

## Included Skills (13)

| Skill | Path | What It Automates | Primary Seal Tools / MCP |
|---|---|---|---|
| **FDA Purple Book Biologics & Biosimilars** | [`skills/fda-purple-book-biosimilars/SKILL.md`](skills/fda-purple-book-biosimilars/SKILL.md) | Analyzes 757 official FDA Purple Book licensed BLAs, 96 approved 351(k) biosimilars, 54 interchangeables, 22 reference clusters & 12-year exclusivity dates | `search_fda_purple_book`, [FDA Purple Book Explorer](https://seal.run/tools/fda-purple-book) |
| **FDA Class III PMA & Supplement Strategy** | [`skills/fda-pma-class-iii-supplements/SKILL.md`](skills/fda-pma-class-iii-supplements/SKILL.md) | Benchmarks 57,592 official Class III PMA decisions, real review-day medians across 7 supplement tracks (30-Day Notice to Panel-Track) & 19 panels | `search_fda_pma_approvals`, [FDA Class III PMA Explorer](https://seal.run/tools/fda-pma-explorer) |
| **FDA Orange Book Patents & Patent Cliffs** | [`skills/fda-orange-book-patent-cliff/SKILL.md`](skills/fda-orange-book-patent-cliff/SKILL.md) | Analyzes 48,990 official FDA Orange Book drug listings, 22,354 active patents, 2,408 statutory exclusivities (NCE, ODE, PED, CGT, GAIN) & 2026-2032 patent cliffs | `search_fda_orange_book`, [FDA Orange Book Explorer](https://seal.run/tools/fda-orange-book) |
| **FDA Device Classification & QMSR Scope** | [`skills/fda-device-classification-qmsr/SKILL.md`](skills/fda-device-classification-qmsr/SKILL.md) | Looks up all 7,106 official FDA medical device product codes (21 CFR 862-892), Class I/II/III, 510(k)/PMA/Exempt routes & FDA QMSR Part 820 requirements | `lookup_fda_device_classification`, [FDA Device Classification](https://seal.run/tools/fda-device-classification) |
| **FDA Drug Shortages & 503B Eligibility** | [`skills/fda-drug-shortages-503b/SKILL.md`](skills/fda-drug-shortages-503b/SKILL.md) | Screens 1,575 official openFDA shortage NDCs (69 active, 52 sterile injectables), checks FD&C Act Section 503B compounding eligibility & supplier risk | `search_fda_drug_shortages`, `calculate_usp_797_bud`, [FDA Drug Shortages](https://seal.run/tools/fda-drug-shortages) |
| **FDA 510(k) Clearance & Predicate Research** | [`skills/fda-510k-predicate-research/SKILL.md`](skills/fda-510k-predicate-research/SKILL.md) | Benchmarks 9,389 official 2024–2026 510(k) clearances, 19 panel review-day medians, Top 50 product codes & live `api.fda.gov` predicate search | `search_fda_510k_clearances`, [FDA 510(k) Explorer](https://seal.run/tools/fda-510k-explorer) |
| **FDA GxP Guidance Intelligence** | [`skills/fda-guidance-intelligence/SKILL.md`](skills/fda-guidance-intelligence/SKILL.md) | Searches 1,851 active official FDA guidances (CDER, CBER, CDRH, OCP, OCE, OII), direct `fda.gov` PDFs & open federal comment dockets | `search_fda_guidance_documents`, [FDA Guidance Library](https://seal.run/tools/fda-guidance) |
| **EU MDR (2017/745) & EU Annex 11 / 22 AI** | [`skills/eu-mdr-annex-22-compliance/SKILL.md`](skills/eu-mdr-annex-22-compliance/SKILL.md) | Classifies medical devices & Rule 11 SaMD across 22 MDR Annex VIII rules and scores EU GMP Annex 11 + Draft Annex 22 AI readiness | `classify_eu_mdr_device`, `check_eu_annex_11_22_readiness`, [EU MDR](https://seal.run/tools/eu-mdr-classification) \| [Annex 11/22](https://seal.run/tools/eu-annex-11-22-readiness) |
| **FDA Form 483 Readiness & 15-Day Response** | [`skills/fda-483-readiness/SKILL.md`](skills/fda-483-readiness/SKILL.md) | Computes exact 15 US federal business days (5 U.S.C. 6103), benchmarks cited CFR/QMSR clauses & structures CAPA responses | `search_fda_483_citations`, `calculate_fda_483_response_deadline`, [483 Deadline Planner](https://seal.run/tools/fda-483-response-deadline) |
| **FDA QMSR / ISO 13485:2016 Gap Audit** | [`skills/fda-qmsr-iso-13485-gap/SKILL.md`](skills/fda-qmsr-iso-13485-gap/SKILL.md) | Maps legacy 21 CFR 820 procedures to ISO 13485:2016 clauses with live FY2026 FDA QMSR citation counts | `qmsr_clause_crosswalk`, `lookup_gxp_regulation_clause`, [QMSR Crosswalk](https://seal.run/tools/qmsr-crosswalk) |
| **OOS Phase I & II Laboratory Investigation** | [`skills/oos-laboratory-investigation/SKILL.md`](skills/oos-laboratory-investigation/SKILL.md) | Guides FDA May 2022 & MHRA Phase Ia/Ib/II/III OOS assessments, FAR (3-day) & BPDR (45-day) clocks & retest guardrails | `lookup_gxp_regulation_clause`, [OOS Decision Tool](https://seal.run/tools/oos-investigation-workflow) |
| **GxP Computer Software Assurance (CSA) & Part 11** | [`skills/gxp-validation-csa/SKILL.md`](skills/gxp-validation-csa/SKILL.md) | Classifies software functions under FDA CSA, GAMP 5 (2nd Ed.), 21 CFR Part 11 & EU GMP Annex 11 + estimates CSV vs CSA validation cost | `estimate_validation_cost`, `search_gxp_templates`, [CSA Planner](https://seal.run/tools/csa) |
| **Supplier, CDMO & 503B FDA Due Diligence** | [`skills/supplier-fda-due-diligence/SKILL.md`](skills/supplier-fda-due-diligence/SKILL.md) | Screens contract manufacturers, API suppliers, labs & 503B facilities across 1,608 FDA warning letters, 15,036 recalls & 100 active 503B records | `search_fda_warning_letters`, `lookup_openfda_recalls`, `search_fda_503b_facilities` |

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
- **Remote MCP Server & Stdio Bridge (27 tools):** [`opvia/seal-gxp-mcp`](https://github.com/opvia/seal-gxp-mcp)
- **Open CC0 FDA & EU GxP Datasets (CSV/JSON):** [`opvia/fda-gxp-datasets`](https://github.com/opvia/fda-gxp-datasets)
- **2026 State of FDA GxP Enforcement Report:** [seal.run/tools/fda-enforcement-report-2026](https://seal.run/tools/fda-enforcement-report-2026)
- **Neil — Seal’s GxP AI Agent:** [seal.run/neil](https://seal.run/neil)
