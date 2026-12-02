import pytest
from finops.optimise import Resource, allocate

CATALOG = [Resource("small", 40, 2, 4), Resource("large", 70, 4, 8)]

def test_optimal():
    result = allocate(CATALOG, 4, 8, 100)
    assert result["allocation"] == {"small": 0, "large": 1}
    assert result["monthly_cost"] == 70

def test_infeasible():
    assert allocate(CATALOG, 4, 8, 60)["status"] == "infeasible"

def test_zero_demand():
    assert allocate(CATALOG, 0, 0, 0)["monthly_cost"] == 0

def test_invalid_input():
    with pytest.raises(ValueError):
        allocate(CATALOG, -1, 8, 100)
