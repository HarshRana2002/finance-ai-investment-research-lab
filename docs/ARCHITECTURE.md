# Lab architecture

Local, standard-library Python 3.14, static HTML and SQLite. No brokerage connectivity, model keys or paid market-data API.

1. **Evidence** — selected issuer annual filings feed version-labeled CSV snapshots. Financial years and units stay explicit. Apple and Microsoft have different reporting periods.
2. **Data** — research_db.py produces a generated SQLite fact table. Composite primary key rejects duplicate source facts. As-of queries restrict conservative source filing availability. Selected snapshots are incomplete; not a comprehensive point-in-time dataset.
3. **Analysis** — margins, cash-flow bridges, debt, DuPont ROE, illustrative ROIC, peer comparison. Python checks filing totals and signs. Historical metrics remain separate from estimated quantities.
4. **Simulation** — order-book fills, DCF, portfolio stresses, empirical loss tails, lagged momentum and Monte Carlo robustness. Synthetic inputs are explicit; no real trade execution or evidence of live profitability.
5. **Evidence-to-AI** — deterministic SQL retrieval and calculations, missing-evidence flags, copyable source packets. No LLM API has been connected.
6. **Presentation** — Python generates standalone HTML reports from local templates and calculation outputs. The local dashboard links them and learning notes. JavaScript selects precomputed values or runs simple displayed sensitivities.
7. **Verification** — unit tests, dashboard link checks, optional Node.js script syntax checks, and a local reproducible rebuild. Browser interactions beyond syntax checks require manual UI review. A proposed GitHub Actions workflow is local until approved.

## Rebuild

From the repository root: `python rebuild_lab.py`. The generated database is ignored by Git; regenerate it rather than editing it. Files in reports/ are generated, except the dashboard index. Some database import times are intentionally runtime provenance; numerical outputs should remain reproducible from fixed source data.

## Current limitations

The data ingest is a manually verified snapshot. Market data ingestion, genuine historical price alignment, portfolio benchmarks, live LLM integration, cloud hosting, security and licensing review, and public GitHub release are not complete. Learning assessments are independent of technical preparation.

