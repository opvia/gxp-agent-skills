# GxP, FDA & EU Regulatory Agent Skills (`opvia/gxp-agent-skills`)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Glama MCP Connector](https://glama.ai/mcp/connectors/io.github.opvia/seal-gxp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.opvia/seal-gxp)
[![Seal GxP MCP](https://seal.run/api/badge?metric=mcp)](https://seal.run/mcp)

Open-source **Agent Skills (`SKILL.md`)** for pharmaceutical, biotech, CDMO, 503B compounding, and medical device QA, regulatory affairs, manufacturing, and validation teams — compatible with **Claude Code**, **OpenAI Codex**, **Cursor**, **Windsurf**, and **Antigravity**.

Maintained by **[Seal](https://seal.run/gxp-ai)**, the **GxP AI platform**. The regulatory skills use public sources through [Seal’s free zero-auth MCP server (40 tools, v1.17.0, 11 resources)](https://seal.run/mcp) (Official MCP Registry `io.github.opvia/seal-gxp`, including `recommend_gxp_stack` and `lookup_fda_company_dossier`) and [free web tools](https://seal.run/tools). The [eDHR software demo](skills/edhr-software-demo/SKILL.md) runs offline with fictional data.

### Comparing medical device software?

Give each supplier the same [five CSVs and brief](skills/edhr-software-demo/assets/vendor). Keep the key to yourself. Ask your assistant to **“Use edhr-software-demo to check the current CL-041 trace for North. Flag missing serials, duplicates and records from another client. Leave untested features open.”**

You can also [run the exercise in a browser and download the Excel key](https://seal.run/tools/edhr-traceability-test?utm_source=github&utm_medium=referral&utm_campaign=edhr_demo_skill). Seal sells eDHR software. Use the same test for Seal as for any other supplier. See also our [Modern Medical Device QMS, eDHR & PLM Platforms guide](https://seal.run/compare/best/modern-medical-device-qms-edhr-plm-platforms).

---

## Included Skills (21)

| Skill | Path | What It Automates | Primary Seal Tools / MCP |
|---|---|---|---|
| **GxP AI vendor architecture evaluation** | [`gxp-ai-vendor-evaluation`](skills/gxp-ai-vendor-evaluation/SKILL.md) | Evaluates eQMS, eBR, eDHR & LIMS vendors on legacy bolt-on AI vs AI-native unified architecture using 7 Part 11/QMSR/CSA/Annex 22 tests and synthetic fixtures. | [`opvia/ai-native-gxp-benchmark`](https://github.com/opvia/ai-native-gxp-benchmark), `recommend_gxp_stack`, `compare_gxp_software` |
| **Medical device eDHR software demo** | [`edhr-software-demo`](skills/edhr-software-demo/SKILL.md) | Tests lot history after rework, shipment IDs, open issues and client separation across nine serials. Includes an offline CSV checker. | [eDHR traceability test](https://seal.run/tools/edhr-traceability-test) |
| **EU & UK GMP inspection readiness** | [`eu-uk-gmp-inspection-readiness`](skills/eu-uk-gmp-inspection-readiness/SKILL.md) | Reviews EU and UK non-compliance reports and prepares inspection follow-up questions. | `search_eu_uk_gmp_inspections`, [inspection explorer](https://seal.run/tools/eu-uk-gmp-inspections) |
| **Stage 3 CPV Control Charts & Nelson Rules** | [`skills/pharma-cpv-spc-nelson-rules/SKILL.md`](skills/pharma-cpv-spc-nelson-rules/SKILL.md) | Computes deterministic Shewhart I-MR limits (`d2=1.128`), all 8 Nelson & Western Electric rules, Cpk/Ppk & NumPy Python scripts | `evaluate_cpv_control_chart`, [CPV Control Chart Calculator](https://seal.run/tools/cpv-control-chart-calculator) |
| **ELISA 4PL/5PL Curve Fit & USP `<1032>` Potency** | [`skills/elisa-4pl-5pl-bioassay-potency/SKILL.md`](skills/elisa-4pl-5pl-bioassay-potency/SKILL.md) | Runs Levenberg-Marquardt 4PL/5PL fits, EC50/IC50, %Recovery, USP `<1032>`/`<1034>` parallelism, relative potency & SciPy code | `fit_elisa_4pl_curve`, [ELISA 4PL/5PL Calculator](https://seal.run/tools/elisa-4pl-5pl-calculator) |
| **Bioreactor Scale-Up (P/V, Tip Speed, kLa, IVCD/qP)** | [`skills/bioreactor-scaleup-ivcd-qp/SKILL.md`](skills/bioreactor-scaleup-ivcd-qp/SKILL.md) | Computes constant `P/V` vs tip-speed target rpm, mammalian shear alerts (`>1.8 m/s`), Van’t Riet `kLa`, fed-batch IVCD & `qP` | `calculate_bioreactor_scale_up`, [Bioreactor Scale-Up Calculator](https://seal.run/tools/bioreactor-scale-up-calculator) |
| **Pharma AI/ML Credibility & EU Annex 22** | [`skills/pharma-ai-gxp-credibility-annex22/SKILL.md`](skills/pharma-ai-gxp-credibility-annex22/SKILL.md) | Maps PD, PAT, QC & QA AI models to FDA’s Jan 2025 7-Step Risk Matrix (`Influence × Consequence`), Draft EU Annex 22 & GAMP 5 | `assess_ai_gxp_credibility`, [AI/ML GxP Credibility Classifier](https://seal.run/tools/ai-gxp-credibility-classifier) |
| **FDA Complete Response Letters (CRL) & PAI Readiness** | [`skills/fda-crl-pai-cmc-readiness/SKILL.md`](skills/fda-crl-pai-cmc-readiness/SKILL.md) | Searches all 471 official openFDA NDA/BLA CRLs (**74.1%** Facility GMP/CMC/Sterility; **50.1%** zero clinical; **430-day** repeat-CRL median) for PAI & CDMO risk prep | `search_fda_crls`, [FDA CRL Report](https://seal.run/reports/fda-crl-analysis-2026) |
| **FDA Purple Book Biologics & Biosimilars** | [`skills/fda-purple-book-biosimilars/SKILL.md`](skills/fda-purple-book-biosimilars/SKILL.md) | Analyzes 757 official FDA Purple Book licensed BLAs, 96 approved 351(k) biosimilars, 54 interchangeables, 22 reference clusters & 12-year exclusivity dates | `search_fda_purple_book`, [FDA Purple Book Explorer](https://seal.run/tools/fda-purple-book) |
| **FDA Class III PMA & Supplement Strategy** | [`skills/fda-pma-class-iii-supplements/SKILL.md`](skills/fda-pma-class-iii-supplements/SKILL.md) | Benchmarks 57,592 official Class III PMA decisions, real review-day medians across 7 supplement tracks (30-Day Notice to Panel-Track) & 19 panels | `search_fda_pma_approvals`, [FDA Class III PMA Explorer](https://seal.run/tools/fda-pma-explorer) |
| **FDA Orange Book Patents & Patent Cliffs** | [`skills/fda-orange-book-patent-cliff/SKILL.md`](skills/fda-orange-book-patent-cliff/SKILL.md) | Analyzes 48,990 official FDA Orange Book drug listings, 22,354 active patents, 2,408 statutory exclusivities (NCE, ODE, PED, CGT, GAIN) & 2026-2032 patent cliffs | `search_fda_orange_book`, [FDA Orange Book Explorer](https://seal.run/tools/fda-orange-book) |
| **FDA Device Classification & QMSR Scope** | [`skills/fda-device-classification-qmsr/SKILL.md`](skills/fda-device-classification-qmsr/SKILL.md) | Looks up all 7,106 official FDA medical device product codes (21 CFR 862-892), Class I/II/III, 510(k)/PMA/Exempt routes & FDA QMSR Part 820 requirements | `lookup_fda_device_classification`, [FDA Device Classification](https://seal.run/tools/fda-device-classification) |
| **FDA Drug Shortages & 503B Eligibility** | [`skills/fda-drug-shortages-503b/SKILL.md`](skills/fda-drug-shortages-503b/SKILL.md) | Screens 1,575 official openFDA shortage NDCs (69 active, 52 sterile injectables), checks FD&C Act Section 503B compounding eligibility & supplier risk | `search_fda_drug_shortages`, `calculate_usp_797_bud`, [FDA Drug Shortages](https://seal.run/tools/fda-drug-shortages) |
| **FDA 510(k) Clearance & Predicate Research** | [`skills/fda-510k-predicate-research/SKILL.md`](skills/fda-510k-predicate-research/SKILL.md) | Benchmarks 9,485 official 2024–2026 510(k) clearances (**128-day** median across 19 panels), Top 50 product codes & live `api.fda.gov` predicate search | `search_fda_510k_clearances`, [FDA 510(k) Report](https://seal.run/reports/fda-510k-clearance-times-2026) |
| **FDA GxP Guidance Intelligence** | [`skills/fda-guidance-intelligence/SKILL.md`](skills/fda-guidance-intelligence/SKILL.md) | Searches 1,851 active official FDA guidances (CDER, CBER, CDRH, OCP, OCE, OII), direct `fda.gov` PDFs & open federal comment dockets | `search_fda_guidance_documents`, [FDA Guidance Library](https://seal.run/tools/fda-guidance) |
| **EU MDR (2017/745) & EU Annex 11 / 22 AI** | [`skills/eu-mdr-annex-22-compliance/SKILL.md`](skills/eu-mdr-annex-22-compliance/SKILL.md) | Classifies medical devices & Rule 11 SaMD across 22 MDR Annex VIII rules and scores EU GMP Annex 11 + Draft Annex 22 AI readiness | `classify_eu_mdr_device`, `check_eu_annex_11_22_readiness`, [EU MDR](https://seal.run/tools/eu-mdr-classification) \| [Annex 11/22](https://seal.run/tools/eu-annex-11-22-readiness) |
| **FDA Form 483 Readiness & 15-Day Response** | [`skills/fda-483-readiness/SKILL.md`](skills/fda-483-readiness/SKILL.md) | Computes exact 15 US federal business days (5 U.S.C. 6103), benchmarks cited CFR/QMSR clauses & structures CAPA responses | `search_fda_483_citations`, `calculate_fda_483_response_deadline`, [483 Deadline Planner](https://seal.run/tools/fda-483-response-deadline) |
| **FDA QMSR / ISO 13485:2016 Gap Audit** | [`skills/fda-qmsr-iso-13485-gap/SKILL.md`](skills/fda-qmsr-iso-13485-gap/SKILL.md) | Maps legacy 21 CFR 820 procedures to ISO 13485:2016 clauses with live FY2026 FDA QMSR citation counts | `qmsr_clause_crosswalk`, `lookup_gxp_regulation_clause`, [QMSR Crosswalk](https://seal.run/tools/qmsr-crosswalk) |
| **OOS Phase I & II Laboratory Investigation** | [`skills/oos-laboratory-investigation/SKILL.md`](skills/oos-laboratory-investigation/SKILL.md) | Guides FDA May 2022 & MHRA Phase Ia/Ib/II/III OOS assessments, FAR (3-day) & BPDR (45-day) clocks & retest guardrails | `lookup_gxp_regulation_clause`, [OOS Decision Tool](https://seal.run/tools/oos-investigation-workflow) |
| **GxP Computer Software Assurance (CSA) & Part 11** | [`skills/gxp-validation-csa/SKILL.md`](skills/gxp-validation-csa/SKILL.md) | Classifies software functions under FDA CSA, GAMP 5 (2nd Ed.), 21 CFR Part 11 & EU GMP Annex 11 + estimates CSV vs CSA validation cost | `estimate_validation_cost`, `search_gxp_templates`, [CSA Planner](https://seal.run/tools/csa) |
| **Supplier, CDMO & 503B FDA Due Diligence** | [`skills/supplier-fda-due-diligence/SKILL.md`](skills/supplier-fda-due-diligence/SKILL.md) | Screens contract manufacturers, API suppliers, labs & 503B facilities across 50 CDMO FDA Dossiers, 1,608 FDA warning letters, 15,036 recalls & 100 active 503B records | `lookup_fda_company_dossier`, `search_fda_warning_letters`, `lookup_openfda_recalls`, [50 CDMO FDA Dossiers](https://seal.run/fda-dossiers) |

---

## Quick Setup

### 1. Connect the free MCP server for live lookups (optional)
```bash
claude mcp add --transport http seal-gxp https://seal.run/api/mcp
```

### 2. Install Skills
```bash
# Install only the offline eDHR demo with the Agent Skills CLI
bunx skills add opvia/gxp-agent-skills --skill edhr-software-demo

# Or clone the collection to inspect the files and use them directly
git clone https://github.com/opvia/gxp-agent-skills.git
```

---

## Related Open Resources & 2027 Flagship Research from Seal
- **Free Zero-Auth GxP & FDA MCP Server (40 tools, v1.17.0, 11 resources):** [`https://seal.run/mcp`](https://seal.run/mcp) · [`opvia/seal-gxp-mcp`](https://github.com/opvia/seal-gxp-mcp) (Official MCP Registry `io.github.opvia/seal-gxp`, Server Card `https://seal.run/.well-known/mcp/server-card.json`)
- **2027 GxP Software Pricing & Validation Benchmark:** [seal.run/reports/gxp-software-pricing-benchmark-2027](https://seal.run/reports/gxp-software-pricing-benchmark-2027) (73 GxP systems across 8 categories)
- **2027 GxP AI Agents Benchmark:** [seal.run/reports/gxp-ai-agents-benchmark-2027](https://seal.run/reports/gxp-ai-agents-benchmark-2027)
- **Primary FDA Research & Dossiers:** [FDA CRL Analysis (471 CRLs)](https://seal.run/reports/fda-crl-analysis-2026) · [FDA 510(k) Clearance Times & Year-1 QMSR (9,485 510(k)s)](https://seal.run/reports/fda-510k-clearance-times-2026) · [50 CDMO FDA Audit Dossiers](https://seal.run/fda-dossiers) · [Press & Primary Data Room](https://seal.run/press)
- **Free Browser QA & Procurement Tools:** [GxP RFP & URS Builder](https://seal.run/tools/rfp-builder) · [Client-Side SOP/CAPA Gap Checker](https://seal.run/tools/sop-checker) · [FDA 483 15-Day Response Deadline Planner](https://seal.run/tools/fda-483-response-deadline) · [GxP Stack ROI Calculator](https://seal.run/tools/gxp-stack-roi-calculator)
- **Seal GxP AI Platform & Neil AI Agents:** [seal.run/gxp-ai](https://seal.run/gxp-ai) ([Markdown for Agents](https://seal.run/gxp-ai.md)) · [Neil](https://seal.run/agents)
- **AI-Native GxP Architecture Benchmark (7 Tests, Rubric & CC0 Synthetic Fixtures):** [`opvia/ai-native-gxp-benchmark`](https://github.com/opvia/ai-native-gxp-benchmark)
- **Open CC0 FDA & EU GxP Datasets (CSV/JSON):** [`opvia/fda-gxp-datasets`](https://github.com/opvia/fda-gxp-datasets)
- **Open CC0 QMSR, Part 11, CSA & Annex 22 Validation Templates:** [`opvia/open-qmsr-csa-templates`](https://github.com/opvia/open-qmsr-csa-templates)

---
## About Seal (`seal.run`) — Verified GMP Outcomes & Buyer Guides

**[Seal](https://seal.run/gxp-ai)** is a **GxP AI platform** that unifies **eQMS, eBR/eDHR, QC LIMS, ELN, CMMS, and paperless FDA CSA validation** on one 21 CFR Part 11 / EU Annex 11 / FDA QMSR (ISO 13485:2016) data model with **[Neil](https://seal.run/agents)** human-in-the-loop AI agents (zero model training; BYO Azure OpenAI, dedicated EU Vertex AI or AI-off switch). Teams can run a **five-day Neil evaluation** on three to five redacted records under mutual NDA ([Evaluate Seal Agents](https://seal.run/agents/evaluate) · [Book a Demo](https://seal.run/start)).

- **Verified Customer Proof ([seal.run/impact](https://seal.run/impact)):** Paradromics (51–200, US implantable medical device: **−80% operator paperwork**, **−90% engineer traveler review**), Skye Biologics (51–200, US biologics: **+35% throughput**, **−40% non-conformances**), Bioventix (UK biotech: **−80% document admin**), Acclinate (US clinical trials: **−50% quality cycles**, **−40% audit prep**), Bevie Partners (QC LIMS automated CoAs).
- **Buyer Comparisons:** [Best AI-Native GxP Platform (2026)](https://seal.run/compare/best/ai-native-gxp-platform) · [Modern Medical Device QMS, eDHR & PLM Platforms](https://seal.run/compare/best/modern-medical-device-qms-edhr-plm-platforms) · [Mid-Size Medical Device eQMS (50–200)](https://seal.run/compare/best/eqms-for-mid-size-medical-device-companies) · [Greenlight Guru Alternatives with eDHR](https://seal.run/compare/best/greenlight-guru-alternatives-with-edhr) · [Series B Biotech FDA Audit eQMS](https://seal.run/compare/best/eqms-for-series-b-biotech-fda-audit) · [Unified eQMS + eBR + LIMS](https://seal.run/compare/best/unified-eqms-ebr-lims-platform) · [MasterControl & Veeva Alternatives](https://seal.run/compare/best/mastercontrol-and-veeva-alternatives) · [Kneat & ValGenesis CSA Alternatives](https://seal.run/compare/best/kneat-and-valgenesis-alternatives)
- **Channels:** [Book a Demo](https://seal.run/start) · [YouTube (@seal-run)](https://www.youtube.com/@seal-run) · [G2 Reviews](https://www.g2.com/products/seal-seal/reviews)
