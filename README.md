# Cloud FinOps & Cost Optimisation Framework

I approached this project as a constrained resource allocation problem: how much capacity should be purchased to meet demand without exceeding a budget? Cost reporting alone cannot answer that question.

The framework separates expenditure analysis from capacity decisions. It aggregates normalised AWS and Azure billing records, estimates expenditure trends and uses mixed-integer optimisation to compare capacity scenarios.

## Architecture

```mermaid
flowchart TD
 A[Normalised billing CSV] --> B[Billing aggregation]
 B --> C[Expenditure forecast]
 D[Resource catalogue and demand JSON] --> E[Integer optimisation]
 B --> F[JSON report]
 C --> F
 E --> F
 F --> G[HTML report]
```

## Run locally

Requires Python 3.11 or later.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install '.[test]'
python -m pytest -q
python -m finops --billing examples/billing.csv --scenarios examples/scenarios.json --output reports/demo.json
python -m finops.visualise reports/demo.json reports/demo.html
```

Open reports/demo.html in a browser.

## Example results

The illustrative catalogue yields a minimum monthly cost of GBP 140 for 8 vCPU and 16 GiB, and GBP 280 for 16 vCPU and 32 GiB. The latter demand is infeasible under a GBP 200 budget. These are expected results, not measured cloud savings.

## Input contract

Billing CSV columns: date (ISO date), provider (aws or azure), currency (three-letter code), cost (decimal, including credits). Supply consistent cost definitions and complete months. No currency conversion or native billing API integration is provided.

Scenario JSON defines a single allocation currency, resource catalogue (name, monthly_cost, cpu, memory_gib) and named scenarios (cpu, memory_gib, budget). The rightsizing screening function is available separately as a Python API.

## Design limitations

See [mathematical model](docs/mathematical-model.md) and [security guidance](SECURITY.md). The model assumes fixed costs and additive capacity; it is not a placement scheduler or production procurement engine. Forecasts are point estimates, not guarantees. Example data is synthetic and no cloud resources are deployed.

## Validation

GitHub Actions is configured to run tests and the demonstration pipeline on Python 3.11 and 3.12. This independent reference implementation requires validation against actual workload and billing data before operational use.
