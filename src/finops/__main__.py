import argparse
import json
from pathlib import Path
from .billing import load_billing
from .optimise import Resource
from .scenarios import compare
from .forecast import forecast

def main():
    parser = argparse.ArgumentParser(description="Cloud cost and capacity analysis")
    parser.add_argument("--billing", required=True)
    parser.add_argument("--scenarios", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    billing = load_billing(args.billing)
    config = json.loads(Path(args.scenarios).read_text())
    resources = [Resource(**r) for r in config["resources"]]
    monthly = {}
    for (month, provider, currency), amount in billing.items():
        monthly.setdefault(currency, {}).setdefault(month, 0.0)
        monthly[currency][month] += float(amount)
    projections = {}
    for currency, values in monthly.items():
        months = sorted(values)
        indices = [int(m[:4])*12+int(m[5:]) for m in months]
        if len(months) >= 3 and all(b-a == 1 for a,b in zip(indices, indices[1:])) and all(values[m]>=0 for m in months):
            projections[currency] = {"last_month": months[-1], "next_three_months": forecast([values[m] for m in months])}
    report = {"billing": [{"month":m,"provider":p,"currency":c,"cost":str(v)} for (m,p,c),v in sorted(billing.items())], "forecasts": projections, "allocation_currency": config["currency"], "scenarios": compare(resources, config["scenarios"])}
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")

if __name__ == "__main__":
    main()
