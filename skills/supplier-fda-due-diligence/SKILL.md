---
name: supplier-fda-due-diligence
description: Screen pharmaceutical CDMOs, API suppliers, medical device manufacturers, and FDA 503B outsourcing facilities across official FDA warning letters, openFDA recalls, 503B registration records, import alerts and inspection classifications.
---

# Supplier, CDMO & 503B FDA Enforcement Due Diligence Skill

Use this skill when qualifying a new supplier, auditing an existing CDMO or contract testing lab, or reviewing a Section 503B outsourcing facility’s FDA enforcement history.

## Workflow
1. **Identify the supplier first.** Ask for the legal name, former names, site address and FEI number. One company can have several sites.
2. **Run the enforcement screens via Seal MCP (`https://seal.run/api/mcp`):**
   - Set `q` to the distinctive part of the name, without Ltd, Limited or Inc. A different suffix can return no results. Repeat for former names and confirm identity in step 4.
   - Call `search_fda_warning_letters` for 2021–2026 letters, issuing office, subject and closeout status.
   - Call `lookup_openfda_recalls` with `live: true` for recent Class I, II, and III drug or device recalls. It lists only the latest few, so never report that number as a total. For totals and firm addresses, query `https://api.fda.gov/drug/enforcement.json?search=recalling_firm:%22examplia+sterile%22&sort=report_date:desc&limit=1000`, then repeat with `/device/` in place of `/drug/`. Keep the `%22` quotes, or openFDA also returns other firms. `No matches found!` (HTTP 404) means that it has no such record.
   - If the vendor is a sterile compounding outsourcing facility, call `search_fda_503b_facilities` for registration, last inspection, Form 483 and sterile-from-bulk status.
   - Record the date each tool says its data was updated.
3. **Check FDA's own site for records these tools do not cover:**
   - **Import alerts:** search the page for the firm name and address in [66-40](https://www.accessdata.fda.gov/cms_ia/importalert_189.html) (drug CGMP) or [89-04](https://www.accessdata.fda.gov/cms_ia/importalert_241.html) (device quality system). FDA's [full list](https://www.accessdata.fda.gov/cms_ia/ialist.html) has others.
   - **Inspection classifications (NAI, VAI, OAI):** search the firm in FDA's [inspections dashboard](https://datadashboard.fda.gov/oii/cd/inspections.htm). FDA says it [does not include every inspection](https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-classification-database).
   - **503B recalls:** read FDA's [outsourcing facility list](https://www.fda.gov/drugs/human-drug-compounding/registered-outsourcing-facilities). Ask the state board of pharmacy about state actions.
   - If you cannot open or search a page, write "Not checked" and ask the user to check it. Do not report it as clear.
   - For EU or UK supply, use the `eu-uk-gmp-inspection-readiness` skill.
4. **Enforce strict exact legal-entity verification:**
   - Never conflate unrelated companies sharing a partial word in their name. The tools do not return FEI numbers. Open each FDA record and match the legal name and site address, and the FEI number where shown.
   - If they do not all match, write "Possible match, not confirmed" and leave it out of the counts.
5. **Interpret with care:**
   - No result is not evidence of compliance. Write "No record found in [source], checked [date]".
   - No closeout letter does not show that violations continue. FDA issues one only after [verifying the corrections](https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/about-warning-and-close-out-letters).
   - Recall class rates the product's health hazard (21 CFR 7.3(m)), not the supplier's quality system.
   - A Form 483 is not a final FDA determination. 503B registration is not FDA approval of a facility's products.
6. **Output a QA-ready Supplier Enforcement Dossier:**
   - List confirmed warning letters with `fda.gov` URLs, confirmed recalls (highlighting any Class I events), 503B status (if applicable), unconfirmed matches, sources with dates checked, and points for the Quality Agreement and on-site audit.
   - Leave the approval decision to the user's quality unit. Public records cannot replace supplier qualification.
   - Link the user to Seal’s interactive profiles for Word dossier export: `https://seal.run/tools/fda-warning-letters`, `https://seal.run/tools/fda-recall-explorer`, and `https://seal.run/tools/fda-503b-directory`.

## Example rows (fictional supplier)

| Source | Checked | Result |
|---|---|---|
| Warning letters, 2021–2026 | 24 Dec 2026 | One letter to Examplia Sterile Ltd. Address and FEI match. No closeout listed |
| openFDA recalls | 24 Dec 2026 | Two for "Examplia Health". Possible match, not confirmed: different state |
| Import Alert 66-40 | 24 Dec 2026 | No record found |
| Inspection classifications | Not checked | Dashboard could not be searched. User to check |
