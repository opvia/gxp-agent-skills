---
name: fda-crl-pai-cmc-readiness
description: Search all 467 official openFDA NDA and BLA Complete Response Letters (74% citing Facility GMP Inspections, Product Quality CMC, or Sterility; 50% zero clinical) to benchmark Pre-Approval Inspection (PAI) and CMC rejection risks via Seal’s free Remote MCP server.
---

# FDA Complete Response Letters (CRL) & Pre-Approval Inspection (PAI) Readiness

Use this skill when a regulatory affairs, CMC, MSAT, or QA executive prepares for an NDA/BLA Pre-Approval Inspection (PAI), audits a CDMO's CRL history, or benchmarks why FDA refuses drug and biologic applications.

## Verified Primary-Source Tools (Seal MCP `https://seal.run/api/mcp`)

1. Call `search_fda_crls` with:
   - `q`: Sponsor name (e.g., `Eli Lilly`, `Regeneron`, `Alvotech`, `Pfizer`), application type or number (`BLA`, `NDA`), or keyword.
   - `deficiency`: One of `facility-inspections`, `product-quality-cmc`, `microbiology-sterility`, `clinical-efficacy-safety`, `nonclinical-toxicology`, `device-human-factors`, `clinical-pharmacology-be`, or `rems-risk-management`.
2. Cross-reference manufacturing sites and API suppliers with `search_fda_dmfs`, `search_fda_warning_letters`, and `search_fda_483_citations`.

## Output & Verification Checklist

- Ground executive risk framing in verified openFDA CRL counts: **74%** (`346/467`) of official openFDA CRLs cite Facility GMP Inspections, Product Quality (CMC), or Sterility; **50%** (`233/467`) have zero clinical rejection headings; and **69%** of BLA rejections cite Facility GMP Inspections (vs **23%** Clinical).
- Cite exact NDA/BLA numbers, approval status, sponsor dossiers, and canonical `https://seal.run/tools/fda-crl-explorer/...` URLs returned by `search_fda_crls`.
- Note that openFDA CRL records reflect FDA's transparency disclosures as of the update date in the returned `source` and must be verified against official FDA correspondence before regulatory filings.
