"""Phép thử kiem_trung và phần dịch bổ sung của ghep_goi. Có ca cố ý sai."""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path
G = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(G / 'cong-cu'))
from kiem_trung import kiem, doc_tep, TEP, TEP_CHO

EN = {'a.nut': 'Open', 'a.trangThai': 'Open'}
VI = {'a.nut': 'Mở', 'a.trangThai': 'Đang mở'}
NL = {'Open': {'ly_do': 'nút và trạng thái', 'khoa': dict(VI)}}
CHO = {'a.trangThai': {'en': 'Open', 'vi': 'Đang mở', 'de_xuat': 'Mở'}}
CA = [  # (tên, vi, ngoại lệ, chờ xem, phải lỗi)
    ('giống nhau', dict.fromkeys(EN, 'Mở'), {}, {}, False),
    ('đúng khóa đúng bản', VI, NL, {}, False),
    ('chờ xem chỉ cảnh báo', VI, {}, CHO, False),
    ('SAI: khác nhau không ngoại lệ', VI, {}, {}, True),
    ('SAI: hoán đổi hai bản dịch', {'a.nut': 'Đang mở', 'a.trangThai': 'Mở'}, NL, {}, True),
    ('SAI: bản thứ ba', {**VI, 'a.nut': 'Mở ra'}, NL, {}, True),
    ('SAI: khóa chưa duyệt', VI, {'Open': {'ly_do': 'x', 'khoa': {'a.nut': 'Mở'}}}, {}, True),
    ('SAI: lý do trống', VI, {'Open': {'ly_do': ' ', 'khoa': dict(VI)}}, {}, True),
    ('SAI: lý do null', VI, {'Open': {'ly_do': None, 'khoa': dict(VI)}}, {}, True),
    ('SAI: thiếu bảng khóa', VI, {'Open': {'ly_do': 'x'}}, {}, True),
    ('SAI: cả hai khóa đã duyệt về cùng một bản', dict.fromkeys(EN, 'Mở'), NL, {}, True),
    ('SAI: khóa đã duyệt bị hoán đổi dù có trong chờ xem', {'a.nut': 'Đang mở', 'a.trangThai': 'Mở'}, NL,
     {'a.nut': {'en': 'Open', 'vi': 'Đang mở'}, 'a.trangThai': {'en': 'Open', 'vi': 'Mở'}}, True),
    ('SAI: chờ xem ghi bản dịch cũ', VI, {}, {'a.trangThai': {'en': 'Open', 'vi': 'Mở ra'}}, True),
]
hong = []
def ca(ten, dk):
    if not dk:
        hong.append(ten); print('HONG:', ten)
for ten, vi, nl, cho, phai_loi in CA:
    ca(ten, bool(kiem(EN, vi, nl, cho)[0]) == phai_loi)

def ghep(cu, moi, ngoai_le, en):
    """Chạy ghep_goi --khoa thật trên bản sao nhỏ của kho; trả (mã thoát, stdout, vi, chờ xem, mã kiem_trung)."""
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        shutil.copytree(G / 'cong-cu', t / 'cong-cu', ignore=shutil.ignore_patterns('__pycache__'))
        (t / 'reference').mkdir(); (t / 'tieng-viet').mkdir(); (t / 'locales').mkdir(); (t / 'lo').mkdir()
        for f in ('protected-copy-keys.json', 'translatable-plugin-chrome.json'):
            shutil.copy(G / 'reference' / f, t / 'reference' / f)
        def ghi(p, o): (t / p).write_text(json.dumps(o, ensure_ascii=False), encoding='utf-8')
        ghi('reference/en.json', en); ghi('locales/vi-VN.json', cu)
        ghi('tieng-viet/sua-tay.json', {}); ghi('tieng-viet/ngoai-le-trung.json', ngoai_le)
        (t / 'lo/xong.jsonl').write_text(json.dumps({'ket_qua': moi}, ensure_ascii=False) + '\n', encoding='utf-8')
        (t / 'lo/khoa.txt').write_text(''.join(k + '\n' for k in moi), encoding='utf-8')
        chay = lambda *a: subprocess.run([sys.executable, '-X', 'utf8', *map(str, a)], capture_output=True, text=True, encoding='utf-8')
        r = chay(t / 'cong-cu/ghep_goi.py', t / 'reference/en.json', t / 'lo', '--khoa', t / 'lo/khoa.txt')
        k = chay(t / 'cong-cu/kiem_trung.py', t / 'reference/en.json', t / 'locales/vi-VN.json')
        doc = lambda p: json.loads((t / p).read_text(encoding='utf-8')) if (t / p).exists() else {}
        return r.returncode, r.stdout + r.stderr, doc('locales/vi-VN.json'), doc('tieng-viet/cho-xem.json'), k.returncode

