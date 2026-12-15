"""Chế độ dịch bổ sung khi Orca ra bản mới.

  python -X utf8 cong-cu/cap-nhat.py --kiem
      So bản tiếng Anh của Orca đang cài với bản gói đã dịch (reference/en.json). Không gọi AI, không mạng, không tốn tiền.
      Thoát 0: có chuỗi mới/đổi/bỏ (cần cập nhật) · 1: không có gì · 2: lỗi (không tìm thấy Orca...).

  python -X utf8 cong-cu/cap-nhat.py [--nguong 2] [--khong-day]
      Trích chuỗi mới/đổi/bỏ; chỉ dịch phần mới/đổi qua công cụ lô gui-lo-batch (Opus 5.5 medium, cùng lời dặn,
      bảng thuật ngữ, cache); ước tính trước, vượt --nguong USD (có cache) thì dừng và in số để xin duyệt;
      ghép, kiểm toàn gói, nạp lại gói (orca plugin dev reload), tăng version, commit, đẩy lên GitHub.
      Thoát 0: xong · 1: không có gì để làm · 2: lỗi · 3: ước tính vượt ngưỡng (chưa chi tiền) ·
      4: lô dịch chưa xong/bị loại (xem lo/dong-bo-<bản>/bo-qua.jsonl) · 5: kiểm gói không đạt (chưa ghi gói).
      Ngắt giữa chừng rồi chạy lại: tiếp tục thư mục lo/dong-bo-<bản> cũ, không dịch lại phần đã xong.

Tùy chọn cho thử nghiệm: --en <en.json> --phien-ban <x.y.z> (thay cho Orca đang cài), --src <mã nguồn Orca>,
--chi-chuan-bi (dừng sau khi tạo thư mục việc, không gọi API), --khong-ngu-canh (bỏ bước dò mã nguồn).
"""
import argparse, glob, json, os, re, shutil, struct, subprocess, sys
from pathlib import Path

G = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(G / 'cong-cu'))
from chung import lam_phang, doc_json  # noqa: E402

LO_PY = Path.home() / '.claude/skills/gui-lo-batch/scripts/lo.py'
PY = [sys.executable, '-X', 'utf8']


def orca_dang_cai():
    """(phiên bản, đường dẫn en.json) của Orca đang cài trên Windows."""
    goc = Path(os.path.expandvars(r'%LOCALAPPDATA%\Programs\orca\resources'))
    asar = goc / 'app.asar'
    with open(asar, 'rb') as f:
        h = f.read(16)
        co, n = struct.unpack('<I', h[4:8])[0], struct.unpack('<I', h[12:16])[0]
        hdr = json.loads(f.read(n))
        pk = hdr['files']['package.json']
        f.seek(8 + co + int(pk['offset']))
        ver = json.loads(f.read(pk['size']))['version']
    ds = glob.glob(str(goc / 'app.asar.unpacked/out/main/chunks/en-*.json'))
    if len(ds) != 1:
        raise RuntimeError(f'không tìm thấy đúng một en-*.json trong app.asar.unpacked ({len(ds)})')
    return ver, ds[0]


def so_sanh(moi, cu):
    them = [k for k in moi if k not in cu]
    doi = [k for k in moi if k in cu and moi[k] != cu[k]]
    bo = [k for k in cu if k not in moi]
    return them, doi, bo


def quyet_dinh(uoc, nguong):
    """True = được chạy. uoc là JSON của `lo.py uoc-tinh`; thiếu số thì coi như không được chạy."""
    v = uoc.get('du_kien_co_cache')
    if not isinstance(v, (int, float)):
        return False
    return v <= nguong


def chay(cmd, **kw):
    print('$', ' '.join(str(c) for c in cmd), flush=True)
    return subprocess.run([str(c) for c in cmd], **kw)


def lay_ma_nguon(ver):
    d = Path(os.environ['TEMP']) / f'orca-src-{ver}'
    if not (d / 'src').exists():
        if d.exists():
            shutil.rmtree(d)
        r = chay(['git', 'clone', '--depth', '1', '--branch', f'v{ver}', '--filter=blob:none', '--sparse',
                  'https://github.com/stablyai/orca.git', d])
        if r.returncode:
            raise RuntimeError('không clone được mã nguồn Orca')
        chay(['git', '-C', d, 'sparse-checkout', 'set', 'src'])
    return d


