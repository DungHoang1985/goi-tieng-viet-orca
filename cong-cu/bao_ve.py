"""Khóa Orca không cho gói ngôn ngữ ghi đè (bản sao luật của Orca: plugin-protected-copy.ts + isProtectedPluginTranslationPath).
Nguồn dữ liệu: reference/protected-copy-keys.json, reference/translatable-plugin-chrome.json (cập nhật khi đồng bộ bản mới)."""
import json, re
from pathlib import Path
_G = Path(__file__).resolve().parent.parent
_pc = json.loads((_G / 'reference/protected-copy-keys.json').read_text(encoding='utf-8'))
_ch = json.loads((_G / 'reference/translatable-plugin-chrome.json').read_text(encoding='utf-8'))
_K, _P = set(_pc['keys']), _pc['prefixes']
_CHROME, _ROOT, _MOD = set(_ch['chrome']), _ch['root'], re.compile(_ch['module_re'], re.I)
_PL = re.compile(r'_(?:zero|one|two|few|many|other)$')

def bi_bao_ve(k):
    if any(k.startswith(p) for p in _P):
        return True
    c = k
    while c:
        if c in _K or ('_' in c and _PL.sub('', c) in _K):
            return True
        c = c.rsplit('.', 1)[0] if '.' in c else ''
    if k.startswith(_ROOT) and k not in _CHROME and _MOD.match(k[len(_ROOT):]):
        return True
    return False
