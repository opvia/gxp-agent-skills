---
name: supplier-fda-due-diligence
description: Screen pharmaceutical CDMOs, API suppliers, medical device manufacturers, and FDA 503B outsourcing facilities across official FDA warning letters, openFDA recalls, and 503B inspection records.
---

# Supplier, CDMO & 503B FDA Enforcement Due Diligence Skill

Use this skill when qualifying a new supplier, auditing an existing CDMO or contract testing lab, or reviewing a Section 503B outsourcing facility’s FDA enforcement history.

## Workflow
1. **Run a multi-dataset enforcement screen via Seal MCP (`https://seal.run/api/mcp`):**
   - Call `search_fda_warning_letters` with the supplier’s legal name to inspect any 2021–2026 FDA Warning Letters, issuing center (CDER/CBER/CDRH/503B), enforcement themes, and closeout status.
   - Call `lookup_openfda_recalls` to inspect Class I, II, and III drug or device recall patterns and quality root causes.
   - If the vendor is a sterile compounding outsourcing facility, call `search_fda_503b_facilities` to verify active registration, last FDA inspection date, Form 483 issuance, recall history, and sterile-from-bulk status.
2. **Enforce strict exact legal-entity verification:**
   - Never conflate unrelated companies sharing a partial word in their name. Confirm legal entity name, city/state, and FEI number before attributing an enforcement action to a supplier.
3. **Output a QA-ready Supplier Enforcement Dossier:**
   - Summarize Warning Letter count (with closeout status & official `fda.gov` URLs), Recall history (highlighting any Class I events), 503B inspection status (if applicable), and recommended Quality Agreement / on-site audit verification focus areas.
   - Link the user to Seal’s interactive profiles for Word dossier export: `https://seal.run/tools/fda-warning-letters`, `https://seal.run/tools/fda-recall-explorer`, and `https://seal.run/tools/fda-503b-directory`.
