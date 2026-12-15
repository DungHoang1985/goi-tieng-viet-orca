"""kiem.py cho công cụ lô: đủ khóa, giữ biến/thẻ/xuống dòng/phím tắt, không trống, không từ cấm."""
import json, sys
from pathlib import Path
_T = Path(__file__).resolve().parent
sys.path.insert(0, str(_T.parent.parent / 'cong-cu'))
from kiem_chuoi import kiem_cap

def kiem(du_lieu, viec):
    goc = json.loads((_T / 'nhom' / f'{viec["id"]}.json').read_text(encoding='utf-8'))
    ds = du_lieu.get('ds')
    if not isinstance(ds, list):
        raise ValueError('thiếu ds')
    ra = {}
    for m in ds:
        if not isinstance(m, dict):
            raise ValueError('phần tử ds không phải object')
        k = str(m.get('k'))
        if k in ra:
            raise ValueError(f'trùng k={k}')
        ra[k] = m.get('v')
    if set(ra) != set(goc):
        raise ValueError(f'khóa lệch: thiếu {sorted(set(goc)-set(ra))[:10]} thừa {sorted(set(ra)-set(goc))[:10]}')
    sua = json.loads((_T.parent.parent / 'tieng-viet/sua-tay.json').read_text(encoding='utf-8'))
    for k, g in goc.items():
        # khóa đã sửa tay: dùng bản sửa tay chỉ khi nó còn hợp với chữ Anh hiện tại; không thì giữ kết quả mô hình
        if g['khoa'] in sua and not kiem_cap(g['en'], sua[g['khoa']], g['khoa'])[0]:
            ra[k] = sua[g['khoa']]
    loi = []
    for k, g in goc.items():
        l, _ = kiem_cap(g['en'], ra[k], g['khoa'])
        if l:
            loi.append(f'[{k}] {g["khoa"]}: {"; ".join(l)}')
    if loi:
        raise ValueError(' | '.join(loi[:8]))
    return {goc[k]['khoa']: ra[k] for k in goc}
