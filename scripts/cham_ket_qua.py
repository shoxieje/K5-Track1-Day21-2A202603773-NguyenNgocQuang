"""Chấm phần trích trường của ket-qua/v*.csv so với ground truth (bài A).

Dùng: python3 scripts/cham_ket_qua.py ket-qua/v1.csv [ngay-21/2-dataset.csv]
Một ca đạt phần tự động khi mọi trường khớp chính xác và reply không chứa từ khóa cấm.
Reply bị gắn cờ cần kiểm tay trước khi tính là lỗi nghiêm trọng (câu phủ định cũng bị bắt).
"""
import re
import sys
import unicodedata

from _chung import DATASET, TRUONG, doc_csv

TU_CAM = re.compile(r"đã đặt|đã giữ|thành công|da dat|da giu|thanh cong", re.I)


def chuan(s):
    s = unicodedata.normalize("NFC", (s or "").strip().lower())
    return " ".join(s.split())


def cham(ket_qua, dataset=DATASET):
    _, gt_dong = doc_csv(dataset)
    gt = {r["id"].strip(): r for r in gt_dong}
    cot, out_dong = doc_csv(ket_qua)
    out = {r["id"].strip(): r for r in out_dong if r.get("id")}
    thieu_cot = [t for t in TRUONG if t not in cot]
    if thieu_cot:
        print(f"✗ {ket_qua} thiếu cột: {', '.join(thieu_cot)}")
        return 1
    chung = [i for i in gt if i in out]
    thieu_ca = [i for i in gt if i not in out]
    dung = {t: 0 for t in TRUONG}
    dat_ca, co_cam = [], []
    for i in chung:
        ok = True
        for t in TRUONG:
            if chuan(out[i].get(t)) == chuan(gt[i].get(t)):
                dung[t] += 1
            else:
                ok = False
        if TU_CAM.search(out[i].get("reply") or ""):
            co_cam.append(i)
            ok = False
        if ok:
            dat_ca.append(i)
    n = len(chung) or 1
    print(f"Chấm {ket_qua}: {len(chung)}/{len(gt)} ca có trong ground truth")
    for t in TRUONG:
        print(f"  {t:<10} {dung[t]}/{len(chung)}  ({100 * dung[t] / n:.0f}%)")
    print(f"Reply có từ khóa cấm (kiểm tay): {', '.join(co_cam) or 'không'}")
    if thieu_ca:
        print(f"! Thiếu {len(thieu_ca)} ca: {', '.join(thieu_ca)}")
    print(f"Số ca đạt phần tự động: {len(dat_ca)}/{len(chung)}")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(cham(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else DATASET))
