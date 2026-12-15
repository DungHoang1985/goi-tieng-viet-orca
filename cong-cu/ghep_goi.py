"""Ghép kết quả lô (xong.jsonl của một hay nhiều thư mục việc) vào locales/vi-VN.json.
Bản dịch có sẵn trong vi-VN.json được giữ, kết quả mới ghi đè theo khóa.
Dùng: python -X utf8 cong-cu/ghep_goi.py <en.json> <thư mục việc> [...]"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from chung import lam_phang, dung_lai, doc_json, ghi_json, GOC

en_mau = doc_json(sys.argv[1])
en = lam_phang(en_mau)
p_vi = GOC / 'locales/vi-VN.json'
vi = lam_phang(doc_json(p_vi)) if p_vi.exists() else {}
moi = 0
for thu in sys.argv[2:]:
    f = Path(thu) / 'xong.jsonl'
    if not f.exists():
        continue
    for d in f.read_text(encoding='utf-8').splitlines():
        if d.strip():
            for k, v in json.loads(d)['ket_qua'].items():
                vi[k] = v; moi += 1
p_sua = GOC / 'tieng-viet/sua-tay.json'
sua = {k: v for k, v in doc_json(p_sua).items() if not k.startswith('_')} if p_sua.exists() else {}
la = [k for k in sua if k not in en]
if la:
    print('CANH BAO sua-tay có khóa không còn trong bản Anh:', la)
vi.update({k: v for k, v in sua.items() if k in en})
thua = [k for k in vi if k not in en]
ghi_json(p_vi, dung_lai({k: v for k, v in vi.items() if k in en}, en_mau))
print(f'ghép {moi} chuỗi; sửa tay {len(sua)}; tổng {sum(1 for k in en if k in vi)}/{len(en)}; bỏ {len(thua)} khóa không còn trong bản Anh')
