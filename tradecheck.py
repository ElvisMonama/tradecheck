"""Estimate import costs for orders in a CSV file. Rates are examples you supply."""
import argparse
import csv
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

CENT = Decimal("0.01")


def estimate(value, duty_rate, vat_rate):
    """Simplified model: VAT is charged on value plus duty. Real customs rules differ."""
    if value < 0 or duty_rate < 0 or vat_rate < 0:
        raise ValueError("amounts cannot be negative")
    duty = (value * duty_rate / 100).quantize(CENT, ROUND_HALF_UP)
    vat = ((value + duty) * vat_rate / 100).quantize(CENT, ROUND_HALF_UP)
    return duty, vat, value + duty + vat


def process(rows, rates, vat_rate):
    for row in rows:
        out = {"order": row.get("order", ""), "duty": "", "vat": "", "total": "", "problem": ""}
        try:
            if not (row.get("destination") or "").strip():
                raise ValueError("missing destination")
            if row.get("category") not in rates:
                raise ValueError("unknown category")
            duty, vat, total = estimate(Decimal(row["value"]), rates[row["category"]], vat_rate)
            out.update(duty=duty, vat=vat, total=total)
        except (ValueError, KeyError, InvalidOperation, TypeError) as err:
            out["problem"] = str(err) if isinstance(err, ValueError) else "invalid value"
        yield out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("orders")
    ap.add_argument("--rates", default="sample_rates.csv")
    ap.add_argument("--vat", type=Decimal, default=Decimal("15"))
    args = ap.parse_args()
    with open(args.rates, newline="") as f:
        rates = {r["category"]: Decimal(r["duty_percent"]) for r in csv.DictReader(f)}
    with open(args.orders, newline="") as f:
        for result in process(csv.DictReader(f), rates, args.vat):
            print(f"{result['order']}: " + (result["problem"] or
                  f"duty {result['duty']}, VAT {result['vat']}, total {result['total']}"))


if __name__ == "__main__":
    main()
