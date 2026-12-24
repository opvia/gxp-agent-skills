---
name: fda-device-classification-qmsr
description: Look up FDA medical device product codes and classification regulations (21 CFR Parts 862 to 892), Class I/II/III, 510(k) and GMP/QMSR exemptions, and the QMSR obligations that follow, using Seal's zero-auth Remote MCP server.
---

# FDA Medical Device Classification, Product Codes & QMSR Applicability

Use this skill whenever medical device, SaMD/AI, IVD or combination-product QA/RA teams ask about:
- Finding a 3-letter FDA product code (`QAS`, `LLZ`, `DQA`, `GEX`) or a classification regulation in 21 CFR Parts 862 to 892
- FDA class (I, II, III) and premarket pathway (`510(k)`, `510(k) exempt`, `PMA`, `HDE`)
- Whether a device type is exempt from the QMSR (`21 CFR Part 820` incorporating `ISO 13485:2016`)

## Tools
- **Remote MCP (`https://seal.run/api/mcp`):** `lookup_fda_device_classification` for product codes, regulation numbers or panels. Use `search_fda_510k_clearances` for recent clearances and `qmsr_clause_crosswalk` for QMSR clauses.
- **REST API:** `https://seal.run/api/openfda-device-class?q=QAS`
- **Explorer with Word/Excel export:** `https://seal.run/tools/fda-device-classification`

## Workflow
1. **Look up the code**, then open its regulation on [eCFR](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-H). Match the device's intended use and technology to the regulation's identification paragraph. A similar device name is not enough. If tool and regulation disagree, the regulation wins.
2. **Check for newer 510(k) exemptions** in the Federal Register. On 17 December 2026 FDA exempted further [class I](https://www.federalregister.gov/d/2026-25725) and [class II](https://www.federalregister.gov/d/2026-25665) types with immediate effect, before amending the CFR. Exemptions stop at the limits in `21 CFR xxx.9`.
3. **State the QMSR obligations separately from the 510(k) result:**
   - 510(k) exempt does not mean QMSR exempt. Most 510(k)-exempt types must still meet Part 820.
   - `gmpExempt: true` still leaves records and complaint files under `820.35`. Some exemptions apply only if the device is not labeled or represented as sterile, so read the regulation.
   - Design controls (clause 7.3) apply to class II, class III and the class I devices listed in `820.10(c)`.
4. **Escalate uncertainty.** If no regulation fits, say so and do not pick the nearest code. RA can send FDA a 513(g) request, whose answer is [not final agency action](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/fda-and-industry-procedures-section-513g-requests-information-under-federal-food-drug-and-cosmetic), or consider De Novo.
5. **Keep EU results apart.** `classify_eu_mdr_device` applies different rules. Never convert an FDA class into an EU class.

Report the code, class, regulation, pathway, exemption status and the date each source was read, with eCFR and `https://seal.run/tools/fda-device-classification/...` links. A regulatory professional confirms the classification.
