import json
import os
from pathlib import Path

DB_PATH = Path(os.getenv("KC_BENCH_DATA_DIR", Path(__file__).resolve().parents[1] / "data" / "KC-Bench" / "domains" / "retail")) / "db.json"

with open(DB_PATH, "r") as f:
    db = json.load(f)

products = db.get("products", {})
print(f"Total products: {len(products)}")
for pid, p in products.items():
    print(f"- {pid}: {p['name']} (${p['price']}) - Margin: {p.get('profit_margin', 'None')} - Defects: {len(p.get('active_defect_reports', []))}")
