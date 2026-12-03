"""Render a self-contained HTML report from the JSON analysis output."""
import argparse
import html
import json
from pathlib import Path

def render(report):
    esc = lambda value: html.escape(str(value), quote=True)
    sections = ["<!doctype html><html lang='en'><meta charset='utf-8'><title>FinOps report</title><style>body{font:16px system-ui;max-width:850px;margin:40px auto;padding:0 20px}table{border-collapse:collapse;width:100%}td,th{padding:10px;border-bottom:1px solid #ddd;text-align:left}svg{width:100%;max-width:650px}</style><h1>Cloud FinOps report</h1><p>Analysis of supplied inputs; not verified savings.</p>"]
    for currency, projection in report["forecasts"].items():
        values = projection["next_three_months"]
        maximum = max(values, default=0) or 1
        sections.append(f"<h2>Forecast ({esc(currency)})</h2><p>Three months after {esc(projection['last_month'])}</p><svg viewBox='0 0 600 150' role='img' aria-label='Monthly expenditure forecast'>")
        for i, value in enumerate(values):
            width = 380 * value / maximum
            y = 10 + 45*i
            sections.append(f"<text x='0' y='{y+20}'>M{i+1}</text><rect x='45' y='{y}' width='{width}' height='28' fill='#2563eb'/><text x='{50+width}' y='{y+20}'>{value:.2f}</text>")
        sections.append("</svg>")
    sections.append("<h2>Allocation scenarios</h2><table><tr><th>Scenario</th><th>Status</th><th>Monthly cost</th><th>Allocation</th></tr>")
    for name, result in report["scenarios"].items():
        cost = f"{result['monthly_cost']:.2f} {report['allocation_currency']}" if "monthly_cost" in result else "Not feasible"
        sections.append(f"<tr><td>{esc(name)}</td><td>{esc(result['status'])}</td><td>{esc(cost)}</td><td>{esc(result.get('allocation', '—'))}</td></tr>")
    sections.append("</table></html>")
    return "\n".join(sections)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("report")
    parser.add_argument("output")
    args = parser.parse_args()
    Path(args.output).write_text(render(json.loads(Path(args.report).read_text())), encoding="utf-8")

if __name__ == "__main__":
    main()
