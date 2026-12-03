# Mathematical model

Let x_i be the non-negative integer number of instances of resource type i, c_i its monthly cost, and a_i and m_i its CPU and memory capacity.

Minimise sum(c_i x_i), subject to:

- sum(a_i x_i) >= CPU demand
- sum(m_i x_i) >= memory demand
- sum(c_i x_i) <= budget

The budget also bounds each decision variable by floor(budget / c_i). SciPy MILP solves the resulting integer linear programme. Infeasibility is reported separately from solver failure. Rounded solutions are checked against the original constraints.

The model assumes additive, interchangeable capacity, divisible workloads and fixed unit costs. It does not capture placement, latency, availability, licensing, migration costs or temporal coupling. A feasible aggregate allocation is not proof that a workload can run on it.

## Forecasting

Ordinary least squares fits monthly expenditure y_t = alpha + beta t + error_t. Future point estimates are clipped at zero. The CLI checks consecutive months and separates currencies. This baseline does not model seasonality, uncertainty or pricing changes. Missing forecasts indicate insufficient or unsuitable observations.

## Rightsizing

The screening rule flags CPU and memory p95 below a configurable threshold after a minimum sample count. The default 168 samples is not a guarantee of representative coverage. Review sampling cadence, peaks, I/O, dependencies and resilience before changing capacity.
