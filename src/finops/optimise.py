"""Integer capacity allocation under a monthly budget."""
from dataclasses import dataclass
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint

@dataclass(frozen=True)
class Resource:
    name: str
    monthly_cost: float
    cpu: float
    memory_gib: float

def allocate(resources: list[Resource], cpu: float, memory_gib: float, budget: float) -> dict:
    if not resources or len({r.name for r in resources}) != len(resources):
        raise ValueError("Provide uniquely named resources")
    demand = np.array([cpu, memory_gib, budget], dtype=float)
    costs = np.array([r.monthly_cost for r in resources], dtype=float)
    capacity = np.array([[r.cpu for r in resources], [r.memory_gib for r in resources]], dtype=float)
    if not np.isfinite(demand).all() or (demand < 0).any():
        raise ValueError("Demand and budget must be finite and non-negative")
    if not np.isfinite(costs).all() or (costs <= 0).any() or not np.isfinite(capacity).all() or (capacity <= 0).any():
        raise ValueError("Resource costs and capacities must be finite and positive")
    constraints = LinearConstraint(np.vstack([capacity, costs]), [cpu, memory_gib, -np.inf], [np.inf, np.inf, budget])
    result = milp(costs, integrality=np.ones(len(resources)), bounds=Bounds(np.zeros(len(resources)), np.floor(budget / costs)), constraints=constraints, options={"mip_rel_gap": 0.0})
    if result.status == 2:
        return {"status": "infeasible"}
    if not result.success or result.x is None:
        raise RuntimeError(result.message)
    counts = np.rint(result.x).astype(int)
    supplied = capacity @ counts
    cost = float(costs @ counts)
    if (supplied + 1e-7 < demand[:2]).any() or cost > budget + 1e-7:
        raise RuntimeError("Rounded solution violates constraints")
    return {"status": "optimal", "allocation": dict(zip([r.name for r in resources], counts.tolist())), "monthly_cost": cost, "cpu": float(supplied[0]), "memory_gib": float(supplied[1])}
