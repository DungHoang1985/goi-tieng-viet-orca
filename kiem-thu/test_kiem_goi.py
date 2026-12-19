"""kiem_goi.py phải ĐẠT với gói thật và HỎNG với các bản cố ý sai (thiếu khóa, thừa khóa, lệch biến, JSON hỏng).
Kèm: manifest orca-plugin.json hợp lệ, mọi mục sua-tay.json đã ghép vào gói (mỗi phép có ca cố ý sai)."""
import json, re, subprocess, sys, tempfile, copy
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

def loi_manifest(chu):
    try:
        m = json.loads(chu)
        loi = [t for t in ('id', 'name') if not m[t]]
        if m['manifestVersion'] != 2: loi.append('manifestVersion phải là 2')
        if m['execution'] != 'data': loi.append('execution phải là data')
        if not re.fullmatch(r'\d+\.\d+\.\d+', m['version']): loi.append('version phải dạng x.y.z')
        if not m['engines']['orca']: loi.append('engines.orca')
        goi = m['contributes']['languagePacks']
        if not goi: loi.append('languagePacks rỗng')
        loi += [f"không có tệp {g['path']}" for g in goi if not (G / g['path']).is_file()]
        return loi
    except (ValueError, KeyError, TypeError) as ex:
        return [f'manifest hỏng: {ex!r}']

def loi_sua_tay(sua, en, vi):
    return [f'{k}: ' + ('không có trong en.json' if k not in en else 'chưa ghép vào vi-VN.json (chạy cong-cu/ghep_goi.py)')
            for k, v in sua.items() if not k.startswith('_') and (k not in en or vi.get(k) != v)]

man = (G / 'orca-plugin.json').read_text(encoding='utf-8')
sua = json.loads((G / 'tieng-viet/sua-tay.json').read_text(encoding='utf-8'))
en_phang = lam_phang(en_mau)
k_sua = next(k for k in sua if not k.startswith('_'))
def doi_man(f):
    m = json.loads(man); f(m); return json.dumps(m)
ca_them = {
    'manifestVersion sai': loi_manifest(doi_man(lambda m: m.update(manifestVersion=1))),
    'execution sai': loi_manifest(doi_man(lambda m: m.update(execution='code'))),
    'thiếu id': loi_manifest(doi_man(lambda m: m.pop('id'))),
    'tệp gói không tồn tại': loi_manifest(doi_man(lambda m: m['contributes']['languagePacks'][0].update(path='locales/khong-co.json'))),
    'manifest JSON hỏng': loi_manifest('{"id": '),
    'sua-tay chưa ghép': loi_sua_tay({**sua, k_sua: sua[k_sua] + ' (sửa)'}, en_phang, vi),
    'sua-tay khóa lạ': loi_sua_tay({**sua, 'khoa.bia': 'x'}, en_phang, vi),
}
that = {'orca-plugin.json': loi_manifest(man), 'sua-tay.json': loi_sua_tay(sua, en_phang, vi)}
for ten, loi in that.items():
    if loi: print(f'KHONG DAT {ten}:', loi[:10]); hong += 1
for ten, loi in ca_them.items():
    if not loi: print('CA SAI LOT QUA:', ten); hong += 1
tong = 7 + len(that) + len(ca_them)
print(f'{tong-hong}/{tong} DAT'); sys.exit(1 if hong else 0)
