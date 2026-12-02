from decimal import Decimal
import pytest
from finops.billing import load_billing
from finops.forecast import forecast
from finops.rightsizing import review
from finops.scenarios import compare
from finops.optimise import Resource

def test_billing(tmp_path):
    p = tmp_path / "billing.csv"
    p.write_text("date,provider,currency,cost\n2026-01-01,aws,GBP,10.10\n2026-01-02,aws,GBP,-0.10\n2026-01-02,aws,USD,5\n")
    assert load_billing(p) == {("2026-01", "aws", "GBP"): Decimal("10.00"), ("2026-01", "aws", "USD"): Decimal("5")}

def test_forecast():
    assert forecast([100, 110, 120], 2) == pytest.approx([130, 140])

def test_short_history():
    with pytest.raises(ValueError):
        forecast([100, 110])

def test_rightsizing():
    assert review(20, 20, 168) == "review_candidate"
    assert review(20, 80, 168) == "retain_for_now"
    assert review(20, 20, 10) == "insufficient_evidence"

def test_scenarios():
    result = compare([Resource("small", 40, 2, 4)], {"base": {"cpu": 2, "memory_gib": 4, "budget": 40}, "peak": {"cpu": 4, "memory_gib": 8, "budget": 40}})
    assert result["base"]["status"] == "optimal"
    assert result["peak"]["status"] == "infeasible"
