"""Chia các khóa cần dịch thành nhóm theo tiền tố khóa, ghi thư mục việc lô.
Dùng: python -X utf8 cong-cu/tao_viec.py <en.json> <ngu-canh.json> <thư mục việc> [--chi-khoa tệp.txt] [--toi-da 70]
--chi-khoa: chỉ dịch các khóa liệt kê (mỗi dòng một khóa) — dùng cho đồng bộ bản mới."""
import argparse, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from chung import lam_phang, doc_json, ghi_json

ap = argparse.ArgumentParser()
ap.add_argument('en'); ap.add_argument('ngu_canh'); ap.add_argument('thu_muc')
ap.add_argument('--chi-khoa'); ap.add_argument('--toi-da', type=int, default=70)
ap.add_argument('--toi-thieu', type=int, default=45); ap.add_argument('--chu-toi-da', type=int, default=7000)
ap.add_argument('--tien-to', default='n'); ap.add_argument('--src', help='thư mục mã nguồn Orca (để in đoạn mã gộp)')
ap.add_argument('--ma-toi-da', type=int, default=9000)
a = ap.parse_args()

en = lam_phang(doc_json(a.en))
nc = doc_json(a.ngu_canh) if a.ngu_canh != '-' else {}
khoa = list(en)
if a.chi_khoa:
    chon = {l.strip() for l in Path(a.chi_khoa).read_text(encoding='utf-8').splitlines() if l.strip()}
    la = chon - set(en)
    if la:
        print(f'CANH BAO: {len(la)} khóa trong --chi-khoa không có trong bản Anh, bỏ qua (vd {sorted(la)[:3]})')
    khoa = [k for k in khoa if k in chon]
if not khoa:
    print('Không có khóa nào cần dịch.'); sys.exit(0)
if (Path(a.thu_muc) / 'xong.jsonl').exists():
    print('Thư mục việc đã có xong.jsonl: tạo lại sẽ trùng mã việc. Dùng thư mục mới.'); sys.exit(2)

def cha(k):
    return k.rsplit('.', 1)[0] if '.' in k else ''

# gom theo khóa cha, giữ thứ tự en.json
cum = []
for k in khoa:
    if cum and cum[-1][0] == cha(k):
        cum[-1][1].append(k)
    else:
        cum.append((cha(k), [k]))
# cắt cụm quá lớn
cat = []
for c, ks in cum:
    for i in range(0, len(ks), a.toi_da):
        cat.append((c, ks[i:i + a.toi_da]))
# gộp cụm nhỏ liền nhau (cùng gốc 2 cấp đầu) cho đủ cỡ
nhom = []
def goc(c): return '.'.join(c.split('.')[:2])
for c, ks in cat:
    chu = sum(len(en[k]) for k in ks)
    if nhom:
        n = nhom[-1]
        if (len(n['khoa']) < a.toi_thieu and len(n['khoa']) + len(ks) <= a.toi_da
                and n['chu'] + chu <= a.chu_toi_da and goc(n['cha'][0]) == goc(c)):
            n['khoa'] += ks; n['cha'].append(c); n['chu'] += chu
            continue
    nhom.append({'khoa': list(ks), 'cha': [c], 'chu': chu})
# tách nhóm quá nhiều chữ
ra_nhom = []
for n in nhom:
    cur = []; chu = 0
    for k in n['khoa']:
        if cur and chu + len(en[k]) > a.chu_toi_da:
            ra_nhom.append(cur); cur = []; chu = 0
        cur.append(k); chu += len(en[k])
    if cur: ra_nhom.append(cur)

_tep_cache = {}
def dong_tep(rel):
    if rel not in _tep_cache:
        try:
            _tep_cache[rel] = (Path(a.src) / rel).read_text(encoding='utf-8').splitlines()
        except Exception:
            _tep_cache[rel] = []
    return _tep_cache[rel]

def khoi_ma(ks, rong):
    """Gộp các vùng mã quanh chỗ dùng của mọi khóa trong nhóm, mỗi vùng in một lần."""
    vung = {}
    for k in ks:
        for d in nc.get(k, {}).get('dung', [])[:1]:
            vung.setdefault(d['tep'], []).append(d['dong'])
    ra = []
    for tep, ds in vung.items():
        L = dong_tep(tep)
        if not L:
            continue
        doan = []
        for n in sorted(set(ds)):
            a0, b0 = max(1, n - rong), min(len(L), n + rong)
            if doan and a0 <= doan[-1][1] + 1:
                doan[-1][1] = max(doan[-1][1], b0)
            else:
                doan.append([a0, b0])
        ra.append(f'--- {tep}')
        for a0, b0 in doan:
            ra += [f'{j:5d}| {L[j-1].strip()[:200]}' for j in range(a0, b0 + 1) if L[j-1].strip()]
            ra.append('  ...')
    return '\n'.join(ra)

def khoi(i, k):
    r = [f'[{i}] {k}', f'EN: {json.dumps(en[k], ensure_ascii=False)}']
    x = nc.get(k, {})
    if 'fr' in x:
        r.append(f'FR: {json.dumps(x["fr"], ensure_ascii=False)}')
    if x.get('dung'):
        d = x['dung'][0]
        r.append(f'dùng ở: {d["tep"].rsplit("/", 1)[-1]}:{d["dong"]}')
    return '\n'.join(r)

thu = Path(a.thu_muc); (thu / 'nhom').mkdir(parents=True, exist_ok=True)
viec = []
for j, ks in enumerate(ra_nhom, 1):
    vid = f'{a.tien_to}{j:04d}'
    ghi_json(thu / 'nhom' / f'{vid}.json', {str(i): {'khoa': k, 'en': en[k]} for i, k in enumerate(ks, 1)})
    ma = ''
    if a.src:
        for rong in (4, 2, 1, 0):
            ma = khoi_ma(ks, rong)
            if len(ma) <= a.ma_toi_da:
                break
        ma = ma[:a.ma_toi_da]
    phan = []
    if ma:
        phan.append('=== MÃ NGUỒN NƠI CÁC CHUỖI ĐƯỢC DÙNG (số dòng| mã) ===\n' + ma)
    phan.append(f'=== {len(ks)} CHUỖI CẦN DỊCH (trả đủ k = 1..{len(ks)}) ===\n\n' + '\n\n'.join(khoi(i, k) for i, k in enumerate(ks, 1)))
    viec.append({'id': vid, 'noi_dung': '\n\n'.join(phan)})
(thu / 'viec.jsonl').write_text(''.join(json.dumps(v, ensure_ascii=False) + '\n' for v in viec), encoding='utf-8')
sl = [len(ks) for ks in ra_nhom]
print(f'{len(viec)} việc, {sum(sl)} khóa, cỡ nhóm min {min(sl)} max {max(sl)} tb {sum(sl)//len(sl)}')
