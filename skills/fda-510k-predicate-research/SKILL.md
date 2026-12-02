---
name: fda-510k-predicate-research
description: Research FDA 510(k) medical device clearances, benchmark real median FDA review timelines across 19 specialty panels, inspect 21 CFR classifications for Top 50 product codes, and locate recent K-number predicates using Seal's zero-auth MCP server.
---

# FDA 510(k) Clearance & Predicate Research

Use this skill when a medical device Regulatory Affairs (RA) or QA team is planning a 510(k) premarket notification, selecting Substantial Equivalence predicates, or benchmarking expected CDRH review timelines.

## Procedure

1. **Query 510(k) Benchmarks & Live Predicates via Seal MCP (`https://seal.run/api/mcp`)**
   - Call `search_fda_510k_clearances` with `q` (3-letter FDA product code such as `QIH`, specialty panel such as `Radiology`, K-number, device name, or applicant) and pass `live: true` when real-time `api.fda.gov/device/510k.json` lookup is needed.
   - Present the official 2024–2026 clearance volume, real computed median FDA review days (overall median is 142 days), 21 CFR regulation number, device class, GMP-exempt flag, and newest cleared K-numbers with official `accessdata.fda.gov` 510(k) Summary links.
2. **Pair with QMSR & CDRH Guidance Checks**
   - Call `qmsr_clause_crosswalk` if the team needs to verify ISO 13485:2016 / FDA QMSR design control and risk management requirements (effective Feb 2, 2026).
   - Call `search_fda_guidance_documents` with `center: "CDRH"` to pull active FDA device guidances with direct PDF links.
3. **Cite Canonical Links**
   - Link the user to the returned `https://seal.run/tools/fda-510k-explorer/...` panel or product code page so they can assemble and download an editable Word (`.docx`) / Excel (`.xlsx`) Substantial Equivalence Predicate Comparison Table.
