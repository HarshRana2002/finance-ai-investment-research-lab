# Microsoft | Cash generation and capital intensity

**Equity research case study • FY2024–FY2026 • USD billions**  
Finance & AI Investment Research Lab | AI-assisted research | Historical filing analysis, not investment advice

## Executive summary

Microsoft's reported net income and operating cash flow increased substantially in FY2026. However, cash capital expenditure grew faster than operating cash flow. The cash-flow proxy used here, operating cash flow less cash additions to property and equipment, fell by $4.624B in FY2026.

**Key finding:** Operating performance and cash available after cash capital expenditure tell different stories. Analysing capital intensity alongside earnings prevents a researcher from overstating the company's cash conversion.

## Financial evidence

| Fiscal year ending June 30 | FY2024 | FY2025 | FY2026 | FY26 vs FY25 |
| --- | ---: | ---: | ---: | ---: |
| Net income | 88.136 | 101.832 | 133.749 | +31.34% |
| Net cash from operations | 118.548 | 136.162 | 182.935 | +34.35% |
| Cash additions to property and equipment | 44.477 | 64.551 | 115.948 | +79.62% |
| Cash-flow proxy | 74.071 | 71.611 | 66.987 | −6.46% |
| Cash capex / operating cash flow | 37.52% | 47.41% | 63.38% | +15.97 pp |

Source: Microsoft FY2026 annual report, consolidated statements of cash flows. Dollar figures are in USD billions; percentages and percentage-point changes are calculated from the underlying unrounded millions. Cash additions are shown as a positive expenditure.

### Bridge from FY2025 to FY2026

```text
FY2025 cash-flow proxy                $71.611B
 Increase in operating cash flow     +46.773B
 Increase in cash capex              −51.397B
                                     ────────
FY2026 cash-flow proxy                $66.987B
 Net change                           −4.624B
```

## Analyst interpretation

- **Cash generation strengthened.** Operating cash flow increased 34.35%. This is distinct from net income growth because accrual earnings and operating cash flows include different adjustments.
- **Capital intensity increased.** Cash additions to property and equipment consumed 63.38% of operating cash flow versus 47.41% in FY2025; the higher expenditure more than offset additional cash generation.
- **Return on investment is an open question.** These figures do not establish whether new capital investment is productive, excessive, or sufficient. A follow-up study should compare segment growth, utilization, depreciation and operating margins, and evaluate returns on incremental invested capital over several years.

## Method and limitations

1. Cash-flow proxy = operating cash flow − positive cash additions to property and equipment.
2. Growth = (current year ÷ previous year − 1) × 100.
3. Cash capex share = cash additions ÷ operating cash flow × 100.

The proxy includes cash investment only; it excludes noncash asset acquisitions, including finance leases, and is not unlevered free cash flow or an estimate of intrinsic value. Cash flow can also be affected by working capital, cash tax timing and accounting classifications. Three annual observations are insufficient to establish causality or forecast performance. No price targets, trading recommendations or vendor market-price observations are included.

## Reproduce the evidence

- [Original Microsoft FY2026 annual report](https://www.microsoft.com/investor/reports/ar26/index.html): consolidated statements of cash flows; all three fiscal years.
- [Lab CSV with original units and calculations](../reports/MSFT-Cash-Flow.csv).
- [Interactive cash-flow report](https://harshrana2002.github.io/finance-ai-investment-research-lab/reports/MSFT-Operating-Cash-Bridge.html): open directly in a browser, or use the local copy.
- [Project README and build instructions](../README.md).
- [Automated verification](https://github.com/HarshRana2002/finance-ai-investment-research-lab/actions): checks software calculations and reproducibility, not investment validity.

**Project attribution:** AI-assisted research prototype. Calculations are reproducible from public filing data; the report makes no claim of independent investment performance or professional advisory experience.
