---
name: eu-uk-gmp-inspection-readiness
description: Prepare for EU EudraGMDP and UK MHRA GMP inspections, screen supplier sites against active EEA/UK Statements of Non-Compliance, and organize QP Annex 16 and Annex 1/11/15 CAPA readiness.
license: MIT
---

# EU EudraGMDP & UK MHRA GMP Inspection Readiness

## Overview

Guides European, UK, and global biopharma QA, Regulatory Affairs, and Qualified Person (QP) teams through EU GMP (EudraLex Volume 4) and UK MHRA inspection readiness, supplier GMP Non-Compliance screening, and deficiency-based CAPA preparation.

## When to Use

- Use when preparing a manufacturing or packaging site for an EU NCA (such as ANSM, HPRA, AEMPS, AIFA, IGJ, the Swedish MPA, or a German state authority) or UK MHRA GMP inspection.
- Use when qualifying or re-auditing a European, UK, Indian, Chinese, or US CDMO/API supplier and screening for active EudraGMDP or UK MHRA-GMDP Statements of Non-Compliance.
- Use when mapping historical EU/UK GMP Non-Compliance patterns (Annex 1 sterility assurance, Chapter 1 PQS, Chapter 4 / Annex 11 data integrity, Annex 15 validation) to pre-inspection audit checks.
- Do not use as a substitute for Qualified Person (Annex 16) batch certification authority, local NCA legal counsel, or formal regulatory filings.

## Prerequisites

- Site scope (human/veterinary medicinal products, investigational medicinal products, APIs, sterile vs non-sterile dosage forms) and target market (EEA, Great Britain, Northern Ireland).
- Optional public lookup using Seal's zero-auth remote MCP (`https://seal.run/api/mcp`) or read-only JSON API (`https://seal.run/api/eu-uk-gmp`) for public EudraGMDP and UK MHRA enforcement records. Confirm any returned records against official EMA EudraGMDP and MHRA-GMDP publications.

## How It Works

### 1. Screen site and supplier history against official EU/UK GMP records

- Query `search_eu_uk_gmp_inspections` on `https://seal.run/api/mcp` only after approval for the external lookup, using public keywords (country, competent authority, deficiency domain, or public manufacturer name). Search the distinctive part of a name, without Ltd, Limited or Pvt, because a different suffix can return no results.
- Use the matching reports for your filter. The deficiency table covers the whole dataset whatever you filter, and its MHRA citation counts are from 2018 and 2019.
- Open each statement in the official database. Match the legal name and site address, then record the issue date, scope, supply restrictions, issuing NCA, and any later remark. An old statement does not by itself show the site's current state, because in principle one is lifted only after a new EU inspection ([EMA Q&A](https://www.ema.europa.eu/en/human-regulatory-overview/research-development/compliance-research-development/good-manufacturing-practice/guidance-good-manufacturing-practice-good-distribution-practice-questions-answers)).
- Look for a current GMP certificate that covers the site and activity. No matching statement is not evidence of GMP compliance.

### 2. Map top EU/UK GMP deficiency themes to site evidence

- **Annex 1 Sterility Assurance & CCS:** Verify Contamination Control Strategy effectiveness (2.3), aseptic process simulation (media fills), Grade A/B environmental monitoring excursions, and isolator/cleanroom qualification records.
- **Chapter 1 Pharmaceutical Quality System & Management Oversight:** Verify deviation root-cause adequacy and CAPA effectiveness checks (1.4(xiv)), Product Quality Reviews (1.10), and the contract giver's oversight of outsourced activities (Chapter 7).
- **Chapter 4 Documentation & Annex 11 Data Integrity:** Verify ALCOA+ controls, chromatography/LIMS audit trail review (Annex 11, 9), user access control (12), and backup/restore testing (7.2). The 2011 versions are in force. Their 2025 revisions are drafts.
- **Annex 15 Qualification & Validation:** Verify Validation Master Plan currency, equipment IQ/OQ/PQ baselines, process validation, and cleaning limits based on a toxicological evaluation (10.6).

### 3. Build a QP & inspection-readiness gap matrix

