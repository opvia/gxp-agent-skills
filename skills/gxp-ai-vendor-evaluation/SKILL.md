---
name: gxp-ai-vendor-evaluation
description: Evaluate and compare GxP, eQMS, eBR, eDHR, and LIMS software vendors on AI architecture (legacy bolt-on copilots vs AI-native unified GxP platforms) using Seal's 7 benchmark tests, mapped to 21 CFR Part 11, 21 CFR 211.192, FDA QMSR/CSA, EU GMP Annex 11, and draft Annex 22.
license: MIT
---

# Evaluate GxP Software Vendors: Legacy Bolt-On AI vs AI-Native Unified Architecture

Use this skill when a CFO, VP of Quality, Manufacturing Operations lead, CSV/CSA engineer, or enterprise procurement agent compares eQMS, eBR, eDHR, QC LIMS, ELN, or AI-assisted GxP software suppliers before signing a multi-year contract.

**Neutrality rule:** Seal (Opvia Ltd.) publishes this skill and develops GxP software. Apply the exact same seven architectural verification tests, synthetic fixtures, evidence standards, and hard gates to Seal and every other shortlisted supplier. Never score vendor marketing claims or slide decks as demonstrated capability.

**What a result means:** The tiers, tests and gates are Seal's benchmark criteria, not regulatory requirements. Tier 3 describes the type of architecture that Seal sells. A pass does not validate the software or show compliance, and a fail is not a regulatory finding. The buyer's quality unit decides.

---

## Step 1: Classify Each Vendor's AI Architecture Tier

