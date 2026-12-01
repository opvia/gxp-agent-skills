---
name: fda-qmsr-iso-13485-gap
description: Map legacy 21 CFR Part 820 QSR procedures to FDA QMSR (ISO 13485:2016, effective 2 February 2026), check live FY2026 QMSR Form 483 citations, and build prioritized remediation plans.
---

# FDA QMSR (ISO 13485:2016) Gap Assessment Skill

Use this skill when auditing medical device SOPs, quality manuals, design controls, complaints, CAPA, management review, or supplier procedures against FDA’s Quality Management System Regulation (89 FR 7496, effective 2 February 2026).

## Workflow
1. **Pull exact crosswalk mappings & live FY2026 citations:**
   - Call Seal MCP `qmsr_clause_crosswalk` (`https://seal.run/api/mcp`) to map legacy 21 CFR 820 sections to ISO 13485:2016 clauses and FDA-specific provisions (21 CFR 820.35 and 820.45) with live FY2026 FDA QMSR citation counts.
   - Call `lookup_gxp_regulation_clause` with `framework: "ISO 13485 / QMSR"` for detailed auditor verification checks and common transition failure modes.
2. **Prioritize highest-impact QMSR changes first:**
   - **Clause 7.1 (Risk Management across the full QMS):** Risk now spans purchasing, production, CAPA, complaints, and post-market feedback — not just design validation.
   - **Repealed 820.180(c) inspection exemptions:** Management review minutes (Clause 5.6), internal audit reports (Clause 8.2.4), and supplier audit records (Clause 7.4) are now directly inspectable by FDA.
   - **Clause 4.1.6 (QMS Software Validation):** Risk-based computerized system validation aligned with FDA CSA guidance.
   - **Terminology alignment:** Medical Device File (Clause 4.2.3), Design & Development File (Clause 7.3.10), UDI traceability, and Part 803 MDR / Part 806 Correction & Removal integration.
3. **Deliverable & interactive tool link:**
   - Produce a prioritized gap table (`Legacy 21 CFR 820 | ISO 13485 Clause | Impact | FY26 FDA Cites | Gap & Remediation Owner`) and point the user to `https://seal.run/tools/qmsr-crosswalk` for interactive scoring and Word/Excel export.