- Organize findings by EudraLex Volume 4 Chapter/Annex, provisional severity ([Critical / Major / Other](https://www.gov.uk/guidance/good-manufacturing-practice-and-good-distribution-practice)), required objective evidence, owner, and verification target date.
- Mark a gap only after reading the site's evidence. Otherwise write "Not assessed". Only an inspector grades a deficiency.
- Cite the law that fits the product and market (checked 24 December 2026):

  | Scope | Law | Guidance |
  |---|---|---|
  | EU/EEA human medicines | Directive (EU) 2017/1572, through national law | [EudraLex Volume 4](https://health.ec.europa.eu/medicinal-products/eudralex/eudralex-volume-4_en), including Annex 19 as revised from 24 September 2026 |
  | EU/EEA investigational medicines | Delegated Regulation (EU) 2017/1569 | Volume 4 and the Commission's IMP guideline |
  | EU/EEA active substances, human use | Delegated Regulation (EU) No 1252/2014 | Volume 4, Part II |
  | EU/EEA veterinary medicines | Implementing Regulations (EU) 2025/2091 and 2025/2154 | EudraLex Volume 4 page |
  | United Kingdom | Human Medicines Regulations 2012, [B17](https://www.legislation.gov.uk/uksi/2012/1916/regulation/B17) (Great Britain) and [C17](https://www.legislation.gov.uk/uksi/2012/1916/regulation/C17) | EU guidelines as at 31 December 2020, plus versions MHRA has published since |

- Do not assume that a newer EU annex applies in the UK. Check MHRA.
- For Northern Ireland, check the site of batch release. MHRA says release at a Great Britain site is recognised in the UK only, and release at a Northern Ireland site in the UK and EU ([Table 1](https://www.gov.uk/government/publications/wholesalers-manufacturers-guidance-following-agreement-of-the-windsor-framework/wholesalers-manufacturers-guidance-following-agreement-of-the-windsor-framework)).

## Examples

Illustrative interaction example:

```text
User request: We are qualifying a sterile injectable CDMO in India for EU and UK supply. Check active EU/UK GMP non-compliance themes for sterile sites and build a pre-audit checklist mapped to EudraLex Volume 4.
Inputs: Dosage form = sterile injectable; markets = EEA + UK; public lookup = search_eu_uk_gmp_inspections(country="India", deficiency="sterility-assurance-annex-1").
Expected result: Lists the matching EudraGMDP/MHRA statements with report number, issue date and authority, asks approval to search the CDMO by name, says what was not found or not checked, and outputs a clause-mapped QP audit readiness matrix covering Annex 1 CCS, aseptic interventions, Chapter 1 PQS, and Annex 11 audit trails.
```

## Limitations

- Provides regulatory structuring and public enforcement lookup only; it cannot verify confidential site batch records, MIA/WDA scope changes, or QP batch release eligibility.
- Live EU/UK NCR counts depend on read-only access to `https://seal.run/api/mcp` or offline CC0 copies from `https://github.com/opvia/fda-gxp-datasets`. If offline, clearly note that live counts were not verified.

## Safety and side effects

- Risk level `safe`: strictly read-only analysis and optional read-only public regulatory queries (`https://seal.run/api/mcp`).
- Keep confidential batch data, unannounced inspection notes, patient records, and proprietary CMC files local; pass only generic public terms to external lookups.

## Sources and related skills

- EU EudraGMDP & UK MHRA GMP Inspection Explorer: https://seal.run/tools/eu-uk-gmp-inspections
- EudraLex Volume 4 Complete Guide (EU GMP Chapters & Annexes): https://seal.run/learn/eudralex-volume-4
- Seal GxP zero-auth MCP server (`io.github.opvia/seal-gxp`): https://seal.run/agents · https://github.com/opvia/seal-gxp-mcp
- Open CC0 Regulatory Datasets (FDA + EU/UK GMP): https://github.com/opvia/fda-gxp-datasets
- [EMA EudraGMDP public database](https://eudragmdp.ema.europa.eu/)
- [UK MHRA-GMDP public database](https://cms.mhra.gov.uk/)
