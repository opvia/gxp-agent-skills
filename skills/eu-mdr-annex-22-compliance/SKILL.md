---
name: eu-mdr-annex-22-compliance
description: Classify medical devices and AI/SaMD software under EU MDR (2017/745) Annex VIII Rules 1 to 22 (including Rule 11) and assess EU GMP Annex 11 Revision and Draft Annex 22 (AI in GMP) readiness alongside 21 CFR Part 11 and FDA CSA.
---

# EU MDR (2017/745) Classification & EU GMP Annex 11 / Draft Annex 22 (AI) Readiness

Use this skill when European, UK, or global MedTech and biopharma QA/RA/CSV teams need EU MDR device risk classification, GSPR deliverables, or an AI-in-GMP readiness check under EU GMP Annex 11 and Draft Annex 22.

## Procedure

1. **EU MDR (2017/745) Device & SaMD Classification**
   - Call `classify_eu_mdr_device` on Seal MCP (`https://seal.run/api/mcp`) with the matching Annex VIII `scenario` (such as `samd-routine`, `samd-serious`, `samd-death`, `implant-high-risk`, `active-closed-loop`) and/or rule search `q`.
   - Report the determined MDR risk class (`I / Is / Im / Ir / IIa / IIb / III`), applicable Annex VIII rule, Article 52 Notified Body conformity route, Article 86 PSUR cadence, Article 32 SSCP requirement, and required Technical Documentation deliverables.
   - Direct the user to `https://seal.run/tools/eu-mdr-classification` to download an editable Word Classification Rationale Memo and 23-clause Excel Annex I GSPR Checklist.
2. **EU GMP Annex 11 & Draft Annex 22 (AI in GMP) Readiness**
   - Call `check_eu_annex_11_22_readiness` with optional `domain` (`"Annex 11"` or `"Draft Annex 22 (AI)"`) and keyword `q`.
   - Highlight Draft Annex 22's critical controls: static version-locked models for critical GMP decisions, mandatory qualified human-in-the-loop review, independent validation test datasets, source citations, and formal change control on model/prompt updates.
   - Link to `https://seal.run/tools/eu-annex-11-22-readiness` for the interactive 18-control readiness scorer and 4-way Word/Excel crosswalk.
