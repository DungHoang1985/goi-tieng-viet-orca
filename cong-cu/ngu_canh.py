"""Dựng ngữ cảnh cho từng khóa: chỗ dùng trong mã nguồn Orca + bản Pháp tham khảo.
Dùng: python -X utf8 cong-cu/ngu_canh.py <thư mục mã nguồn orca> <ra.json>"""
import re, sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from chung import lam_phang, doc_json, ghi_json, PLURAL_RE

src = Path(sys.argv[1])
ra_p = sys.argv[2]
en = lam_phang(doc_json(src / 'src/renderer/src/i18n/locales/en.json'))
fr = lam_phang(doc_json(src / 'src/renderer/src/i18n/locales/fr.json'))
co_so = {}
for k in en:
    co_so.setdefault(PLURAL_RE.sub('', k), []).append(k)

chuoi_re = re.compile(r'''['"`]([A-Za-z][A-Za-z0-9_.\-]{2,})['"`]''')
cho_dung = {}
for f in sorted(src.joinpath('src').rglob('*')):
    if f.suffix not in ('.ts', '.tsx') or '.test.' in f.name or '.fixture.' in f.name:
        continue
    try:
        dong = f.read_text(encoding='utf-8').splitlines()
    except Exception:
        continue
    rel = f.relative_to(src).as_posix()
    for i, l in enumerate(dong):
        for m in chuoi_re.finditer(l):
            s = m.group(1)
            if s in co_so:
                lst = cho_dung.setdefault(s, [])
                if len(lst) >= 2:
                    continue
                a, b = max(0, i - 3), min(len(dong), i + 3)
                doan = '\n'.join(x.strip()[:170] for x in dong[a:b] if x.strip())
                lst.append({'tep': rel, 'dong': i + 1, 'doan': doan})

ra = {}
for k, v in en.items():
    b = PLURAL_RE.sub('', k)
    r = {}
    if b in cho_dung:
        r['dung'] = cho_dung[b]
    if len(v) <= 40 and k in fr and fr[k] != v:
        r['fr'] = fr[k]
    ra[k] = r
ghi_json(ra_p, ra)
co = sum(1 for r in ra.values() if 'dung' in r)
print(f'khoa {len(ra)}; tim thay cho dung {co} ({co*100//len(ra)}%)')
