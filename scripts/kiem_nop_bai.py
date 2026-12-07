"""Kiểm trước khi nộp: đủ file, đã điền, dataset hợp lệ, rubric commit trước v1, v2 đủ ca như v1."""
import subprocess
import sys

from _chung import DATASET, GOC, dat, doc_csv, loi
from kiem_dataset import kiem as kiem_dataset

FILE = ["README.md", "ngay-21/1-task.md", "ngay-21/2-dataset.csv", "ngay-21/2-dataset-review.md",
        "ngay-21/3-rubric.md", "ngay-21/4-analysis.md", "ngay-21/5-decision.md",
        "ngay-21/AI_SUPPORT_LOG.md", "ngay-21/prompts/app-v1.md", "ngay-21/prompts/app-v2.md",
        "ngay-21/prompts/judge.md", "ket-qua/v1.csv", "ket-qua/v2.csv"]


def git(*args):
    r = subprocess.run(["git", "-C", str(GOC), *args], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else None


def thoi_diem_dau(duong_dan):
    """Unix time của commit đầu tiên thêm file, hoặc None."""
    out = git("log", "--diff-filter=A", "--format=%ct", "--", duong_dan)
    return int(out.splitlines()[-1]) if out else None


def thoi_diem_sua_dau(duong_dan):
    out = git("log", "--format=%ct %H", "--", duong_dan)
    if not out:
        return []
    return [int(d.split()[0]) for d in out.splitlines()]


def main():
    so_loi = 0
    print("Kiểm file")
    for f in FILE:
        p = GOC / f
        if not p.exists():
            loi(f"thiếu {f}"); so_loi += 1
        elif "<!-- Điền" in p.read_text(encoding="utf-8"):
            loi(f"{f} còn chỗ <!-- Điền -->"); so_loi += 1
    if so_loi == 0:
        dat("đủ file, đã điền")

    print()
    so_loi += kiem_dataset(DATASET)

    print("\nKiểm thứ tự commit")
    if git("rev-parse", "--is-inside-work-tree") != "true":
        loi("không phải repo git"); so_loi += 1
    else:
        v1 = thoi_diem_dau("ket-qua/v1.csv")
        rubric = thoi_diem_sua_dau("ngay-21/3-rubric.md")
        goc = thoi_diem_dau("README.md")
        rubric_rieng = [t for t in rubric if goc is None or t > goc]
        if v1 is None:
            loi("ket-qua/v1.csv chưa được commit"); so_loi += 1
        elif not any(t <= v1 for t in rubric_rieng):
            loi("không thấy commit sửa 3-rubric.md trước commit đầu tiên của v1.csv"); so_loi += 1
        else:
            dat("3-rubric.md được commit trước ket-qua/v1.csv")

    print("\nKiểm v1 và v2")
    try:
        _, v1d = doc_csv(GOC / "ket-qua/v1.csv")
        _, v2d = doc_csv(GOC / "ket-qua/v2.csv")
        id1 = {r.get("id", "").strip() for r in v1d}
        id2 = {r.get("id", "").strip() for r in v2d}
        thieu = sorted(id1 - id2)
        if thieu:
            loi(f"v2 thiếu {len(thieu)} ca so với v1: {', '.join(thieu)}"); so_loi += 1
        else:
            dat(f"v2 chạy đủ {len(id1)} ca của v1")
    except FileNotFoundError:
        loi("thiếu v1.csv hoặc v2.csv"); so_loi += 1

    print("\nSẵn sàng nộp" if so_loi == 0 else f"\nCòn {so_loi} lỗi, sửa trước khi nộp")
    return 1 if so_loi else 0


if __name__ == "__main__":
    sys.exit(main())