# Ghép 1: trạng thái PR mới "Đang mở" không được bị đổi thành "Mở" của nút cũ.
ma, ra, vi, cho, k = ghep({'nut': 'Mở'}, {'trangThai': 'Đang mở'}, {}, {'nut': 'Open', 'trangThai': 'Open'})
ca('ghép 1: giữ bản dịch mới', ma == 0 and vi.get('trangThai') == 'Đang mở')
ca('ghép 1: ghi và in chờ xem', cho.get('trangThai', {}).get('de_xuat') == 'Mở' and 'CHO XEM trangThai' in ra)
ca('ghép 1: CI không đỏ', k == 0)
# Ghép 2: nhóm đã có ngoại lệ Gỡ/Xóa, khóa lịch sử mới "Xóa" không được bị đổi thành "Gỡ".
EN2 = {'plugin': 'Remove', 'muc': 'Remove', 'lichSu': 'Remove'}
NL2 = {'Remove': {'ly_do': 'plugin và mục', 'khoa': {'plugin': 'Gỡ', 'muc': 'Xóa'}}}
ma, ra, vi, cho, k = ghep({'plugin': 'Gỡ'}, {'lichSu': 'Xóa', 'muc': 'Xóa'}, NL2, EN2)
ca('ghép 2: giữ bản dịch mới', ma == 0 and vi.get('lichSu') == 'Xóa')
ca('ghép 2: khóa chưa duyệt vào chờ xem, khóa đã duyệt thì không', 'lichSu' in cho and 'muc' not in cho)
ca('ghép 2: CI không đỏ', k == 0)
# Dịch bổ sung không tạo khác biệt thì không ghi mục nào.
ma, ra, vi, cho, k = ghep({'nut': 'Mở'}, {'trangThai': 'Mở'}, {}, {'nut': 'Open', 'trangThai': 'Open'})
ca('ghép 3: không có gì chờ xem', ma == 0 and not cho and k == 0)

# Ghép 4: nhóm cùng câu chỉ gồm khóa cũ đang lệch (vd Orca bỏ bảo vệ một khóa) cũng không làm CI đỏ.
ma, ra, vi, cho, k = ghep({'nut': 'Mở', 'nut2': 'Mở', 'cu': 'Mở ra'}, {'khac': 'Khác'}, {},
                          {'nut': 'Open', 'nut2': 'Open', 'cu': 'Open', 'khac': 'Other'})
ca('ghép 4: khóa cũ lệch vào chờ xem, CI không đỏ', ma == 0 and list(cho) == ['cu'] and vi['cu'] == 'Mở ra' and k == 0)
# Ghép 5: hai khóa đã duyệt bị đảo chỗ, dịch bổ sung một khóa không liên quan: vẫn đỏ, không vào hàng chờ.
NL5 = {'Open': {'ly_do': 'nút và trạng thái', 'khoa': {'nut': 'Mở', 'trangThai': 'Đang mở'}}}
ma, ra, vi, cho, k = ghep({'nut': 'Đang mở', 'trangThai': 'Mở'}, {'khac': 'Khác'}, NL5,
                          {'nut': 'Open', 'trangThai': 'Open', 'khac': 'Other'})
ca('ghép 5: khóa đã duyệt không vào hàng chờ, kiem_trung vẫn đỏ', ma == 0 and not cho and k == 1)
nl = doc_tep(TEP)
ca('tệp ngoại lệ thật: mỗi mục có lý do và bảng khóa', all(
    isinstance(v.get('ly_do'), str) and v['ly_do'].strip() and len(v.get('khoa', {})) >= 1 for v in nl.values()))
ca('tệp chờ xem thật đọc được', TEP_CHO.exists())
tong = len(CA) + 11
print(f'{tong-len(hong)}/{tong} DAT'); sys.exit(1 if hong else 0)
