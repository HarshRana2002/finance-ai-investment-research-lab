# Source-grounded AI research | Methodology

[Evidence assistant](../reports/Research-Evidence-Assistant.html). This is an offline deterministic retrieval prototype, not a connected LLM or hallucination-proof model. It uses the same SQL facts and date cutoffs as prior modules. No API key, fee or external request.

Run ` .\.venv\Scripts\python.exe evidence_research.py --build ` or query via ` .\.venv\Scripts\python.exe evidence_research.py --ticker MSFT --year 2026 --topic profitability --as-of 2026-12-27 `. Each supported query returns source rows, missing fields and reproducible calculations. Missing required inputs stop a derived result rather than substituting zero. The valuation preset intentionally lacks market price, diluted shares and normalized FCFF; the demo cannot value an actual stock.

The evidence packet is exportable for source-grounded interpretation with cited facts and explicit uncertainty. Test a supported question, an early as-of date and missing Apple liquidity inputs. A future live LLM integration should be a separate authorized step with scoped credentials, evaluation cases, source and unit checks, costs and human review.

No automated trade decisions.

