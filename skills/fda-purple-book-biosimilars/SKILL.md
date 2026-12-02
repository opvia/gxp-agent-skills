---
name: fda-purple-book-biosimilars
description: Query official U.S. FDA Purple Book licensed biologics (757 BLAs), 96 approved 351(k) biosimilars, 54 interchangeable biosimilars, 22 reference biologic clusters, CDER/CBER products, and 12-year reference product exclusivity dates via Seal’s free Remote MCP server.
---

# FDA Purple Book Biologics, Biosimilars & Exclusivity Analysis

Use this skill when a user asks about licensed biologics (BLAs), biosimilar competition, interchangeable pharmacy substitution status, CBER cell/gene therapies, or PHSA Section 351(a) / 351(k) exclusivity expiration timelines.

## Verified Primary-Source Tools (Seal MCP `https://seal.run/api/mcp`)

1. Call `search_fda_purple_book` with:
   - `q`: Trade name, proper name, BLA number, reference biologic, or applicant (e.g., `Humira`, `Stelara`, `Adalimumab`, `Keytruda`, `Amgen`, `125514`).
   - `pathway`: `"all"`, `"351a"`, `"biosimilar"`, or `"interchangeable"`.
   - `center`: `"all"`, `"CDER"`, or `"CBER"`.
2. For small-molecule drug patents and NDAs, pair with `search_fda_orange_book`.
3. For current FDA biologics CMC, comparability, and biosimilar guidances, pair with `search_fda_guidance_documents`.

## Output & Verification Checklist

- Distinguish **351(a) reference biologics** (12-year statutory reference product exclusivity under PHSA Section 351(k)(7)) from **351(k) biosimilars** and **351(k) interchangeable biosimilars**.
- Report exact BLA numbers, FDA reviewing center (`CDER` vs `CBER`), initial approval date, and any active reference or orphan exclusivity expiration dates returned by the tool.
- Always cite the exact `https://seal.run/tools/fda-purple-book/...` dossier or biosimilar cluster URL returned by `search_fda_purple_book`.
- Note that pending interchangeability supplements, pediatric extensions, and BPCIA patent litigation must be verified directly with the official FDA Purple Book before pharmacy substitution or biosimilar launch decisions.
