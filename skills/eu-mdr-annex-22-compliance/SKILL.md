---
name: eu-mdr-annex-22-compliance
description: Classify medical devices and AI/SaMD software under EU MDR (2017/745) Annex VIII Rules 1 to 22 (including Rule 11), and check computerised systems and AI against EU GMP Annex 11, its draft revision and Draft Annex 22 (AI in GMP).
---

# EU MDR (2017/745) Classification & EU GMP Annex 11 / Draft Annex 22 (AI) Readiness

Use this skill when European, UK, or global MedTech and biopharma QA/RA/CSV teams need EU MDR device risk classification, GSPR deliverables, or an AI-in-GMP readiness check. The MDR covers devices. EU GMP covers medicines manufacturing. Legal status was checked on 24 December 2026.

## Procedure

1. **EU MDR (2017/745) Device & SaMD Classification**
   - Get the manufacturer's intended purpose first. Do not infer it from a product name.
   - Call `classify_eu_mdr_device` on Seal MCP (`https://seal.run/api/mcp`) with the matching `scenario`. Always send one, because the tool otherwise assumes `samd-routine`. Search rules with `q`. For Class I, also set `isSterile` or `isMeasuring`.
   - For software under Rule 11, choose by the worst foreseeable effect of the decision it informs:

     | Effect or function | Scenario | Class |
     |---|---|---|
     | Death or irreversible deterioration | `samd-death` | III |
     | Serious deterioration or surgical intervention, or vital-sign monitoring where changes mean immediate danger | `samd-serious` | IIb |
     | Other diagnostic or therapeutic decisions, or other physiological monitoring | `samd-routine` | IIa |
     | All other software | `samd-other` | I |

   - Check every rule that could apply. The strictest wins (Annex VIII, 3.5). Software that drives or influences a device takes that device's class (3.3). Compare with [MDCG guidance](https://health.ec.europa.eu/medical-devices-sector/new-regulations/guidance-mdcg-endorsed-documents-and-other-guidance_en) 2021-24 rev.1 and 2019-11 rev.1.
   - Report the class, rule and reasons, the Article 52 conformity route, and the Annex II and III technical documentation. Class I needs a post-market surveillance report (Article 85), not a PSUR. A PSUR is due at least every two years for IIa and at least annually for IIb and III (Article 86). An SSCP is needed for implantable and Class III devices, except custom-made and investigational ones (Article 32).
   - Editable rationale memo and Annex I GSPR checklist: `https://seal.run/tools/eu-mdr-classification`
2. **Check dates and other laws that may apply**
   - **Legacy devices:** [Article 120](https://eur-lex.europa.eu/eli/reg/2017/745/2026-11-09/eng) transition ends on 31 December 2027 for Class III and most IIb implantable devices, and 31 December 2028 for other IIb, IIa, sterile or measuring Class I devices, and devices that moved up from Class I. It applies only if the conditions in 120(3c) were met, including an application to a notified body by 26 May 2024.
   - **AI Act (Regulation (EU) 2024/1689):** a device with AI is high-risk if the AI is the device or a safety component and the device needs a notified body (Article 6(1)). Those duties apply from 2 August 2028, as amended by [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng).
   - **UK:** Great Britain applies the [UK MDR 2002](https://www.gov.uk/guidance/regulating-medical-devices-in-the-uk) and accepts CE-marked devices only until set dates. The EU MDR applies in Northern Ireland.
   - **Reform:** the MDR amendments in [COM(2025) 1023](https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025/0404%28COD%29) are not adopted. Do not apply them.
3. **EU GMP Annex 11 & Draft Annex 22 (AI in GMP) Readiness**
   - **In force:** Annex 11 and Chapter 4 (January 2011). **Drafts:** their revisions and the new [Annex 22](https://health.ec.europa.eu/consultations/stakeholders-consultation-eudralex-volume-4-good-manufacturing-practice-guidelines-chapter-4-annex_en) (consultation closed 7 October 2025). Check [EudraLex Volume 4](https://health.ec.europa.eu/medicinal-products/eudralex/eudralex-volume-4_en) for changes first.
   - Call `check_eu_annex_11_22_readiness` with optional `domain` (`"Annex 11"` or `"Draft Annex 22 (AI)"`) and keyword `q` for audit questions. Take section numbers from the draft itself, because the tool's Annex 22 numbers differ: 1 Scope, 2 Principles, 3 Intended Use, 4 Acceptance Criteria, 5 Test Data, 6 Test Data Independency, 7 Test Execution, 8 Explainability, 9 Confidence, 10 Operation.
   - Draft Annex 22 covers static models with deterministic output. It says models that keep learning, models with probabilistic output, generative AI and LLMs should not be used in critical GMP applications, with no exception for human review. In non-critical use, it makes qualified staff responsible for the outputs. EMA's drafting group [has discussed allowing LLMs](https://www.ema.europa.eu/en/documents/report/report-multistakeholder-workshop-expert-contributions-artificial-intelligence-guidance-development-annex-22_en.pdf) under risk-based controls, so this may change.
   - It asks for independent test data (6), change control, configuration control, drift monitoring, and records of human review where that review makes up for reduced testing (10). It does not mention source citations or prompts, so report those as recommendations.
   - Readiness scorer and Word/Excel crosswalk: `https://seal.run/tools/eu-annex-11-22-readiness`

## Stop and escalate

A regulatory professional confirms the class, and the notified body reviews it where one is needed. QA decides whether a GMP use is critical. A readiness score does not show compliance, and nobody can comply with a draft.

## Example (fictional device)

Intended purpose: software that analyses wound photographs to help a nurse choose a dressing. Proposed class: IIa, Rule 11 (`samd-routine`). Open question for RA: could a wrong output cause serious deterioration? If so, Class IIb.
