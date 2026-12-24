---
name: fda-pma-class-iii-supplements
description: Research FDA Class III Premarket Approval (PMA) decisions, choose between supplement, notice and periodic-report routes for a post-approval change under 21 CFR 814.39, and calculate review-time benchmarks from openFDA records using Seal's free Remote MCP server.
---

# FDA Class III PMA Approvals & Post-Approval Supplement Strategy

Use this skill when a medical device regulatory affairs, QA or R&D team needs PMA approval history, a route for a post-approval manufacturing, design or labeling change, or review-time benchmarks. Citations were checked on 24 December 2026.

## 1. Find the approval history

- Query openFDA for every decision on a PMA, newest first: `https://api.fda.gov/device/pma.json?search=pma_number:P230044&sort=decision_date:desc&limit=1000`. To search by applicant, trade name or product code, change the search field. Put names in quotes (`%22examplia+medical%22`), or openFDA also returns other firms.
- Call `search_fda_pma_approvals` on Seal MCP (`https://seal.run/api/mcp`) with `q` (product code, applicant or device name) and optional `panel` for recent approvals. It holds only recent original PMAs and no supplements, so no result does not mean that no PMA exists.
- Use `lookup_fda_device_classification` for the product code and `qmsr_clause_crosswalk` for Part 820.

## 2. Choose the route for a change

Ask first whether the change affects safety or effectiveness. The PMA holder carries the main burden of that decision (`814.39(a)`).

| Route | Basis | Use it for |
|---|---|---|
| **Periodic (annual) report** | `814.39(b)` | No effect on safety or effectiveness, or a change consistent with an approved PCCP |
| **30-day notice** | `814.39(f)` | Manufacturing procedures or methods that affect safety and effectiveness. Not for a new site, or for design or performance specifications |
| **135-day supplement** | `814.39(f)` | A 30-day notice that FDA found inadequate |
| **Special supplement (changes being effected)** | `814.39(d)` | Only the safety-enhancing labeling, quality-control and process changes listed in `814.39(d)(2)`, once FDA has acknowledged receipt |
| **Real-time supplement** | FD&C Act 737(4)(D) | A minor change to design, software, sterilization or labeling, if FDA agrees to the meeting |
| **180-day supplement** | `814.39(a)`, FD&C Act 737(4)(C) | A significant change to components, materials, design, specification, software, color additives or labeling. FDA also uses this route for manufacturing site changes |
| **Panel-track supplement** | `814.39(c)`, FD&C Act 737(4)(B) | A significant design or performance change, or a new indication, that needs substantial clinical data |

- Read [FDA's PMA supplement page](https://www.fda.gov/medical-devices/premarket-approval-pma/pma-supplements-and-amendments) and its final [2008 decision guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/modifications-devices-subject-premarket-approval-pma-pma-supplement-decision-making-process) before recommending a route.
- Present the route as a recommendation with reasons. A regulatory professional decides. Do not tell the user that a change may be implemented. Suggest contacting FDA when two routes look possible.

## 3. Calculate review time from the records

- Query openFDA, for example `https://api.fda.gov/device/pma.json?search=product_code:QFV&sort=decision_date:desc&limit=1000`, and keep the decisions in your date range. If the range starts before the oldest record returned and `meta.results.total` exceeds 1,000, page with `skip`.
- Group by supplement type. Original PMAs have a blank supplement number. Keep `Normal 180 Day Track` and `Normal 180 Day Track No User Fee` apart because their times differ widely.
- For each group report the median days from the date received to the decision date, the record count, the date range and `meta.last_updated`. For fewer than 10 records, list the values instead.
- Do not quote the median review days that the tool returns, because you cannot state their sample. These are elapsed calendar days, not FDA review days or a forecast.

Cite the PMA number and the `https://seal.run/tools/fda-pma-explorer/...` URL for each record used. Never supply a PMA number that a lookup did not return.
