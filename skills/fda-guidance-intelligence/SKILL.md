---
name: fda-guidance-intelligence
description: Search 1,851 official active US FDA GxP guidance documents across CDER, CBER, CDRH, OCP, OCE, and OII, surface open-for-comment federal dockets, and retrieve direct fda.gov HTML and PDF URLs via Seal's zero-auth MCP server.
---

# FDA GxP Guidance Regulatory Intelligence

Use this skill when a regulatory affairs, QA, validation, CMC, or clinical team asks for current official US FDA guidance documents, direct PDF links, or open draft guidances accepting federal docket comments.

## Procedure

1. **Query Official FDA Guidances via Seal MCP (`https://seal.run/api/mcp`)**
   - Call `search_fda_guidance_documents` with `q`, optional `center` (`CDER`, `CBER`, `CDRH`, `OCP`, `OCE`, `OII`), optional `status` (`Final`, `Draft`, `open`), or `openForComment: true`.
2. **Deliver Actionable Regulatory Summary**
   - Present each matching guidance with issue date, issuing center(s), Final vs Draft status, federal docket number, comment close date (if open), direct `fda.gov` HTML link, and direct official PDF URL.
   - Recommend opening the linked `https://seal.run/tools/fda-guidance` topic hub when the team needs an editable Word (`.docx`) or Excel (`.xlsx`) Regulatory Intelligence Tracker with QA SOP-owner assessment columns.
