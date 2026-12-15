"""kiem_goi.py phải ĐẠT với gói thật và HỎNG với các bản cố ý sai (thiếu khóa, thừa khóa, lệch biến, JSON hỏng)."""
import json, subprocess, sys, tempfile, copy
from pathlib import Path
G = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(G / 'cong-cu'))
from chung import lam_phang, dung_lai
EN, VI = G / 'reference/en.json', G / 'locales/vi-VN.json'
en_mau = json.loads(EN.read_text(encoding='utf-8'))
vi = lam_phang(json.loads(VI.read_text(encoding='utf-8')))
def chay(p):
    return subprocess.run([sys.executable, '-X', 'utf8', str(G / 'cong-cu/kiem_goi.py'), str(EN), str(p)], capture_output=True).returncode
k_bien = next(k for k, v in lam_phang(en_mau).items() if '{{' in v)
ca = {}
a = dict(vi); a.pop(next(iter(a))); ca['thiếu khóa'] = dung_lai(a, en_mau)
b = dung_lai(vi, en_mau); b['khoa_bia'] = 'x'; ca['thừa khóa'] = b
c = dict(vi); c[k_bien] = c[k_bien].replace('{{', '{').replace('}}', '}'); ca['lệch biến'] = dung_lai(c, en_mau)
d = dict(vi); d[next(iter(d))] = 123; ca['giá trị không phải chuỗi'] = dung_lai(d, en_mau)
e = dict(vi); k0 = next(iter(e)); e[k0] = 'x' * (6 * 1024 * 1024); ca['vượt 5 MiB'] = dung_lai(e, en_mau)
hong = 0
with tempfile.TemporaryDirectory() as t:
    if chay(VI) != 0:
        print('GOI THAT KHONG DAT'); hong += 1
    for ten, o in ca.items():
        p = Path(t) / 'x.json'; p.write_text(json.dumps(o, ensure_ascii=False), encoding='utf-8')
        if chay(p) == 0: print('CA SAI LOT QUA:', ten); hong += 1
    p = Path(t) / 'y.json'; p.write_text('{"a": ', encoding='utf-8')
    if chay(p) == 0: print('CA SAI LOT QUA: JSON hỏng'); hong += 1
print(f'{7-hong}/7 DAT'); sys.exit(1 if hong else 0)
