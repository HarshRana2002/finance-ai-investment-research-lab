# Lab architecture

Local, standard-library Python 3.14, static HTML and SQLite. The public version has no brokerage connectivity, model keys, bundled licensed market data or live model API.

1. **Evidence** — selected issuer annual filings feed version-labeled CSV snapshots. Financial years and units stay explicit. Apple and Microsoft have different reporting periods. The linked S&P Global case is a filing-based research brief, not a new issuer in the SQLite snapshot.
2. **Data** — research_db.py produces a generated SQLite fact table. Composite primary key rejects duplicate source facts. As-of queries restrict conservative source filing availability. Selected snapshots are incomplete; not a comprehensive point-in-time dataset.
3. **Analysis** — margins, cash-flow bridges, debt, DuPont ROE, illustrative ROIC, peer comparison. Python checks filing totals and signs. Historical metrics remain separate from estimated quantities.
4. **Simulation** — order-book fills, DCF, portfolio stresses, empirical loss tails, lagged momentum and Monte Carlo robustness. Synthetic inputs are explicit; no real trade execution or evidence of live profitability.
5. **Evidence-to-AI** — deterministic SQL retrieval and calculations, missing-evidence flags, copyable source packets. No LLM API has been connected.
6. **Presentation** — Python generates standalone HTML reports from local templates and calculation outputs. The local dashboard links them and methodology notes. JavaScript selects precomputed values or runs simple displayed sensitivities.
7. **Verification** — unit tests, dashboard link checks, optional Node.js script syntax checks, and a local reproducible rebuild. Browser interactions beyond syntax checks require manual UI review. The published GitHub Actions workflow runs the repository verification on pushes. See the [Actions page](https://github.com/HarshRana2002/finance-ai-investment-research-lab/actions) for current results.

## Rebuild

From the repository root: `python rebuild_lab.py`. The generated database is ignored by Git; regenerate it rather than editing it. Files in reports/ are generated, except the dashboard index. Some database import times are intentionally runtime provenance; numerical outputs should remain reproducible from fixed source data.

## Current limitations

The public snapshot ships reproducible company-filing analysis, synthetic benchmarks, the authorized private price-import workflow, two research briefs, a benchmark methodology note and a visual overview. It does not ship vendor prices or derived real-market results, a comprehensive point-in-time dataset, a real Nasdaq-100 backtest, a live LLM service or production security validation. The static public reports are hosted on [GitHub Pages](https://harshrana2002.github.io/finance-ai-investment-research-lab/reports/index.html). The local analytics engine, private market data, strategy results and optional analyst service are not deployed.
