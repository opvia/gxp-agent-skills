---
name: pharma-ai-gxp-credibility-annex22
description: Assess pharmaceutical PD, PAT manufacturing, QC bioassay, and QA batch-review AI/ML models against FDA’s draft January 2025 7-Step AI Credibility Framework (Influence x Consequence), Draft EU GMP Annex 22, and ISPE GAMP 5 via Seal’s free Remote MCP server.
---

# Pharma AI/ML Credibility: FDA 7-Step Draft & Draft EU GMP Annex 22

Use this skill when a pharma AI/ML lead, CSV/CSA engineer, or VP Quality needs to score model risk, plan credibility evidence, or decide whether an AI model suits a GMP use.

**Both AI texts are drafts, not requirements (checked 24 December 2026).** Say so in every output.
- [FDA draft guidance](https://www.fda.gov/media/184830/download) (January 2025, docket FDA-2024-D-4689) covers AI that supports regulatory decisions on drug safety, effectiveness or quality, including manufacturing. It excludes drug discovery, and internal efficiencies that do not affect patient safety, drug quality or study reliability.
- [Draft EU GMP Annex 22](https://health.ec.europa.eu/consultations/stakeholders-consultation-eudralex-volume-4-good-manufacturing-practice-guidelines-chapter-4-annex_en) (consultation closed 7 October 2025) is not in [EudraLex Volume 4](https://health.ec.europa.eu/medicinal-products/eudralex/eudralex-volume-4_en). Check that page again before relying on this. EMA's [2026 workshop report](https://www.ema.europa.eu/en/documents/report/report-multistakeholder-workshop-expert-contributions-artificial-intelligence-guidance-development-annex-22_en.pdf) says the drafting group has discussed allowing LLMs under documented, risk-based controls, so the scope rule below may change.
- Rules already in force, such as 21 CFR Parts 11 and 211 and EU GMP Annex 11 (2011), still apply.

## Before Scoring

1. **Ask for the facts:** the decision the model supports, its inputs, the other evidence used, the harm if it is wrong and the model type. Do not guess influence, consequence or model type.
2. **Check the draft Annex 22 scope.** A critical GMP application has direct impact on patient safety, product quality or data integrity.
   - The draft covers static models that give identical outputs for identical inputs.
   - It says models that keep learning, models with probabilistic output, generative AI and LLMs should not be used in critical GMP applications. It gives no exception for human review.
   - In non-critical GMP use, qualified staff remain responsible for generative AI outputs.

## Score Model Risk (Seal MCP `https://seal.run/api/mcp`)

1. Call `assess_ai_gxp_credibility` with:
   - `domain`: `"pd-msat"`, `"manufacturing-pat"`, `"qc-bioassay"`, or `"quality-batch-review"`.
   - `influence`: `"low"`, `"medium"`, or `"high"`.
   - `consequence`: `"low"`, `"medium"`, or `"high"`.
   - `architecture`: `"deterministic-stats"`, `"static-ml-vision"`, `"llm-rag-proposal"`, or `"continuous-adaptive"`.
2. Pair with `check_eu_annex_11_22_readiness` and `search_gxp_guidance` (`fda-7-step-ai-credibility-framework-drug-manufacturing`, `gamp-5-ai-and-machine-learning-validation-lifecycle`, `eu-gmp-annex-22`, `gxp-feature-stores-reproducible-notebooks-ai`).

- The tool ignores argument names it does not know and uses defaults. Discard the result unless the inputs it returns match what you sent.
- Leave out confidential product, batch and supplier details.
- The risk tier is Seal's 3x3 grid. FDA's draft shows risk as a gradient and sets no score.
- These tools summarize the drafts. Take the Annex 22 scope and section numbers, the seven steps and the GAMP category from the sources in this skill, not from tool output.

## Output & Verification Checklist

- **FDA's seven draft steps:** (1) define the question of interest, (2) define the context of use, (3) assess model risk, (4) plan how to establish credibility, (5) execute the plan, (6) document results and deviations, (7) determine whether the model is adequate for the context of use. Life cycle maintenance is a separate section of the draft, not step 7.
- **GAMP 5:** propose a category for each component, with reasons. [ISPE says](https://ispe.org/pharmaceutical-engineering/january-february-2026/when-category-not-category) categories form a continuum and are not a validation checklist.
- **Stop for QA.** QA decides whether a use is critical, with the Qualified Person where EU batch certification is involved.
- **If the evidence does not support the context of use, say so.** Do not adjust the score to fit.
- A score, template or completed checklist does not validate a model. Word/Excel starters: `https://seal.run/tools/ai-gxp-credibility-classifier`.

## Example (fictional)

- **Use:** an LLM drafts comments on batch records. QA still reviews the whole record.
- **Model risk:** influence low, consequence high. QA to confirm both.
- **Draft Annex 22:** open until QA decides whether the use is critical. If it is, the draft says an LLM should not be used, with no exception for QA review.
