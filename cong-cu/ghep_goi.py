"""Ghép kết quả lô (xong.jsonl của một hay nhiều thư mục việc) vào locales/vi-VN.json.
Bản dịch có sẵn trong vi-VN.json được giữ, kết quả mới ghi đè theo khóa.
Dùng: python -X utf8 cong-cu/ghep_goi.py <en.json> <thư mục việc> [...] [--khoa khoa.txt]
Khi đồng bộ: CHỈ ghép thư mục đồng bộ mới (vi-VN.json đã chứa phần cũ) và luôn kèm --khoa: mọi khóa trong danh sách
phải có kết quả mới trong thư mục đó, thiếu thì thoát 1 và không ghi gói."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from chung import lam_phang, dung_lai, doc_json, ghi_json, GOC
from kiem_trung import cap_nhat_cho

args = sys.argv[1:]
p_khoa = None
if '--khoa' in args:
    i = args.index('--khoa'); p_khoa = args[i + 1]; del args[i:i + 2]
en_mau = doc_json(args[0])
en = lam_phang(en_mau)
p_vi = GOC / 'locales/vi-VN.json'
vi = lam_phang(doc_json(p_vi)) if p_vi.exists() else {}
moi = 0
co_moi = set()
for thu in args[1:]:
    td = Path(thu) / 'tai-dung.json'
    if td.exists():
        for k, v in json.loads(td.read_text(encoding='utf-8')).items():
            vi[k] = v; moi += 1; co_moi.add(k)
    f = Path(thu) / 'xong.jsonl'
    if not f.exists():
        continue
    for d in f.read_text(encoding='utf-8').splitlines():
        if d.strip():
            for k, v in json.loads(d)['ket_qua'].items():
                vi[k] = v; moi += 1; co_moi.add(k)
if p_khoa:
    can = {l.strip() for l in Path(p_khoa).read_text(encoding='utf-8').splitlines() if l.strip()}
    thieu_moi = sorted(can - co_moi)
    if thieu_moi:
        print(f'HONG: {len(thieu_moi)} khóa trong {p_khoa} chưa có bản dịch mới (vd {thieu_moi[:5]}); không ghi gói.')
        sys.exit(1)
p_sua = GOC / 'tieng-viet/sua-tay.json'
sua = {k: v for k, v in doc_json(p_sua).items() if not k.startswith('_')} if p_sua.exists() else {}
la = [k for k in sua if k not in en]
if la:
    print('CANH BAO sua-tay có khóa không còn trong bản Anh:', la)
vi.update({k: v for k, v in sua.items() if k in en})
thua = [k for k in vi if k not in en]
ghi_json(p_vi, dung_lai({k: v for k, v in vi.items() if k in en}, en_mau))
print(f'ghép {moi} chuỗi; sửa tay {len(sua)}; tổng {sum(1 for k in en if k in vi)}/{len(en)}; bỏ {len(thua)} khóa không còn trong bản Anh')
if p_khoa:  # dịch bổ sung: KHÔNG ghi đè bản dịch mới, chỉ liệt kê câu trùng cần người xem (xem kiem_trung.py)
    cho = cap_nhat_cho(en, {k: v for k, v in vi.items() if k in en}, co_moi - set(sua))
    print(f'chờ xem {len(cho)} chuỗi trùng câu dịch khác (đã ghi tieng-viet/cho-xem.json)')
    for k, m in cho.items():
        print(f'  CHO XEM {k}: EN={m["en"]!r} đang là {m["vi"]!r}, đề xuất {m["de_xuat"]!r}')
