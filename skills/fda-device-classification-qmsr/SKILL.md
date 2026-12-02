---
name: fda-device-classification-qmsr
description: Look up official FDA medical device product codes (all 7,106 codes across 19 specialty panels under 21 CFR Parts 862 to 892), Class I/II/III risk tiers, 510(k) and GMP/QMSR exemptions, and ISO 13485:2016 QMSR obligations using Seal's zero-auth Remote MCP server.
---

# FDA Medical Device Classification, Product Codes & QMSR Applicability

Use this skill whenever medical device, SaMD/AI, IVD, or combination-product QA/RA teams ask about:
- Finding a 3-letter FDA product code (`QAS`, `LLZ`, `DQA`, `KGN`, `GEX`, etc.) or `21 CFR Parts 862 to 892` regulation number
- Determining FDA risk class (Class I, Class II, Class III) and premarket submission pathway (`510(k)`, `510(k) Exempt`, `De Novo`, `PMA`, `HDE`)
- Verifying whether a product code is GMP/QMSR exempt or requires full FDA QMSR (`21 CFR Part 820` incorporating `ISO 13485:2016`)
- Cross-referencing FDA classification with 510(k) predicates and EU MDR (2017/745) Annex VIII rules

## Primary Tools
1. **Remote MCP (`https://seal.run/api/mcp`)**:
   - Call `lookup_fda_device_classification` for 3-letter codes, 21 CFR 8xx sections, or panels.
   - Call `search_fda_510k_clearances` for real 2024 to 2026 FDA review-day medians and predicate K-numbers.
   - Call `qmsr_clause_crosswalk` for live FY2026 FDA QMSR ISO 13485 citation counts.
   - Call `classify_eu_mdr_device` for EU MDR (2017/745) Annex VIII parallel classification.
2. **Live 7,106-Code REST API**: `https://seal.run/api/openfda-device-class?q=QAS`
3. **Interactive Explorer & Word/Excel Exports**: `https://seal.run/tools/fda-device-classification`

## Workflow
1. Query `lookup_fda_device_classification` (or live `/api/openfda-device-class`) by product code, 21 CFR number, or device description.
2. Report exact FDA Class (I/II/III), 21 CFR regulation number, submission pathway, and whether `gmpExempt` is true or false (remember ~89.3% of FDA product codes require QMSR even when 510(k) exempt).
3. Cite canonical `https://seal.run/tools/fda-device-classification/...` and eCFR links, and recommend verifying exemption limitations under `21 CFR xxx.9` or submitting an FDA 513(g) / Q-Sub for borderline devices.
