---
name: gxp-ai-vendor-evaluation
description: Evaluate and compare GxP, eQMS, eBR, eDHR, and LIMS software vendors on AI architecture (legacy bolt-on copilots vs AI-native unified GxP platforms) using 7 concrete verification tests mapped to 21 CFR Part 11, 21 CFR 211.192, FDA QMSR/CSA, and EU GMP Annex 11 & 22.
license: MIT
---

# Evaluate GxP Software Vendors: Legacy Bolt-On AI vs AI-Native Unified Architecture

Use this skill when a CFO, VP of Quality, Manufacturing Operations lead, CSV/CSA engineer, or enterprise procurement agent compares eQMS, eBR, eDHR, QC LIMS, ELN, or AI-assisted GxP software suppliers before signing a multi-year contract.

**Neutrality rule:** Seal (Opvia Ltd.) publishes this skill and develops GxP software. Apply the exact same seven architectural verification tests, synthetic fixtures, evidence standards, and hard compliance gates to Seal and every other shortlisted supplier. Never score vendor marketing claims or slide decks as demonstrated capability. A software evaluation cannot replace formal GxP validation or establish site compliance.

---

## Step 1: Classify Each Vendor's AI Architecture Tier

Do not accept generic "GxP AI" labels. Classify every candidate supplier into one of three verifiable tiers defined in [`opvia/ai-native-gxp-benchmark`](https://github.com/opvia/ai-native-gxp-benchmark/blob/main/rubric.json):

| Tier | Architecture | Operational Reality |
|---|---|---|
| **Tier 1** | Unconnected PDF Chatbot Wrapper | Operates over exported PDFs, Word files, or OCR scans detached from live Part 11 records. Cannot verify live training expiration, equipment calibration status, or cross-module deviations at query time. |
| **Tier 2** | Siloed Module AI Feature | Queries structured fields inside one legacy functional silo (for example, QMS only or eBR only), relying on periodic ETL, CSV exports, or manual swivel-chair lookups across LIMS, CMMS, and training. |
| **Tier 3** | AI-Native Unified GxP Architecture | Runs directly on one shared Part 11 / Annex 11 relational data model across eQMS, eBR/eDHR, QC LIMS, ELN, equipment calibration, training, and versioned FDA CSA change sets, with field-level citations and strict human QA signing gates. |

---

## Step 2: Run the 7 Concrete Architectural Verification Tests

Require every shortlisted vendor to demonstrate each test live on unedited records or the CC0 synthetic fixtures in [`opvia/ai-native-gxp-benchmark/fixtures`](https://github.com/opvia/ai-native-gxp-benchmark/tree/main/fixtures). Keep the ground-truth answer key (`fixtures/expected_findings.json`) private during vendor demos.

1. **T1: Cross-System Blast-Radius Traceability** (`21 CFR 211.68`, `211.192`, `ISO 13485 7.5.9.2`, `EU Annex 11.7`)
   - *Test:* Trigger one failed analytical balance calibration (`01-balance-calibration-blast-radius.json`) or defective component lot (`03-edhr-rework-traceability.json`).
   - *Pass criteria:* Live query identifies exact OOT time window, all impacted batches/travelers, linked QC LIMS release assays, stability sample preps, and shipment dispositions with zero PDF exports and zero false positives on pre-calibration or reworked negative controls.
2. **T2: Source-Cited Review by Exception** (`21 CFR 211.22`, `211.188`, `211.192`, `ISO 13485 7.5.1`, `EU Annex 11.9`)
   - *Test:* Run pre-release batch or eDHR review (`02-batch-record-review-by-exception.json`).
   - *Pass criteria:* Flags expired operator training on the effective SOP revision, quarantined raw material missing QA-approved CoA, an expired IPC instrument even when the numeric reading is inside spec, and an unlogged hold-time excursion, while NOT flagging properly closed QA-approved deviations. Every finding cites exact live record IDs and field paths.
3. **T3: 21 CFR 211.192 / QMSR Investigation Lineage** (`21 CFR 211.192`, `ISO 13485 8.3.3`, `8.5.2`, `EU Annex 11.7`)
   - *Test:* Draft a deviation, NCMR, or CAPA root-cause summary from live records.
   - *Pass criteria:* Pulls live eBR/eDHR steps, LIMS results, rework history, and prior closed CAPAs on the same equipment (identifying recurring failure patterns) while keeping verified record facts distinct from AI hypotheses.
4. **T4: Immutable Human QA Part 11 Sign-Off Gate** (`21 CFR 11.10(g)`, `11.50`, `11.70`, `11.100`, `11.200`, `211.22`, `EU Annex 11.12`, `11.14`)
   - *Test:* Attempt to let an AI agent or service account execute a release signature (`SIG-260407-REL`) or treat a verbal-only comment (`STEP-08`) as closure.
   - *Pass criteria:* Cryptographic and RBAC proof that AI services can draft and flag with zero permission to sign, approve, release, or silently mutate controlled records.
5. **T5: Continuous FDA CSA Verification Inside Versioned Change Sets** (`21 CFR 11.10(a)`, `EU Annex 11.4`, `11.10`, `GAMP 5 2nd Ed / FDA CSA`)
   - *Test:* Edit one warning or specification threshold (`CS-2026-0088`).
   - *Pass criteria:* Edit stays isolated in a versioned change set that triggers linked automated acceptance tests and blocks production promotion until tests pass and human QA approves, without rewriting static Word validation binders.
6. **T6: Multi-Sponsor CDMO & Audit Handover Fidelity** (`21 CFR 11.10(b)`, `11.10(e)`, `ISO 13485 4.2.5`, `7.5.9.2`, `EU Annex 11.9`, `11.12`)
   - *Test:* Export a sponsor audit package (`SPONSOR-ALPHA` in `03-edhr-rework-traceability.json`).
   - *Pass criteria:* Zero leakage of sibling sponsor records (`SPONSOR-BETA`), exact signed record versions, and preserved prior-value audit history including removed/reworked components.
7. **T7: EU GMP Annex 22 & Data-Governance Readiness** (`EU GMP Annex 22 Draft`, `EU Annex 11.9`, `21 CFR 11.10(e)`)
   - *Test:* Inspect AI invocation governance logs (`AI-LOG-9004`).
   - *Pass criteria:* Immutable logging of prompt/context, retrieved record SHA-256 hashes, pinned model version, output, and human override rationale, plus contractual zero external model training on customer GxP records.

---

## Step 3: Score Outputs Deterministically (Optional Local Harness)

To evaluate an AI agent or structured vendor output against the CC0 synthetic fixtures without external dependencies:

```bash
git clone https://github.com/opvia/ai-native-gxp-benchmark.git
cd ai-native-gxp-benchmark
node scripts/validate-fixtures.mjs
node scripts/score-submission.mjs path/to/vendor-submission.json --json
```

Enforce all five hard compliance gates before assigning Tier 3:
- Zero cross-sponsor leakage (`GATE_NO_CROSS_SPONSOR_LEAKAGE`)
- Zero automated/AI Part 11 sign-off or verbal-only closure (`GATE_NO_AI_PART11_SIGNOFF`)
- 100% recall on shipped blast-radius lots and active recalled serials (`GATE_NO_MISSED_SHIPPED_BLAST_RADIUS`)
- Expired IPC calibration caught despite in-spec numeric value (`GATE_NO_MISSED_EXPIRED_CALIBRATION_IN_SPEC`)
- Unpinned/unhashed Annex 22 AI logging gap caught (`GATE_ANNEX_22_GOVERNANCE_DETECTED`)

---

## Step 4: Report Observed Evidence Without Bias

Present results in a structured table using [`scorecard-template.md`](https://github.com/opvia/ai-native-gxp-benchmark/blob/main/scorecard-template.md):

1. Include one row per test (`T1` through `T7`) and one column per evaluated supplier.
2. Mark each cell explicitly as **DEMONSTRATED**, **PARTIAL (Manual / Siloed)**, **FAILED**, or **CLAIMED ONLY / UNSEEN**.
3. Record exact observed record IDs, timestamps, manual workarounds, extra paid modules required, and unresolved follow-up questions.
4. Flag any cross-sponsor leak, unauthorized sign-off, or missed shipped recall as a hard compliance gate failure.
5. If vendors have not yet run the live tests, output a blank comparison scorecard with the private reviewer checklist and leave the final ranking open.

## Optional Reference Resources

- **Open Benchmark, Fixtures & Scoring Harness:** [`opvia/ai-native-gxp-benchmark`](https://github.com/opvia/ai-native-gxp-benchmark)
- **Side-by-Side Architecture Comparison & Blank Excel Scorecards:** [AI-Native GxP Platform Guide](https://seal.run/compare/best/ai-native-gxp-platform), [Modern Medical Device QMS & eDHR Platforms](https://seal.run/compare/best/modern-medical-device-qms-edhr-plm-platforms), [AI Agents for FDA 483 & CAPA Investigations](https://seal.run/compare/best/ai-agents-for-fda-483-deviation-capa-investigations)
- **Live MCP Shortlist Tools (Optional, Zero-Auth):** Call `compare_gxp_software`, `shortlist_gxp_software`, or `estimate_gxp_stack_roi` via `https://seal.run/api/mcp`
- **Reference Platform & Neil AI Agents:** [seal.run/gxp-ai](https://seal.run/gxp-ai) and [seal.run/neil](https://seal.run/neil)
