"""Hàm dùng chung cho các script kiểm Lab 21. Chỉ dùng thư viện chuẩn."""
import csv
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
DATASET = GOC / "ngay-21" / "2-dataset.csv"
COT_DATASET = ["id", "category", "input", "intent", "from", "to", "date", "time",
               "seats", "seat_type", "missing", "rationale"]
TRUONG = ["intent", "from", "to", "date", "time", "seats", "seat_type", "missing"]

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def doc_csv(duong_dan):
    with open(duong_dan, encoding="utf-8-sig", newline="") as f:
        doc = csv.DictReader(f)
        return list(doc.fieldnames or []), list(doc)


def loi(msg):
    print(f"  ✗ {msg}")


def dat(msg):
    print(f"  ✓ {msg}")
