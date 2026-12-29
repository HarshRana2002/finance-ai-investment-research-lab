# Public portfolio release notes

## Current snapshot

The public research project includes source-traceable annual financial data, a local SQLite evidence layer, a reproducible HTML dashboard, simulated valuation and risk exercises, a fixed-rule synthetic benchmark demonstration, and an import interface for authorized local historical prices.

Recruiter-facing resources:
- [Visual filing comparison](Research-Overview.svg)
- [Microsoft cash-flow research brief](MSFT-Research-Brief.md)
- [S&P Global historical research brief](SPGI-Research-Brief.md)
- [S&P 500 / Nasdaq-100 benchmark research](Benchmark-Research.md)
- [README and two-minute walkthrough](../README.md)

## Verification

- [GitHub Actions](https://github.com/HarshRana2002/finance-ai-investment-research-lab/actions) runs the documented repository verification; the current status is visible there.
- The build regenerates reports and SQLite data, checks dashboard links, runs unit tests, and checks JavaScript syntax when Node.js is available. Unit tests validate implementation, not investment performance. Browser and accessibility review remain separate.
- Use the README reproduction instructions for a local run. The public dashboard and interactive static reports are available on [GitHub Pages](https://harshrana2002.github.io/finance-ai-investment-research-lab/reports/index.html), with the same files also available for local use. Private data and local backend services are not deployed.

## Privacy and limitations

The snapshot excludes personal conversations, private practice results, local development history, licensed vendor price observations, real-market strategy outputs and credentials. The public strategy demonstration and benchmark worked example are fictional. The company research briefs use public filings and identify reporting dates, methodology and scope changes.

Known gaps include comprehensive point-in-time revisions, real prospective or walk-forward strategy validation, issuer-specific valuation forecasts, a connected live language model, real Nasdaq-100 benchmark study and production backend deployment. No investment advice or live trading is provided.

No software license is selected. Review data rights and terms before republishing or reusing third-party source content.
