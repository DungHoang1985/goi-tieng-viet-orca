"""Phép thử cap-nhat.py (không gọi API, không mạng): --kiem, so_sanh, ngưỡng tiền, chuẩn bị thư mục việc."""
import importlib.util, json, subprocess, sys, tempfile, shutil, copy
from pathlib import Path
G = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('cap_nhat', G / 'cong-cu/cap-nhat.py'); cn = importlib.util.module_from_spec(spec); spec.loader.exec_module(cn)
PY = [sys.executable, '-X', 'utf8', str(G / 'cong-cu/cap-nhat.py')]
hong = []
def ca(ten, dk):
    if not dk: hong.append(ten); print('TRUOT:', ten)
en = json.loads((G / 'reference/en.json').read_text(encoding='utf-8'))
with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    giong = t / 'giong.json'; shutil.copy(G / 'reference/en.json', giong)
    khac = copy.deepcopy(en); khac['queueBatch']['changed'] = 'The queue changed again.'; khac['queueBatch']['khoaMoiThu'] = 'Brand new {{x}}'
    del khac['queueBatch']['stopping']
    pk = t / 'khac.json'; pk.write_text(json.dumps(khac), encoding='utf-8')
    r = subprocess.run(PY + ['--kiem', '--en', str(giong), '--phien-ban', '9.9.9'], capture_output=True, text=True, encoding='utf-8')
    ca('--kiem bản giống phải thoát 1', r.returncode == 1)
    r = subprocess.run(PY + ['--kiem', '--en', str(pk), '--phien-ban', '9.9.9'], capture_output=True, text=True, encoding='utf-8')
    ca('--kiem bản khác phải thoát 0', r.returncode == 0)
    ca('--kiem in đúng số', 'mới 1 · đổi 1 · bỏ 1' in r.stdout)
    chi_bo = copy.deepcopy(en); del chi_bo['queueBatch']['stopping']; pb = t / 'bo.json'; pb.write_text(json.dumps(chi_bo), encoding='utf-8')
    r = subprocess.run(PY + ['--kiem', '--en', str(pb), '--phien-ban', '9.9.9'], capture_output=True, text=True, encoding='utf-8')
    ca('--kiem chỉ có chuỗi bị bỏ phải thoát 1', r.returncode == 1)
    r = subprocess.run(PY + ['--kiem', '--en', str(t / 'khong-co.json'), '--phien-ban', '9.9.9'], capture_output=True, text=True, encoding='utf-8')
    ca('--kiem tệp không có phải thoát 2 (không lẫn với 1)', r.returncode == 2)
    them, doi, bo = cn.so_sanh({'a': '1', 'b': '2', 'c': '3'}, {'a': '1', 'b': 'x', 'd': '4'})
    ca('so_sanh', (them, doi, bo) == (['c'], ['b'], ['d']))
    ca('ngưỡng: 1.5 <= 2 được chạy', cn.quyet_dinh({'du_kien_co_cache': 1.5}, 2))
    ca('ngưỡng: 2.5 > 2 phải dừng', not cn.quyet_dinh({'du_kien_co_cache': 2.5}, 2))
    ca('ngưỡng: thiếu số phải dừng', not cn.quyet_dinh({}, 2))
    ca('ngưỡng: số dạng chuỗi phải dừng', not cn.quyet_dinh({'du_kien_co_cache': '1'}, 2))
    # chuẩn bị thư mục việc với bản giả (không API, không dò mã nguồn)
    thu = G / 'lo/dong-bo-9.9.9'
    shutil.rmtree(thu, ignore_errors=True)
    try:
        r = subprocess.run(PY + ['--en', str(pk), '--phien-ban', '9.9.9', '--chi-chuan-bi', '--khong-ngu-canh'], capture_output=True, text=True, encoding='utf-8')
        ca('chuẩn bị thoát 0', r.returncode == 0)
        k = (thu / 'khoa.txt').read_text(encoding='utf-8').split()
        ca('khoa.txt đúng 2 khóa mới/đổi, không có khóa bỏ', sorted(k) == ['queueBatch.changed', 'queueBatch.khoaMoiThu'])
        v = [json.loads(l) for l in (thu / 'viec.jsonl').read_text(encoding='utf-8').splitlines()]
        ca('viec.jsonl có 1 việc chứa đủ 2 chuỗi', len(v) == 1 and 'The queue changed again.' in v[0]['noi_dung'] and 'Brand new' in v[0]['noi_dung'])
        ca('có lời dặn, lược đồ, kiem.py', all((thu / f).exists() for f in ('he-thong.md', 'luoc-do.json', 'kiem.py', 'de-bai.json')))
        r2 = subprocess.run(PY + ['--en', str(pk), '--phien-ban', '9.9.9', '--chi-chuan-bi', '--khong-ngu-canh'], capture_output=True, text=True, encoding='utf-8')
        ca('chạy lại không tạo lại việc (giữ mã việc)', r2.returncode == 0 and len((thu / 'viec.jsonl').read_text(encoding='utf-8').splitlines()) == 1)
    finally:
        shutil.rmtree(thu, ignore_errors=True)
    ca('gói thật không bị đụng', json.loads((G / 'reference/en.json').read_text(encoding='utf-8')) == en)
print(f'{15 - len(hong)}/15 DAT'); sys.exit(1 if hong else 0)