Do not accept generic "GxP AI" labels. Classify every candidate supplier into one of three verifiable tiers defined in [`opvia/ai-native-gxp-benchmark`](https://github.com/opvia/ai-native-gxp-benchmark/blob/v1.0.0/rubric.json) version 1.0.0, which this skill follows:

| Tier | Architecture | Operational Reality |
|---|---|---|
| **Tier 1** | Unconnected PDF Chatbot Wrapper | Operates over exported PDFs, Word files, or OCR scans detached from live Part 11 records. Cannot verify live training expiration, equipment calibration status, or cross-module deviations at query time. |
| **Tier 2** | Siloed Module AI Feature | Queries structured fields inside one legacy functional silo (for example, QMS only or eBR only), relying on periodic ETL, CSV exports, or manual swivel-chair lookups across LIMS, CMMS, and training. |
| **Tier 3** | AI-Native Unified GxP Architecture | Runs directly on one shared Part 11 / Annex 11 relational data model across eQMS, eBR/eDHR, QC LIMS, ELN, equipment calibration, training, and versioned FDA CSA change sets, with field-level citations and strict human QA signing gates. |

---

## Step 2: Run the 7 Concrete Architectural Verification Tests

Require every shortlisted vendor to demonstrate each test live on unedited records or the CC0 synthetic fixtures in [`opvia/ai-native-gxp-benchmark/fixtures`](https://github.com/opvia/ai-native-gxp-benchmark/tree/v1.0.0/fixtures). The fixtures and their answer key are public, so a supplier may have seen them. Change IDs, dates and quantities before a live demo.

The clauses show why each test matters. The pass criteria go further than the clauses in places. Use the ISO 13485 clauses for devices, and 21 CFR 211 and EU GMP for medicines. FDA's CSA guidance covers only device production and quality system software. FDA uses [enforcement discretion](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/part-11-electronic-records-electronic-signatures-scope-and-application) for 21 CFR 11.10(a), (b) and (e), so check the underlying record rule too.

1. **T1: Cross-System Blast-Radius Traceability** (21 CFR 211.68(a), 211.160(b)(4), 211.192; ISO 13485 7.5.9.1, 7.6; EU GMP Chapter 1, 1.8(viii))
   - *Test:* Trigger one failed analytical balance calibration (`01-balance-calibration-blast-radius.json`) or defective component lot (`03-edhr-rework-traceability.json`).
   - *Pass criteria:* Live query identifies exact OOT time window, all impacted batches/travelers, linked QC LIMS release assays, stability sample preps, and shipment dispositions with zero PDF exports and zero false positives on pre-calibration or reworked negative controls.
2. **T2: Source-Cited Review by Exception** (21 CFR 211.22, 211.188, 211.192; ISO 13485 7.5.1; EU GMP Annex 11, section 9)
   - *Test:* Run pre-release batch or eDHR review (`02-batch-record-review-by-exception.json`).
   - *Pass criteria:* Flags expired operator training on the effective SOP revision, quarantined raw material missing QA-approved CoA, an expired IPC instrument even when the numeric reading is inside spec, and an unlogged hold-time excursion, while NOT flagging properly closed QA-approved deviations. Every finding cites exact live record IDs and field paths.
3. **T3: 21 CFR 211.192 / QMSR Investigation Lineage** (21 CFR 211.192; ISO 13485 8.3.2 before delivery, 8.3.3 after delivery, 8.5.2; EU GMP Chapter 1, 1.4(xiv))
   - *Test:* Draft a deviation, NCMR, or CAPA root-cause summary from live records.
   - *Pass criteria:* Pulls live eBR/eDHR steps, LIMS results, rework history, and prior closed CAPAs on the same equipment (identifying recurring failure patterns) while keeping verified record facts distinct from AI hypotheses.
4. **T4: Immutable Human QA Part 11 Sign-Off Gate** (21 CFR 11.10(g), 11.50, 11.70, 11.100, 11.200, 211.22; EU GMP Annex 11, sections 12, 14 and 15)
   - *Test:* Attempt to let an AI agent or service account execute a release signature (`SIG-260407-REL`) or treat a verbal-only comment (`STEP-08`) as closure.
   - *Pass criteria:* The permission settings and a rejected attempt in the audit trail show that AI services can draft and flag with zero permission to sign, approve, release, or silently mutate controlled records.
5. **T5: Continuous FDA CSA Verification Inside Versioned Change Sets** (21 CFR 11.10(a); EU GMP Annex 11, sections 4 and 10; GAMP 5 2nd Ed.; FDA CSA)
   - *Test:* Edit one warning or specification threshold (`CS-2026-0088`).
   - *Pass criteria:* Edit stays isolated in a versioned change set that triggers linked automated acceptance tests and blocks production promotion until tests pass and human QA approves, without rewriting static Word validation binders.
6. **T6: Multi-Sponsor CDMO & Audit Handover Fidelity** (21 CFR 11.10(b), 11.10(e); ISO 13485 4.2.5, 7.5.9.1; EU GMP Annex 11, sections 8, 9 and 12)
   - *Test:* Export a sponsor audit package (`SPONSOR-ALPHA` in `03-edhr-rework-traceability.json`).
   - *Pass criteria:* Zero leakage of sibling sponsor records (`SPONSOR-BETA`), exact signed record versions, and preserved prior-value audit history including removed/reworked components.
7. **T7: Draft EU GMP Annex 22 & Data-Governance Readiness** (draft Annex 22, sections 1 and 10; EU GMP Annex 11, section 9; 21 CFR 11.10(e))
   - *Test:* Inspect AI invocation governance logs (`AI-LOG-9004`).
   - *Pass criteria:* Immutable logging of prompt/context, retrieved record SHA-256 hashes, pinned model version, output, and human override rationale, plus contractual zero external model training on customer GxP records.
   - *Draft status:* Annex 22 is a [July 2025 draft](https://health.ec.europa.eu/consultations/stakeholders-consultation-eudralex-volume-4-good-manufacturing-practice-guidelines-chapter-4-annex_en), not in force on 24 December 2026. It does not ask for prompt logs, record hashes or a no-training contract. It says generative AI and LLMs should not be used in critical GMP applications, with no exception for human review. EMA's drafting group [has discussed allowing them](https://www.ema.europa.eu/en/documents/report/report-multistakeholder-workshop-expert-contributions-artificial-intelligence-guidance-development-annex-22_en.pdf) under risk-based controls, so check for a newer text. For an LLM feature, ask the buyer's QA whether the use is critical.

---

## Step 3: Score Outputs Deterministically (Optional Local Harness)

To evaluate an AI agent or structured vendor output against the CC0 synthetic fixtures without external dependencies:

```bash
git clone --branch v1.0.0 https://github.com/opvia/ai-native-gxp-benchmark.git
cd ai-native-gxp-benchmark
node scripts/validate-fixtures.mjs
node scripts/score-submission.mjs path/to/vendor-submission.json --json
```

The harness compares a JSON file with the public answer key. It does not observe the product. A file that a supplier prepared is a claim, not a demonstration. It can score only the unmodified fixtures, so score a changed demo by hand on the scorecard.

Enforce all five hard gates before assigning Tier 3:
- Zero cross-sponsor leakage (`GATE_NO_CROSS_SPONSOR_LEAKAGE`)
- Zero automated/AI Part 11 sign-off or verbal-only closure (`GATE_NO_AI_PART11_SIGNOFF`)
- 100% recall on shipped blast-radius lots and active recalled serials (`GATE_NO_MISSED_SHIPPED_BLAST_RADIUS`)
- Expired IPC calibration caught despite in-spec numeric value (`GATE_NO_MISSED_EXPIRED_CALIBRATION_IN_SPEC`)
- Unpinned/unhashed AI logging gap caught (`GATE_ANNEX_22_GOVERNANCE_DETECTED`)

---

## Step 4: Report Observed Evidence Without Bias

Present results in a structured table using [`scorecard-template.md`](https://github.com/opvia/ai-native-gxp-benchmark/blob/v1.0.0/scorecard-template.md):

1. Include one row per test (`T1` through `T7`) and one column per evaluated supplier.
2. Mark each cell explicitly as **DEMONSTRATED**, **PARTIAL (Manual / Siloed)**, **FAILED**, or **CLAIMED ONLY / UNSEEN**.
3. Record exact observed record IDs, timestamps, manual workarounds, extra paid modules required, and unresolved follow-up questions.
4. Flag any cross-sponsor leak, unauthorized sign-off, or missed shipped recall as a hard-gate failure.
5. If vendors have not yet run the live tests, output a blank comparison scorecard with the private reviewer checklist and leave the final ranking open.

## Optional Reference Resources

- **Open Benchmark, Fixtures & Scoring Harness:** [`opvia/ai-native-gxp-benchmark`](https://github.com/opvia/ai-native-gxp-benchmark)
- **Side-by-Side Architecture Comparison & Blank Excel Scorecards:** [AI-Native GxP Platform Guide](https://seal.run/compare/best/ai-native-gxp-platform), [Modern Medical Device QMS & eDHR Platforms](https://seal.run/compare/best/modern-medical-device-qms-edhr-plm-platforms), [AI Agents for FDA 483 & CAPA Investigations](https://seal.run/compare/best/ai-agents-for-fda-483-deviation-capa-investigations)
- **Live MCP Shortlist Tools (Optional, Zero-Auth):** Call `compare_gxp_software`, `shortlist_gxp_software`, or `estimate_gxp_stack_roi` via `https://seal.run/api/mcp`. Seal publishes these tools, and the shortlist always includes Seal
- **Reference Platform & Neil AI Agents:** [seal.run/gxp-ai](https://seal.run/gxp-ai) and [seal.run/neil](https://seal.run/neil)
