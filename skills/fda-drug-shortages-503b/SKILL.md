---
name: fda-drug-shortages-503b
description: Screen live US FDA Drug Shortages, identify active sterile injectables, verify FD&C Act Section 503B active shortage-list compounding eligibility, and assess manufacturer NDC availability using Seal's verified openFDA MCP server.
---

# FDA Drug Shortages & Section 503B Compounding Eligibility

Use this skill when a 503B outsourcing facility, sterile CDMO, hospital pharmacy, or pharma supply-chain QA team asks whether a drug is currently on the US FDA Drug Shortage List, which manufacturers/NDCs are affected, or whether Section 503B shortage-list compounding applies.

## Procedure

1. **Query live FDA Drug Shortages via Seal MCP (`https://seal.run/api/mcp`)**
   - Call `search_fda_drug_shortages` with `q` (drug name, dosage form, or manufacturer), `mode: "current"` or `"injectable-current"`, and optional `category`.
   - Always report exact active vs total NDC counts, sterile injectable status, initial posting date, and last FDA update date returned by the tool.
2. **Verify Section 503B Statutory Conditions**
   - If `eligible503b: true` (`status === "Current"`), explain that under FD&C Act Section 503B(a)(2)(A)(ii), registered 503B outsourcing facilities may compound essentially a copy of an FDA-approved drug under full 21 CFR 211 CGMP controls ONLY while the drug remains on FDA's active shortage list.
   - Remind the QA team to verify live status on `fda.gov` immediately prior to batch initiation and check beyond-use dating via `calculate_usp_797_bud`.
3. **Cross-Check Supplier & Facility Compliance**
   - If the user asks about a specific 503B facility or supplier, call `search_fda_503b_facilities` and `lookup_openfda_recalls` to screen inspection and recall history.
4. **Cite Primary & Interactive Sources**
   - Always include the returned canonical `https://seal.run/tools/fda-drug-shortages/...` URL (and `.md` link) alongside official `open.fda.gov` / `fda.gov` references.
