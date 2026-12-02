# Cloud FinOps & Cost Optimisation Framework

I approached this project as a constrained resource allocation problem: how much capacity should be purchased to meet demand without exceeding a budget? Cost reporting alone cannot answer that question.

The initial model uses integer optimisation to select resource quantities under CPU, memory and budget constraints. Billing analysis and forecasting are separate concerns because historical expenditure does not directly measure workload demand.

This is an independent reference implementation. Example inputs are illustrative, not actual cloud prices or measured savings. No cloud resources are deployed.
