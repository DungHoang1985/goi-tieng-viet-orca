"""Chế độ dịch bổ sung khi Orca ra bản mới.

  python -X utf8 cong-cu/cap-nhat.py --kiem
      So bản tiếng Anh của Orca đang cài với bản gói đã dịch (reference/en.json). Không gọi AI, không mạng, không tốn tiền.
      Thoát 0: có chuỗi mới/đổi (cần dịch) · 1: không có gì cần dịch (chỉ có chuỗi bị bỏ cũng là 1) · 2: lỗi.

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


def tai_dung_cu(can_dich, moi, bo_qua_thu):
    """Bản dịch đã trả tiền ở các lần đồng bộ dở trước (lo/dong-bo-*), còn đúng chữ Anh hiện tại -> dùng lại."""
    ra = {}
    for thu in sorted((G / 'lo').glob('dong-bo-*')):
        if thu == bo_qua_thu or not (thu / 'xong.jsonl').exists():
            continue
        en_cua = {}
        for f in (thu / 'nhom').glob('*.json'):
            for g in json.loads(f.read_text(encoding='utf-8')).values():
                en_cua[g['khoa']] = g['en']
        for d in (thu / 'xong.jsonl').read_text(encoding='utf-8').splitlines():
            if d.strip():
                for k, v in json.loads(d)['ket_qua'].items():
                    if k in can_dich and en_cua.get(k) == moi.get(k):
                        ra[k] = v
    return ra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--kiem', action='store_true')
    ap.add_argument('--nguong', type=float, default=2.0)
    ap.add_argument('--khong-day', action='store_true')
    ap.add_argument('--en'); ap.add_argument('--phien-ban'); ap.add_argument('--src')
    ap.add_argument('--chi-chuan-bi', action='store_true'); ap.add_argument('--khong-ngu-canh', action='store_true')
    a = ap.parse_args()
    ver, p_en = (a.phien_ban, a.en) if a.en else orca_dang_cai()
    ver_goi = (G / 'reference/phien-ban.txt').read_text(encoding='utf-8').strip()
    moi, cu = lam_phang(doc_json(p_en)), lam_phang(doc_json(G / 'reference/en.json'))
    them, doi, bo = so_sanh(moi, cu)
    print(f'Orca đang cài {ver} · gói đã dịch theo {ver_goi} · mới {len(them)} · đổi {len(doi)} · bỏ {len(bo)}')
    if a.kiem:
        if bo and not (them or doi):
            print('Chỉ có chuỗi bị bỏ: gói vẫn dùng được; chạy cập nhật tay khi tiện để dọn khóa thừa.')
        return 0 if (them or doi) else 1
    if not (them or doi or bo):
        print('Không có gì để cập nhật.'); return 1

    # Cây làm việc phải sạch (ngoài lo/dong-bo-*): commit tự động chỉ mang thay đổi của lần cập nhật này.
    ban = [l for l in subprocess.run(['git', '-C', str(G), 'status', '--porcelain'], capture_output=True, text=True,
                                     encoding='utf-8').stdout.splitlines() if l.strip() and 'lo/dong-bo-' not in l]
    if ban and not a.chi_chuan_bi:
        print('LOI: cây làm việc còn thay đổi chưa commit:', ban[:5]); return 2

    # Mọi tệp gói có thể bị đổi: chụp lại, chỉ giữ thay đổi khi cả quy trình đạt.
    GIU = ['locales/vi-VN.json', 'reference/en.json', 'reference/phien-ban.txt', 'reference/protected-copy-keys.json',
           'reference/translatable-plugin-chrome.json', 'reference/ORCA-LICENSE', 'tieng-viet/sua-tay.json', 'orca-plugin.json',
           'tieng-viet/cho-xem.json']
    chup = {f: (G / f).read_bytes() for f in GIU if (G / f).exists()}
    xong_het = False
    try:
        thu = G / 'lo' / f'dong-bo-{ver}'
        khoa = thu / 'khoa.txt'
        can_dich = them + doi
        tai_dung = tai_dung_cu(set(can_dich), moi, thu)
        if tai_dung:
            print(f'Dùng lại {len(tai_dung)} bản dịch đã trả tiền ở lần đồng bộ dở trước.')
        con = [k for k in can_dich if k not in tai_dung]
        # Bản sửa tay của khóa đổi chữ/bỏ đã lỗi thời: gỡ để bản dịch mới được dùng.
        sua = json.loads((G / 'tieng-viet/sua-tay.json').read_text(encoding='utf-8'))
        go = [k for k in doi + bo if k in sua]
        if go:
            print('Gỡ sửa tay lỗi thời (chữ Anh đã đổi/bỏ), xem lại sau nếu cần:', go)
            for k in go:
                del sua[k]
            (G / 'tieng-viet/sua-tay.json').write_text(json.dumps(sua, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        src = None
        if con:
            src = Path(a.src) if a.src else (None if a.khong_ngu_canh else lay_ma_nguon(ver))
        if src:
            cap_nhat_bao_ve(src)
        thu.mkdir(parents=True, exist_ok=True)
        (thu / 'tai-dung.json').write_text(json.dumps(tai_dung, ensure_ascii=False, indent=1), encoding='utf-8')
        khoa.write_text(''.join(k + '\n' for k in can_dich), encoding='utf-8')
        CAN = ('de-bai.json', 'luoc-do.json', 'kiem.py', 'he-thong.md', 'viec.jsonl')
        if con and not all((thu / f).exists() for f in CAN):
            for f in ('de-bai.json', 'luoc-do.json', 'kiem.py'):
                shutil.copy(G / 'lo/dich-vi' / f, thu / f)
            if chay(PY + [G / 'cong-cu/dung_loi_dan.py', thu]).returncode:
                return 2
            (thu / 'khoa-can-dich.txt').write_text(''.join(k + '\n' for k in con), encoding='utf-8')
            nc = '-'
            if not a.khong_ngu_canh and src:
                nc = G / 'ngu-canh' / f'ngu-canh-{ver}.json'
                if chay(PY + [G / 'cong-cu/ngu_canh.py', src, nc]).returncode:
                    return 2
            cmd = PY + [G / 'cong-cu/tao_viec.py', p_en, nc, thu, '--chi-khoa', thu / 'khoa-can-dich.txt', '--tien-to', 'd']
            if src:
                cmd += ['--src', src]
            if chay(cmd).returncode:  # viec.jsonl được ghi sau cùng: thiếu nó thì lần sau chuẩn bị lại
                return 2
        if a.chi_chuan_bi:
            print('Đã chuẩn bị', thu); return 0

        if con:
            if chay(PY + [LO_PY, 'kiem-de-bai', thu]).returncode:
                return 2
            if not (thu / 'xong.jsonl').exists():  # lần đầu: phải qua ngưỡng; chạy lại thì trần cộng dồn đã chặn
                r = chay(PY + [LO_PY, 'uoc-tinh', thu], capture_output=True, text=True, encoding='utf-8')
                print(r.stdout)
                if r.returncode:
                    print(r.stderr); return 2
                uoc = json.loads(r.stdout.strip().splitlines()[0])
                if not quyet_dinh(uoc, a.nguong):
                    print(f'DUNG_XIN_DUYET: ước tính {uoc.get("du_kien_co_cache")} USD có cache / {uoc.get("du_kien_khong_cache")} USD '
                          f'không cache / trần lý thuyết {uoc.get("tran_ly_thuyet")} USD, vượt ngưỡng {a.nguong} USD. Chưa chi tiền.')
                    return 3
            # --tran: tổng chi cộng dồn của việc này không vượt ngưỡng đã duyệt (công cụ dừng trước lô sẽ vượt)
            r = chay(PY + [LO_PY, 'chay', thu, '--co-lo', '20', '--tran', str(a.nguong)])
            if r.returncode:
                print('Lô chưa xong, chạm trần hoặc có việc bị loại; xem', thu / 'bo-qua.jsonl'); return 4

        vi_p = G / 'locales/vi-VN.json'
        cmd = PY + [G / 'cong-cu/ghep_goi.py', p_en, thu, '--khoa', khoa]
        if chay(cmd).returncode or chay(PY + [G / 'cong-cu/kiem_goi.py', p_en, vi_p]).returncode:
            print('Ghép hoặc kiểm gói KHÔNG đạt; trả gói về như cũ.'); return 5
        shutil.copy(p_en, G / 'reference/en.json')
        (G / 'reference/phien-ban.txt').write_text(ver + '\n', encoding='utf-8')
        man = G / 'orca-plugin.json'; m = json.loads(man.read_text(encoding='utf-8'))
        x, y, z = (int(t) for t in m['version'].split('.'))
        m['version'] = f'{x}.{y}.{z + 1}'
        man.write_text(json.dumps(m, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        if chay(['git', '-C', G, 'add', '--'] + GIU + [f'lo/dong-bo-{ver}']).returncode or chay(
                ['git', '-C', G, 'commit', '-q', '-m',
                 f'Dịch bổ sung theo Orca {ver}: mới {len(them)}, đổi {len(doi)}, bỏ {len(bo)}\n\n'
                 'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>']).returncode:
            print('LOI: commit thất bại; trả gói về như cũ.'); chay(['git', '-C', G, 'reset', '-q']); return 2
        xong_het = True
        if chay(['orca', 'plugin', 'dev', 'reload', G, '--json'], shell=True).returncode:
            print('CANH BAO: nạp lại gói thất bại (gói đã commit); chạy tay: orca plugin dev reload .')
        if not a.khong_day and chay(['git', '-C', G, 'push']).returncode:
            print('LOI: đẩy lên GitHub thất bại; commit vẫn ở máy, chạy tay: git push'); return 2
        print(f'XONG: gói {m["version"]} theo Orca {ver}.')
        return 0
    finally:
        if not xong_het:
            for f, b in chup.items():
                (G / f).write_bytes(b)


def chay_an_toan():
    try:
        return main()
    except Exception as e:  # mọi lỗi lạ là mã 2, không bao giờ lẫn với 1 = "không có gì"
        import traceback; traceback.print_exc()
        print('LOI:', e); return 2


if __name__ == '__main__':
    sys.exit(chay_an_toan())
