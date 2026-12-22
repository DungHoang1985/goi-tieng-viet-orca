"""Cùng một câu tiếng Anh mà dịch khác nhau thì phải nằm trong danh sách ngoại lệ có lý do.
Dùng: python -X utf8 cong-cu/kiem_trung.py <en.json> <vi-VN.json> [ngoai-le-trung.json]
Bỏ qua khóa Orca bảo vệ (gói không ghi đè được). Thoát 1 khi có câu dịch nhiều kiểu chưa được phép.
Ngoại lệ: {"câu tiếng Anh": {"ban": [các bản dịch được phép], "ly_do": "..."}}."""
import collections, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from chung import lam_phang, doc_json, GOC
from bao_ve import bi_bao_ve
from kiem_chuoi import kiem_cap

TEP = GOC / 'tieng-viet/ngoai-le-trung.json'

def doc_ngoai_le(p=TEP):
    return {k: v for k, v in doc_json(p).items() if k != '_ghi_chu'}

def nhom(en, vi):
    ra = collections.defaultdict(list)
    for k, e in en.items():
        if k in vi and not bi_bao_ve(k):
            ra[e].append(k)
    return ra

def kiem(en, vi, ngoai_le):
    """Trả (lỗi, cảnh báo)."""
    loi, cb, con = [], [], set()
    for e, ks in nhom(en, vi).items():
        ban = {vi[k] for k in ks}
        if len(ban) < 2:
            continue
        con.add(e)
        n = ngoai_le.get(e)
        if not n:
            loi.append(f'{e!r} dịch {len(ban)} kiểu, chưa có ngoại lệ: {sorted(ban)} (vd {ks[:3]})')
            continue
        if not str(n.get('ly_do', '')).strip():
            loi.append(f'{e!r}: ngoại lệ thiếu lý do')
        la = ban - set(n.get('ban', []))
        if la:
            loi.append(f'{e!r}: bản dịch ngoài danh sách ngoại lệ {sorted(la)}')
    cb += [f'ngoại lệ không còn cần: {e!r}' for e in ngoai_le if e not in con]
    return loi, cb

def dong_nhat(en, vi, khoa_moi, ngoai_le):
    """Sửa `vi` tại chỗ: khóa mới dịch bổ sung không được tạo thêm kiểu dịch cho câu đã có. Trả số khóa đã đổi."""
    so = 0
    for e, ks in nhom(en, vi).items():
        moi = [k for k in ks if k in khoa_moi]
        if not moi:
            continue
        cu = collections.Counter(vi[k] for k in ks if k not in khoa_moi)
        duoc = set(ngoai_le.get(e, {}).get('ban', []))
        if duoc:
            chon = next((v for v, _ in cu.most_common() if v in duoc), None)
        else:
            chon = (cu or collections.Counter(vi[k] for k in moi)).most_common(1)[0][0]
        for k in moi:
            if chon is not None and vi[k] != chon and vi[k] not in duoc and not kiem_cap(en[k], chon, k)[0]:
                vi[k] = chon; so += 1
    return so

if __name__ == '__main__':
    en, vi = (lam_phang(doc_json(p)) for p in sys.argv[1:3])
    loi, cb = kiem(en, vi, doc_ngoai_le(sys.argv[3] if len(sys.argv) > 3 else TEP))
    for x in cb[:10]: print('  CANH BAO', x)
    for x in loi[:40]: print('  LOI', x)
    print(f'câu dịch nhiều kiểu chưa được phép: {len(loi)} | cảnh báo {len(cb)}')
    print('KET QUA:', 'HONG' if loi else 'DAT')
    sys.exit(1 if loi else 0)
