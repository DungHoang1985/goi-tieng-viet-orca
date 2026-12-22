"""Phép thử kiem_trung: câu trùng dịch khác nhau phải có ngoại lệ có lý do. Có ca cố ý sai."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'cong-cu'))
from kiem_trung import kiem, dong_nhat, doc_ngoai_le

EN = {'a.one': 'Open', 'a.two': 'Open', 'a.three': 'Open'}
VI = {'a.one': 'Mở', 'a.two': 'Đang mở', 'a.three': 'Mở'}
NL = {'Open': {'ban': ['Mở', 'Đang mở'], 'ly_do': 'nút và trạng thái'}}
CA = [  # (tên, en, vi, ngoại lệ, phải lỗi)
    ('giống nhau', EN, dict.fromkeys(EN, 'Mở'), {}, False),
    ('có ngoại lệ', EN, VI, NL, False),
    ('SAI: khác nhau không ngoại lệ', EN, VI, {}, True),
    ('SAI: ngoại lệ thiếu lý do', EN, VI, {'Open': {'ban': ['Mở', 'Đang mở'], 'ly_do': ' '}}, True),
    ('SAI: kiểu thứ ba ngoài danh sách', EN, {**VI, 'a.three': 'Mở ra'}, NL, True),
]
hong = 0
for ten, en, vi, nl, phai_loi in CA:
    if bool(kiem(en, vi, nl)[0]) != phai_loi:
        print('HONG:', ten); hong += 1
for ten, vi, nl, moi, mong in [
    ('khóa mới theo cách dịch đã có', {**VI, 'a.two': 'Mở', 'a.three': 'Mở ra'}, {}, {'a.three'}, 'Mở'),
    ('khóa mới đã nằm trong ngoại lệ thì giữ', {**VI}, NL, {'a.two'}, None),
    ('khóa mới lệch ngoại lệ thì về bản được phép', {**VI, 'a.two': 'Mở ra'}, NL, {'a.two'}, 'Mở'),
]:
    goc = dict(vi)
    dong_nhat(EN, vi, moi, nl)
    k = next(iter(moi))
    if vi[k] != (mong or goc[k]) or kiem(EN, vi, nl)[0]:
        print('HONG:', ten, vi); hong += 1
if any(not v.get('ly_do', '').strip() or len(v.get('ban', [])) < 2 for v in doc_ngoai_le().values()):
    print('HONG: tệp ngoại lệ có mục thiếu lý do hoặc ít hơn 2 bản dịch'); hong += 1
tong = len(CA) + 4
print(f'{tong-hong}/{tong} DAT'); sys.exit(1 if hong else 0)
