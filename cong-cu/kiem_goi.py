"""Kiểm toàn bộ gói: JSON hợp lệ, đủ khóa so với bản Anh, từng chuỗi qua kiem_cap, dung lượng.
Dùng: python -X utf8 cong-cu/kiem_goi.py <en.json> <vi-VN.json> [--canh-bao tệp.txt]
Thoát 0 khi không có lỗi chặn."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from chung import lam_phang
from kiem_chuoi import kiem_cap

p_en, p_vi = sys.argv[1], sys.argv[2]
try:
    vi_raw = json.loads(Path(p_vi).read_text(encoding='utf-8'))
except Exception as e:
    print('JSON HONG:', e); sys.exit(1)
en = lam_phang(json.loads(Path(p_en).read_text(encoding='utf-8')))
vi = lam_phang(vi_raw)
loi, cb = [], []
thieu = [k for k in en if k not in vi]
thua = [k for k in vi if k not in en]
khong_chuoi = [k for k, v in vi.items() if not isinstance(v, str)]
for k in en:
    if k in vi and isinstance(vi[k], str):
        l, c = kiem_cap(en[k], vi[k], k)
        loi += [f'{k}: {x}' for x in l]
        cb += [f'{k}: {x} | EN={en[k]!r} VI={vi[k]!r}' for x in c]
co = Path(p_vi).stat().st_size
print(f'khóa Anh {len(en)} | có bản Việt {len(en)-len(thieu)} | thiếu {len(thieu)} | thừa {len(thua)} | không phải chuỗi {len(khong_chuoi)}')
print(f'lỗi chặn {len(loi)} | cảnh báo {len(cb)} | dung lượng {co/1024/1024:.2f} MiB (trần 5 MiB)')
for x in loi[:30]: print('  LOI', x)
for k in thieu[:10]: print('  THIEU', k)
for k in thua[:10]: print('  THUA', k)
if '--canh-bao' in sys.argv:
    Path(sys.argv[sys.argv.index('--canh-bao') + 1]).write_text('\n'.join(cb) + '\n', encoding='utf-8')
hong = bool(loi or thieu or thua or khong_chuoi or co > 5 * 1024 * 1024)
print('KET QUA:', 'HONG' if hong else 'DAT')
sys.exit(1 if hong else 0)
