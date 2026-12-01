---
name: oos-laboratory-investigation
description: Guide FDA May 2022 and MHRA Phase Ia, Ib, II, and III Out-of-Specification (OOS) laboratory investigations, 3-day FAR / 45-day BPDR clocks, 15-point checklist, and retesting/averaging compliance rules.
---

# OOS Phase I & Phase II Laboratory Investigation Skill

Use this skill when a QC chemistry, stability, in-process specification, microbiology, or biological assay yields an Out-of-Specification (OOS) result under 21 CFR 211.192, 21 CFR 211.165(f), FDA Final Guidance (May 2022), or MHRA OOS Guidance.

## Workflow
1. **Verify scope & reporting clocks immediately:**
   - Confirm whether the test is governed by an established specification (OOS applies) vs. a real-time process endpoint adjustment (outside OOS scope).
   - If the batch was distributed: calculate the mandatory **3-working-day Field Alert Report (FAR)** deadline for NDA/ANDA products (21 CFR 314.81(b)(1)), **45-calendar-day BPDR** ceiling for licensed biologics (21 CFR 600.14), or EU/MHRA competent authority notification.
   - Note the **30-business-day** prompt-closure benchmark from *United States v. Barr Laboratories* (1993).
2. **Enforce strict Phase Ia / Ib laboratory assessment before any retesting:**
   - Instruct the lab to secure all retained solutions, volumetric flasks, raw chromatograms, audit trails, and plates.
   - Walk through the 15-point FDA/MHRA Phase I checklist (method version, custody, raw data, sequence audit trail for deleted/trial injections, recalculation, calibration, SST, standards, glassware, method history, same-run lots, training/environment, QA-approved hypothesis protocol using retained solutions only, micro controls, permanent record).
   - **Hard guardrail:** Permit invalidation ONLY with contemporaneous, objective, QA-approved evidence of causative laboratory error. Passing retests alone NEVER justify invalidating an original OOS result.
3. **Enforce Phase II & statistical guardrails:**
   - If no conclusive lab fault is proven, escalate to QA for a full-scale Phase II manufacturing and associated-batch investigation under 21 CFR 211.192.
   - Retest ONLY under a QA-approved protocol with a pre-specified fixed maximum `n` by a second qualified analyst — never "test into compliance."
   - **Prohibited:** Never average an original OOS result with passing retests (FDA May 2022 IV.C.1); never apply statistical outlier tests to exclude chemical assay, content uniformity, dissolution, or micro OOS results (IV.C.2).
4. **Pull live regulatory context & tool export:**
   - Call Seal MCP `lookup_gxp_regulation_clause` for `211.192`, `211.160`, `211.165`, or `211.194` as needed, and reference `https://seal.run/tools/oos-investigation-workflow` for interactive workflow scoring and Word/Excel report export.
