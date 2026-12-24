---
name: fda-510k-predicate-research
description: Research FDA 510(k) clearances, check whether a 510(k) is still required, shortlist candidate predicates for expert review, and benchmark review time for a product code from openFDA records using Seal's zero-auth MCP server.
---

# FDA 510(k) Clearance & Predicate Research

Use this skill when a medical device Regulatory Affairs (RA) or QA team is planning a 510(k) premarket notification, shortlisting predicates, or benchmarking review time. Regulatory status below was checked on 24 December 2026.

## Procedure

1. **Check that a 510(k) is still required**
   - Call `lookup_fda_device_classification` on Seal MCP (`https://seal.run/api/mcp`) for the product code, then read the classification regulation on eCFR.
   - Search the Federal Register for later exemption notices. On 17 December 2026 FDA exempted further [class I](https://www.federalregister.gov/d/2026-25725) and [class II](https://www.federalregister.gov/d/2026-25665) device types with immediate effect, before the CFR text or openFDA had changed.
   - An exemption ends at the limits in `21 CFR xxx.9` and at any partial limits in the notice.
2. **Shortlist candidate predicates**
   - Call `search_fda_510k_clearances` with `q` (product code such as `QIH`, K-number, device name or applicant) and `live: true`. It returns only the most recent matches, not chosen predicates. Use the openFDA query in step 3 for the full list. A shared product code does not show substantial equivalence.
   - Read each candidate's 510(k) summary on `accessdata.fda.gov`. Compare intended use and technological characteristics (`21 CFR 807.92(a)(3)`, `807.100(b)`). Different characteristics must not raise different questions of safety and effectiveness.
   - A device granted De Novo (`DEN` number) can also be a predicate. A device that FDA removed from the market, or that a court found misbranded or adulterated, cannot.
   - Check recalls and adverse events. FDA's [predicate selection guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/best-practices-selecting-predicate-device-support-premarket-notification-510k-submission) (September 2023) recommends this but is still a **draft**.
   - List only K-numbers a lookup returned. If a summary is missing or unread, write "not verified". Never fill the gap from memory.
3. **Calculate review time from the records**
   - Query openFDA for the product code, newest first: `https://api.fda.gov/device/510k.json?search=product_code:QIH&sort=decision_date:desc&limit=1000`. Keep the decisions in your date range. If the range starts before the oldest record returned and `meta.results.total` exceeds 1,000, page with `skip`.
   - Leave `DEN` numbers out of this calculation, because they are not 510(k)s. For the rest, count the days from the date received to the decision date. Give separate medians for Traditional and Special 510(k)s (the clearance type), because Specials are much faster.
   - Report each median with its record count, decision-date range and `meta.last_updated`. For fewer than 10 records, list the values instead. Do not quote the median review days that the tool returns, because you cannot state their sample.
   - Call it elapsed calendar days. It includes time on hold, so it is not comparable with FDA's goal of [90 FDA Days](https://www.fda.gov/medical-devices/premarket-notification-510k/510k-submission-process).
4. **Hand over for a decision**
   - Use `search_fda_guidance_documents` with `center: "CDRH"` for device-specific guidance and state whether each document is draft or final.
   - A qualified RA professional chooses the predicate and signs off the comparison. Suggest a Q-Submission when intended use, technology or the predicate is uncertain.
   - Link the returned `https://seal.run/tools/fda-510k-explorer/...` page for an editable comparison table.

## Example output (fictional data)

| Candidate | Intended use | Technological differences | Recalls | Status |
|---|---|---|---|---|
| Device A, `K-EXAMPLE-1` | Same | New image algorithm | None found, checked 24 Dec 2026 | For RA review |
| Device B, `K-EXAMPLE-2` | Not verified: summary not available | Not verified | Not checked | Do not rely on |

Traditional 510(k)s, product code `XXX`: median 163 elapsed days (n = 64, decided 8 January 2024 to 2 December 2026, openFDA updated 14 December 2026).
