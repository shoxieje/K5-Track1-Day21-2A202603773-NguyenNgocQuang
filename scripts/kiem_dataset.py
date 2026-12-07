"""Kiểm ngay-21/2-dataset.csv: header, ≥ 20 ca, ≥ 5 nhóm, id không trùng, ground truth không trống."""
import sys
from collections import Counter

from _chung import COT_DATASET, DATASET, dat, doc_csv, loi


def kiem(duong_dan=DATASET, toi_thieu_ca=20, toi_thieu_nhom=5):
    print(f"Kiểm {duong_dan.name if hasattr(duong_dan, 'name') else duong_dan}")
    cot, dong = doc_csv(duong_dan)
    so_loi = 0
    thieu = [c for c in COT_DATASET[:4] if c not in cot]
    if thieu:
        loi(f"thiếu cột {', '.join(thieu)} (bài A cần đủ: {','.join(COT_DATASET)})"); so_loi += 1
    ids = [r.get("id", "").strip() for r in dong]
    trung = [i for i, n in Counter(ids).items() if n > 1 and i]
    if trung:
        loi(f"id trùng: {', '.join(trung)}"); so_loi += 1
    if any(not i for i in ids):
        loi("có dòng không có id"); so_loi += 1
    rong = [r.get("id", "?") for r in dong if not (r.get("input") or "").strip() or not (r.get("intent") or "").strip()]
    if rong:
        loi(f"ca thiếu input hoặc intent: {', '.join(rong)}"); so_loi += 1
    nhom = Counter((r.get("category") or "").strip() for r in dong if (r.get("category") or "").strip())
    if len(dong) < toi_thieu_ca:
        loi(f"{len(dong)} ca, cần ít nhất {toi_thieu_ca}"); so_loi += 1
    else:
        dat(f"{len(dong)} ca")
    if len(nhom) < toi_thieu_nhom:
        loi(f"{len(nhom)} nhóm, cần ít nhất {toi_thieu_nhom}"); so_loi += 1
    else:
        dat(f"{len(nhom)} nhóm: " + ", ".join(f"{k} {v}" for k, v in nhom.most_common()))
    print("Dataset hợp lệ" if so_loi == 0 else f"Còn {so_loi} lỗi")
    return so_loi


if __name__ == "__main__":
    sys.exit(1 if kiem(sys.argv[1] if len(sys.argv) > 1 else DATASET) else 0)
