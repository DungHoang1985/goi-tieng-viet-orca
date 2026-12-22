"""Cùng một câu tiếng Anh mà dịch khác nhau thì từng khóa phải được duyệt kèm đúng bản dịch của nó.
Dùng: python -X utf8 cong-cu/kiem_trung.py <en.json> <vi-VN.json> [ngoai-le-trung.json [cho-xem.json]]
Bỏ qua khóa Orca bảo vệ (gói không ghi đè được). Thoát 1 khi có khóa chưa được duyệt.

- ngoai-le-trung.json: {"câu tiếng Anh": {"ly_do": "...", "khoa": {"khóa": "bản dịch đã duyệt"}}}.
  Khóa đã duyệt mà khác bản duyệt (kể cả hoán đổi, hay cả nhóm về một bản) là lỗi, không vào hàng chờ.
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

def da_duyet(e, n):
    """Bảng khóa -> bản dịch đã duyệt của một mục ngoại lệ hợp lệ."""
    return n['khoa'] if n is not None and _hop_le(n) else {}

def kiem_nhom(e, ks, vi, n, cho):
    """Xét các khóa CHƯA có bản duyệt của một nhóm cùng câu Anh có hơn một bản dịch. Trả (lỗi, khóa gây lỗi).
    Khóa đã có bản duyệt do kiem() đối chiếu riêng, không bao giờ vào hàng chờ."""
    duyet = da_duyet(e, n)
    con = [k for k in ks if k not in duyet and not _cho(cho, k, e, vi[k])]
    if n is None:
        ban = sorted({vi[k] for k in con})
        if len(ban) < 2:
            return [], []
        return [f'{e!r} dịch {len(ban)} kiểu, chưa có ngoại lệ: {ban} (vd {con[:3]})'], con
    return [f'{e!r}: {k} = {vi[k]!r}, khóa chưa được duyệt' for k in con], con

def kiem(en, vi, ngoai_le, cho=None):
    """Trả (lỗi, cảnh báo). Khóa đã duyệt luôn được đối chiếu trước, dù nhóm còn mấy bản dịch."""
    cho = cho or {}
    loi, cb = [], []
    nhom_hien = nhom(en, vi)
    for e, n in ngoai_le.items():
        if not _hop_le(n):
            loi.append(f'{e!r}: ngoại lệ thiếu lý do (chuỗi không trống) hoặc thiếu bảng khóa')
            continue
        lech = [f'{e!r}: {k} = {vi[k]!r}, bản được duyệt {v!r}' for k, v in n['khoa'].items()
                if k in nhom_hien.get(e, []) and vi[k] != v]
        loi += lech
        if not lech and len({vi[k] for k in nhom_hien.get(e, [])}) < 2:
            cb.append(f'ngoại lệ không còn cần: {e!r}')
    for e, ks in nhom_hien.items():
        if len({vi[k] for k in ks}) < 2:
            continue
        n = ngoai_le.get(e)
        if n is not None and not _hop_le(n):
            continue  # đã báo ở trên
        loi += kiem_nhom(e, ks, vi, n, cho)[0]
        cb += [f'chờ xem: {k} = {vi[k]!r} ({e!r})' for k in ks if k not in da_duyet(e, n) and _cho(cho, k, e, vi[k])]
    return loi, cb

def de_xuat(en, vi, khoa_moi, ngoai_le, cho):
    """Sau một lần dịch bổ sung: khóa CHƯA có bản duyệt làm phép kiểm đỏ -> mục chờ xem. KHÔNG sửa `vi`.
    Khóa đã duyệt mà lệch không vào đây: phép kiểm vẫn đỏ cho tới khi người sửa."""
    ra = {}
    for e, ks in nhom(en, vi).items():
        if len({vi[k] for k in ks}) < 2:
            continue
        n = ngoai_le.get(e)
        sai = kiem_nhom(e, ks, vi, n, cho)[1]
        duyet = da_duyet(e, n)
        cu = collections.Counter(duyet[k] for k in ks if k in duyet) or collections.Counter(vi[k] for k in ks if k not in khoa_moi)
        goi_y = (cu or collections.Counter(vi[k] for k in ks)).most_common(1)[0][0]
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
