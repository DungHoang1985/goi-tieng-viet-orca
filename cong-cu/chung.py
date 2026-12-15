"""Hàm dùng chung: làm phẳng / dựng lại JSON lồng nhau, tìm biến giữ chỗ."""
import json, re
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
PLURAL_RE = re.compile(r'_(zero|one|two|few|many|other)$')

def doc_json(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))

def ghi_json(p, o):
    Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(p).write_text(json.dumps(o, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

def lam_phang(o, p='', ra=None):
    ra = {} if ra is None else ra
    for k, v in o.items():
        q = f'{p}.{k}' if p else k
        if isinstance(v, dict):
            lam_phang(v, q, ra)
        else:
            ra[q] = v
    return ra

def dung_lai(phang, mau):
    """Dựng JSON lồng theo đúng thứ tự khóa của `mau` (bản tiếng Anh)."""
    def di(m, p):
        ra = {}
        for k, v in m.items():
            q = f'{p}.{k}' if p else k
            if isinstance(v, dict):
                con = di(v, q)
                if con:
                    ra[k] = con
            elif q in phang:
                ra[k] = phang[q]
        return ra
    return di(mau, '')

# Các thứ phải giữ nguyên giữa bản Anh và bản Việt
MAU_GIU = [
    re.compile(r'\{\{[^{}]*\}\}'),             # biến i18next {{x}}
    re.compile(r'\$t\([^)]*\)'),               # lồng $t(...)
    re.compile(r'</?[A-Za-z][\w.-]*\s*/?>'),   # thẻ <b>, </b>, <actor/>
    re.compile(r'%(?:\d+\$)?[sdifh]'),         # %s %d %h
    re.compile(r'`[^`\n]+`'),                  # đoạn mã trong backtick: giữ nguyên
    re.compile(r'(?<![{\w])\{[A-Za-z_][\w]*\}(?!\})'),  # {host}
]

def cac_bien(s):
    ra = []
    for m in MAU_GIU:
        ra += m.findall(s)
    return sorted(ra)

THE_RE = re.compile(r'</?[A-Za-z][\w.-]*\s*/?>')

def thu_tu_the(s):
    return THE_RE.findall(s)
