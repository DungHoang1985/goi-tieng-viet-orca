"""Cùng một câu tiếng Anh mà dịch khác nhau thì từng khóa phải được duyệt kèm đúng bản dịch của nó.
Dùng: python -X utf8 cong-cu/kiem_trung.py <en.json> <vi-VN.json> [ngoai-le-trung.json [cho-xem.json]]
Bỏ qua khóa Orca bảo vệ (gói không ghi đè được). Thoát 1 khi có khóa chưa được duyệt.

- ngoai-le-trung.json: {"câu tiếng Anh": {"ly_do": "...", "khoa": {"khóa": "bản dịch đã duyệt"}}}.
  Khóa bị đổi sang bản dịch khác (kể cả hoán đổi giữa hai khóa) là lỗi.
- cho-xem.json: {"khóa": {"en", "vi", "de_xuat"}}. Do ghep_goi.py ghi khi dịch bổ sung tạo thêm cách dịch;
  chỉ cảnh báo, để lịch hằng ngày không đỏ. Người soát xong thì chuyển sang ngoại lệ hoặc sửa bản dịch."""
import collections, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from chung import lam_phang, doc_json, ghi_json, GOC
from bao_ve import bi_bao_ve

TEP = GOC / 'tieng-viet/ngoai-le-trung.json'
TEP_CHO = GOC / 'tieng-viet/cho-xem.json'

def doc_tep(p):
    return {k: v for k, v in doc_json(p).items() if k != '_ghi_chu'} if Path(p).exists() else {}

def nhom(en, vi):
    ra = collections.defaultdict(list)
    for k, e in en.items():
        if k in vi and not bi_bao_ve(k):
            ra[e].append(k)
    return ra

def _cho(cho, k, e, v):
    m = cho.get(k)
    return isinstance(m, dict) and m.get('en') == e and m.get('vi') == v

def _hop_le(n):
    return (isinstance(n, dict) and isinstance(n.get('ly_do'), str) and n['ly_do'].strip() != ''
            and isinstance(n.get('khoa'), dict))

def kiem_nhom(e, ks, vi, n, cho):
    """Trả (lỗi, khóa gây lỗi) của một nhóm cùng câu Anh đang có hơn một bản dịch."""
    if n is not None and not _hop_le(n):
        return [f'{e!r}: ngoại lệ thiếu lý do (chuỗi không trống) hoặc thiếu bảng khóa'], []
    con = [k for k in ks if not _cho(cho, k, e, vi[k])]
    if n is None:
        ban = sorted({vi[k] for k in con})
        if len(ban) < 2:
            return [], []
        return [f'{e!r} dịch {len(ban)} kiểu, chưa có ngoại lệ: {ban} (vd {con[:3]})'], con
    sai = [k for k in con if n['khoa'].get(k) != vi[k]]
    return [f'{e!r}: {k} = {vi[k]!r}, bản được duyệt {n["khoa"].get(k)!r}' for k in sai], sai

def kiem(en, vi, ngoai_le, cho=None):
    """Trả (lỗi, cảnh báo)."""
    cho = cho or {}
    loi, cb, con = [], [], set()
    for e, ks in nhom(en, vi).items():
        if len({vi[k] for k in ks}) < 2:
            continue
        con.add(e)
        loi += kiem_nhom(e, ks, vi, ngoai_le.get(e), cho)[0]
        cb += [f'chờ xem: {k} = {vi[k]!r} ({e!r})' for k in ks if _cho(cho, k, e, vi[k])]
    cb += [f'ngoại lệ không còn cần: {e!r}' for e in ngoai_le if e not in con]
    return loi, cb

def de_xuat(en, vi, khoa_moi, ngoai_le, cho):
    """Sau một lần dịch bổ sung: mọi khóa làm phép kiểm đỏ -> mục chờ xem, để lịch hằng ngày không đỏ CI. KHÔNG sửa `vi`.
    Lịch chỉ chạy khi cây sạch (CI đang xanh), nên khóa đỏ lúc này là do lần đồng bộ (khóa mới, đổi chữ, đổi danh sách bảo vệ)."""
    ra = {}
    for e, ks in nhom(en, vi).items():
        if len({vi[k] for k in ks}) < 2:
            continue
        n = ngoai_le.get(e)
        sai = kiem_nhom(e, ks, vi, n, cho)[1]
        cu = collections.Counter(vi[k] for k in ks if k not in khoa_moi)
        goi_y = cu.most_common(1)[0][0] if cu else collections.Counter(vi[k] for k in ks).most_common(1)[0][0]
        for k in sai:
            if n is not None or vi[k] != goi_y:
                ra[k] = {'en': e, 'vi': vi[k], 'de_xuat': goi_y if goi_y != vi[k] else None}
    return ra

def cap_nhat_cho(en, vi, khoa_moi, p_cho=None, ngoai_le=None):
    """Bỏ mục chờ xem đã lỗi thời, thêm mục mới, ghi tệp. Trả các mục mới."""
    p_cho = p_cho or TEP_CHO
    tep = doc_json(p_cho) if Path(p_cho).exists() else {}
    giu = {k: m for k, m in tep.items() if k == '_ghi_chu' or (k in en and k in vi and _cho(tep, k, en[k], vi[k]))}
    moi = de_xuat(en, vi, khoa_moi, doc_tep(TEP) if ngoai_le is None else ngoai_le,
                  {k: v for k, v in giu.items() if k != '_ghi_chu'})
    giu.update(moi)
    ghi_json(p_cho, giu)
    return moi

if __name__ == '__main__':
    en, vi = (lam_phang(doc_json(p)) for p in sys.argv[1:3])
    loi, cb = kiem(en, vi, doc_tep(sys.argv[3] if len(sys.argv) > 3 else TEP),
                   doc_tep(sys.argv[4] if len(sys.argv) > 4 else TEP_CHO))
    for x in cb[:20]: print('  CANH BAO', x)
    for x in loi[:40]: print('  LOI', x)
    print(f'khóa trùng câu chưa được duyệt: {len(loi)} | cảnh báo {len(cb)}')
    print('KET QUA:', 'HONG' if loi else 'DAT')
    sys.exit(1 if loi else 0)