def cap_nhat_bao_ve(src):
    shutil.copy(src / 'src/shared/plugins/languages/protected-copy-keys.json', G / 'reference/protected-copy-keys.json')
    t = (src / 'src/shared/plugins/languages/plugin-translatable-chrome.ts').read_text(encoding='utf-8')
    i = t.index('new Set([')
    keys = re.findall(r"'([^']+)'", t[i:t.index('])', i)])
    a = (src / 'src/shared/plugins/artifacts/plugin-language-pack-artifact.ts').read_text(encoding='utf-8')
    root = re.search(r"PROTECTED_TRANSLATION_ROOT = '([^']+)'", a).group(1)
    mod = re.search(r"PROTECTED_TRANSLATION_MODULE = /([^/]+)/", a).group(1)
    (G / 'reference/translatable-plugin-chrome.json').write_text(json.dumps(
        {'_nguon': f'stablyai/orca {src.name}', 'root': root, 'module_re': mod, 'chrome': keys},
        ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    lic = src / 'LICENSE'
    if lic.exists():
        shutil.copy(lic, G / 'reference/ORCA-LICENSE')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--kiem', action='store_true')
    ap.add_argument('--nguong', type=float, default=2.0)
    ap.add_argument('--khong-day', action='store_true')
    ap.add_argument('--en'); ap.add_argument('--phien-ban'); ap.add_argument('--src')
    ap.add_argument('--chi-chuan-bi', action='store_true'); ap.add_argument('--khong-ngu-canh', action='store_true')
    a = ap.parse_args()
    try:
        ver, p_en = (a.phien_ban, a.en) if a.en else orca_dang_cai()
    except Exception as e:
        print('LOI: không đọc được Orca đang cài:', e); return 2
    ver_goi = (G / 'reference/phien-ban.txt').read_text(encoding='utf-8').strip()
    moi, cu = lam_phang(doc_json(p_en)), lam_phang(doc_json(G / 'reference/en.json'))
    them, doi, bo = so_sanh(moi, cu)
    print(f'Orca đang cài {ver} · gói đã dịch theo {ver_goi} · mới {len(them)} · đổi {len(doi)} · bỏ {len(bo)}')
    if a.kiem:
        return 0 if (them or doi or bo) else 1
    if not (them or doi or bo):
        print('Không có gì để cập nhật.'); return 1

    thu = G / 'lo' / f'dong-bo-{ver}'
    khoa = thu / 'khoa.txt'
    can_dich = them + doi
    src = Path(a.src) if a.src else (None if a.khong_ngu_canh else lay_ma_nguon(ver))
    if src:
        cap_nhat_bao_ve(src)
    if can_dich and not (thu / 'viec.jsonl').exists():
        thu.mkdir(parents=True, exist_ok=True)
        khoa.write_text(''.join(k + '\n' for k in can_dich), encoding='utf-8')
        nc = '-'
        if not a.khong_ngu_canh and src:
            nc = G / 'ngu-canh' / f'ngu-canh-{ver}.json'
            if chay(PY + [G / 'cong-cu/ngu_canh.py', src, nc]).returncode:
                return 2
        cmd = PY + [G / 'cong-cu/tao_viec.py', p_en, nc, thu, '--chi-khoa', khoa, '--tien-to', 'd']
        if src:
            cmd += ['--src', src]
        if chay(cmd).returncode:
            return 2
        for f in ('de-bai.json', 'luoc-do.json', 'kiem.py'):
            shutil.copy(G / 'lo/dich-vi' / f, thu / f)
        chay(PY + [G / 'cong-cu/dung_loi_dan.py', thu])
    if a.chi_chuan_bi:
        print('Đã chuẩn bị', thu); return 0

    if can_dich:
        if chay(PY + [LO_PY, 'kiem-de-bai', thu]).returncode:
            return 2
        r = chay(PY + [LO_PY, 'uoc-tinh', thu], capture_output=True, text=True, encoding='utf-8')
        print(r.stdout)
        if r.returncode:
            print(r.stderr); return 2
        uoc = json.loads(r.stdout.strip().splitlines()[0])
        if not quyet_dinh(uoc, a.nguong):
            print(f'DUNG_XIN_DUYET: ước tính {uoc.get("du_kien_co_cache")} USD có cache / {uoc.get("du_kien_khong_cache")} USD '
                  f'không cache / trần lý thuyết {uoc.get("tran_ly_thuyet")} USD, vượt ngưỡng {a.nguong} USD. Chưa chi tiền.')
            return 3
        r = chay(PY + [LO_PY, 'chay', thu, '--co-lo', '100'])
        if r.returncode:
            print('Lô chưa xong hoặc có việc bị loại; xem', thu / 'bo-qua.jsonl'); return 4

    # ghép vào bản tạm, kiểm, rồi mới thay gói thật
    vi_p = G / 'locales/vi-VN.json'; en_p = G / 'reference/en.json'
    sao_vi, sao_en = vi_p.read_bytes(), en_p.read_bytes()
    shutil.copy(p_en, en_p)
    cmd = PY + [G / 'cong-cu/ghep_goi.py', en_p] + ([thu, '--khoa', khoa] if can_dich else [])
    ok = chay(cmd).returncode == 0 and chay(PY + [G / 'cong-cu/kiem_goi.py', en_p, vi_p]).returncode == 0
    if not ok:
        vi_p.write_bytes(sao_vi); en_p.write_bytes(sao_en)
        print('Kiểm gói KHÔNG đạt; đã trả gói về như cũ.'); return 5
    (G / 'reference/phien-ban.txt').write_text(ver + '\n', encoding='utf-8')
    man = G / 'orca-plugin.json'; m = json.loads(man.read_text(encoding='utf-8'))
    x, y, z = (int(t) for t in m['version'].split('.'))
    m['version'] = f'{x}.{y}.{z + 1}'
    man.write_text(json.dumps(m, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    chay(['orca', 'plugin', 'dev', 'reload', G, '--json'], shell=True)
    chay(['git', '-C', G, 'add', '-A'])
    chay(['git', '-C', G, 'commit', '-q', '-m',
          f'Dịch bổ sung theo Orca {ver}: mới {len(them)}, đổi {len(doi)}, bỏ {len(bo)}\n\n'
          'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>'])
    if not a.khong_day:
        if chay(['git', '-C', G, 'push']).returncode:
            print('Đẩy lên GitHub thất bại; commit vẫn ở máy.'); return 2
    print(f'XONG: gói {m["version"]} theo Orca {ver}.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
