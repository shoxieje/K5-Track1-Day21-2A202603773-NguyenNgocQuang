"""Kiểm môi trường cho Lab 21: Python 3.9+, đủ thư mục và file khung."""
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

goc = Path(__file__).resolve().parent
ok = True
if sys.version_info < (3, 9):
    print(f"✗ Cần Python 3.9+, đang dùng {sys.version.split()[0]}"); ok = False
for p in ["ngay-21/1-task.md", "ngay-21/2-dataset.csv", "ngay-21/3-rubric.md",
          "ngay-21/prompts", "du-lieu/bus-sample.csv", "ket-qua", "scripts/kiem_dataset.py"]:
    if not (goc / p).exists():
        print(f"✗ Thiếu {p}"); ok = False
print("Sẵn sàng" if ok else "Chưa sẵn sàng: kiểm lại repo đã tạo từ template chưa")
sys.exit(0 if ok else 1)
