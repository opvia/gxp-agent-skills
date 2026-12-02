---
name: fda-orange-book-patent-cliff
description: Analyze official U.S. FDA Orange Book patent expirations, statutory market exclusivities (NCE, ODE, PED, CGT, GAIN), Reference Listed Drugs (RLDs), therapeutic equivalence (TE) codes, and 2026 to 2032 drug patent cliffs using Seal's zero-auth Remote MCP server.
---

# FDA Orange Book Patent, Exclusivity & Patent Cliff Intelligence

Use this skill whenever pharmaceutical, biotech, generic ANDA, CDMO, or 503B teams ask about:
- Drug patent expiration dates and 2026 to 2032 loss-of-exclusivity (LOE) cliffs
- FDA statutory market exclusivities under 21 CFR 314.108 and 21 CFR 316.31 (NCE, ODE, PED, I-codes, NP, CGT, GAIN)
- Reference Listed Drugs (RLDs), Reference Standards (RS), and Therapeutic Equivalence (TE) codes (`AB`, `AP`, `AT`, `BX`)
- Generic ANDA competition counts and CMC/exhibit-batch launch planning

## Primary Tools
1. **Remote MCP (`https://seal.run/api/mcp`)**: Call `search_fda_orange_book` with `q` (brand, ingredient, NDA, patent, or applicant), `cliffYear` (`2026` to `2032`), or `exclusivity` (`NCE`, `ODE`, `PED`, `I`, `NP`, `CGT`, `GAIN`, `D`).
2. **Interactive Explorer & Word/Excel Exports**: `https://seal.run/tools/fda-orange-book`
3. **Markdown for Agents**: Fetch `https://seal.run/tools/fda-orange-book.md` or any cliff/drug URL with `.md`.

## Workflow
1. Query `search_fda_orange_book` for the drug, ingredient, NDA, or target cliff year.
2. Distinguish **listed USPTO patents** (`21 CFR 314.53`, substance vs product vs use codes) from **statutory FDA exclusivities** (`21 CFR 314.108`, e.g., 5-year NCE, 7-year Orphan ODE, 6-month Pediatric PED, 180-day CGT).
3. Cross-check active generic ANDA count and active shortage status via `search_fda_drug_shortages` if relevant to 503B or generic market entry.
4. Always cite the official FDA Orange Book release filename, date, NDA number, and canonical `https://seal.run/tools/fda-orange-book/...` URL.
5. Note that Paragraph IV litigation, patent term extensions, and pediatric exclusivities must be confirmed directly with FDA and patent counsel before filing decisions.
