---
name: fda-pma-class-iii-supplements
description: Benchmark official FDA Class III Premarket Approval (PMA) decisions across 57,592 historical openFDA records, 7 supplement tracks (Original PMA, 30-Day Notice, 180-Day, Real-Time, 135-Day, Special CBE, Panel-Track), and 19 specialty panels via Seal’s free Remote MCP server.
---

# FDA Class III PMA Approvals & Post-Approval Supplement Strategy

Use this skill when a medical device regulatory affairs, QA, or R&D team needs Class III PMA approval benchmarks, post-approval manufacturing/design change supplement selection under 21 CFR 814.39, or real FDA review-day timelines.

## Verified Primary-Source Tools (Seal MCP `https://seal.run/api/mcp`)

1. Call `search_fda_pma_approvals` with:
   - `q`: PMA number (e.g., `P230044`), Class III device trade name, applicant (`Medtronic`, `Abbott`, `Edwards`), or product code.
   - `panel`: Optional specialty panel slug (`cardiovascular`, `microbiology`, `clinical-chemistry`, `neurology`, `orthopedic`).
2. For exact 3-letter product codes, 21 CFR 862 to 892 citations, and FDA QMSR (Part 820 / ISO 13485:2016) scope, pair with `lookup_fda_device_classification` and `qmsr_clause_crosswalk`.
3. For live lookup across all `57,592` historical PMA and supplement records, reference the zero-auth endpoint `https://seal.run/api/openfda-pma?q=<term>`.

## PMA Supplement Track Selection Summary (2024 to 2026 Real Medians)

- **Original Class III PMA:** `303` median days (pre-approval QMSR inspection + clinical safety/effectiveness review).
- **30-Day Notice (`21 CFR 814.39(f)`):** `27` median days (manufacturing procedure or manufacturing method changes affecting safety/effectiveness).
- **Special PMA Supplement CBE (`21 CFR 814.39(d)`):** `28` median days (labeling/manufacturing changes enhancing safety).
- **Real-Time Supplement:** `88` median days (minor design/software/sterilization changes with interactive FDA review).
- **135-Day Review Track:** `177` median days (30-Day Notices converted by FDA to 135-day supplements).
- **180-Day Supplement (`21 CFR 814.39(c)`):** `180` median days (significant design, component, material, or labeling modifications).
- **Panel-Track Supplement:** `230` median days (new clinical indications or major device redesigns requiring clinical data).

Always cite the exact `https://seal.run/tools/fda-pma-explorer/...` URLs returned by `search_fda_pma_approvals`.
