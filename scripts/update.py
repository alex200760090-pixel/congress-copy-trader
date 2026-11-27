
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRADES_FILE = ROOT / "data" / "trades.csv"
REPORTS_DIR = ROOT / "reports"
OUTPUT_FILE = REPORTS_DIR / "signals_summary.csv"

REQUIRED = [
    "published_date",
    "trade_date",
    "politician",
    "chamber",
    "ticker",
    "company",
    "transaction",
    "amount_low_usd",
    "amount_high_usd",
    "price_at_signal",
    "source_url",
]

def main():
    if not TRADES_FILE.exists():
        raise FileNotFoundError(f"Missing file: {TRADES_FILE}")

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    summary = defaultdict(set)

    with TRADES_FILE.open(
        "r", newline="", encoding="utf-8-sig"
    ) as file:
        reader = csv.DictReader(file)

        missing = set(REQUIRED) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(
                f"Missing CSV columns: {', '.join(sorted(missing))}"
            )

        for row in reader:
            ticker = (row["ticker"] or "").strip().upper()
            transaction = (row["transaction"] or "").strip()

            if not ticker:
                continue

            key = (ticker, transaction)
            summary[key].add(
                (row["politician"] or "").strip()
            )

    with OUTPUT_FILE.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow([
            "ticker",
            "transaction",
            "trade_count",
            "politician_count",
        ])

        for (ticker, transaction), politicians in sorted(summary.items()):
            writer.writerow([
                ticker,
                transaction,
                len(politicians),
                len(politicians),
            ])

    print(f"Report created: {OUTPUT_FILE}")
    print(f"Unique ticker/transaction groups: {len(summary)}")

if __name__ == "__main__":
    main()
