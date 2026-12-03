from finops.visualise import render

def test_report_escapes_names():
    result = render({"forecasts": {}, "allocation_currency": "GBP", "scenarios": {"<script>": {"status": "infeasible"}}})
    assert "&lt;script&gt;" in result
    assert "<script>" not in result
    assert "Not feasible" in result
