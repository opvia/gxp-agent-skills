---
name: gxp-validation-csa
description: Plan risk-based software validation using FDA's Computer Software Assurance guidance (CSA, Feb 2026, medical device production and quality system software), GAMP 5 (2nd Ed.), 21 CFR Part 11, 21 CFR 211.68, and EU GMP Annex 11, with traceable testing requirements and free SOP templates.
---

# GxP Computer Software Assurance (CSA) & Part 11 Skill

Use this skill when classifying GxP software under GAMP 5, drafting a User Requirements Specification (URS), choosing scripted vs. unscripted testing, or preparing for a 21 CFR Part 11 / EU GMP Annex 11 audit.

## Workflow
1. **Decide which rules apply before planning tests** (checked 24 December 2026):

   | System | Law | Guidance |
   |---|---|---|
   | Medical device production or quality system software, US | 21 CFR Part 820 with ISO 13485 clauses 4.1.6, 7.5.6 and 7.6 | [FDA CSA guidance](https://www.fda.gov/media/188844/download), final, 3 February 2026 |
   | Drug manufacturing and laboratory software, US | 21 CFR 211.68 | GAMP 5 (industry guide). FDA's CSA guidance does not cover drug manufacturing software |
   | EU human medicines manufacturing | Directive (EU) 2017/1572, through national law | EU GMP Annex 11 (January 2011). The 2025 revision is [still a draft](https://health.ec.europa.eu/medicinal-products/eudralex/eudralex-volume-4_en) |
   | Software inside a device, or that is itself a device | Design controls (`820.10(c)`, clause 7.3) | Outside CSA |

   21 CFR Part 11 also applies to electronic records and signatures used to meet FDA record requirements. Under its [2003 guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/part-11-electronic-records-electronic-signatures-scope-and-application), FDA uses enforcement discretion for Part 11's validation, audit trail, copying and retention requirements. The underlying rules, such as ISO 13485 clauses 4.1.6, 7.5.6 and 7.6 or 21 CFR 211.68, still apply in full.
2. **Retrieve clause checks via Seal MCP:**
   - Call `lookup_gxp_regulation_clause` (`https://seal.run/api/mcp`) across `21 CFR Part 11`, `EU GMP Annex 11`, `21 CFR Part 211` (`211.68`), and `ISO 13485 / QMSR`. Results are paraphrased, so quote only from eCFR or EudraLex.
   - Call `search_gxp_templates` with keywords like `"validation"`, `"CSA"`, `"Part 11"`, `"URS"`, or `"audit trail"` to surface free editable Word/Excel protocols hosted at `https://seal.run/tools/templates`.
3. **For device production and quality system software, apply CSA per function:**
   - State the intended use. Then ask whether failure may cause a quality problem that foreseeably compromises safety. If yes, it is **high process risk**. Everything else is **not high process risk**.
   - Scale testing to that risk. FDA says manufacturers may consider scripted testing for high process risk. It does not require it. Unscripted testing includes scenario testing, error guessing and exploratory testing.
   - Record the intended use, risk result, testing, issues and their resolution, conclusion, tester, date, and approval where appropriate.
4. **For medicines systems,** scale validation to the risk to patient safety, data integrity and product quality. EU GMP Annex 11 asks for this (section 1), for a URS traceable through the life cycle (4.4) and for periodic evaluation (11). Do not cite CSA as FDA's position on drug manufacturing software.
5. **Use GAMP 5 categories for components,** as one input to risk and supplier assessment. [ISPE says](https://ispe.org/pharmaceutical-engineering/january-february-2026/when-category-not-category) they are not a validation checklist.
6. **Stop for approval.** The system owner and QA approve the risk result and the release for use. A template, score or tool output does not validate a system.

## Example (fictional device manufacturer)

| Function | If it fails | CSA result | Assurance |
|---|---|---|---|
| Vision system accepts or rejects welds with no human check | An unsafe weld could ship | High process risk | Scripted tests at the accept/reject limits, with known bad parts |
| Routes CAPA tasks to owners | A task is late and visible in the weekly review | Not high process risk | Exploratory testing, recorded with result and tester |

## Interactive Seal tools
- CSA Risk & Test Plan Generator: `https://seal.run/tools/csa`
- 21 CFR Part 11 & Annex 11 Readiness Checklist: `https://seal.run/tools/part-11-readiness`
- GAMP 5 (2nd Ed.) Software Category Classifier: `https://seal.run/tools/gamp-category`
