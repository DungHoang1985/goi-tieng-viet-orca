"""Đồng bộ khi Orca ra bản mới: so en.json mới với reference/en.json, liệt kê khóa mới/đổi/bỏ.
Dùng: python -X utf8 cong-cu/dong_bo.py <en.json mới> <ra: danh-sach-khoa.txt>
Sau đó: ngu_canh.py (mã nguồn bản mới) -> tao_viec.py --chi-khoa danh-sach-khoa.txt -> chạy lô -> ghep_goi.py -> kiem_goi.py,
rồi chép en.json mới đè reference/en.json."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from chung import lam_phang, doc_json, GOC

cu = lam_phang(doc_json(GOC / 'reference/en.json'))
moi = lam_phang(doc_json(sys.argv[1]))
them = [k for k in moi if k not in cu]
doi = [k for k in moi if k in cu and moi[k] != cu[k]]
bo = [k for k in cu if k not in moi]
Path(sys.argv[2]).write_text(''.join(k + '\n' for k in them + doi), encoding='utf-8')
sua = doc_json(GOC / 'tieng-viet/sua-tay.json')
giao = [k for k in doi + bo if k in sua]
if giao:
    print('CAN XEM LAI tieng-viet/sua-tay.json — chữ Anh của các khóa sửa tay đã đổi/bỏ (bản sửa tay chỉ được dùng khi còn qua phép kiểm):')
    for k in giao:
        print(f'  {k}: EN cũ {cu.get(k)!r} -> mới {moi.get(k)!r}')
print(f'mới {len(them)} | đổi chữ {len(doi)} | bỏ {len(bo)} -> {len(them)+len(doi)} khóa cần dịch ghi vào {sys.argv[2]}')
