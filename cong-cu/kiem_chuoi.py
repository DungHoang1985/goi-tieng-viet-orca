"""Kiểm một cặp (tiếng Anh, tiếng Việt). Trả danh sách lỗi (chặn) và cảnh báo (không chặn)."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from chung import cac_bien, thu_tu_the
from bao_ve import bi_bao_ve

# từ cấm -> chỉ cấm khi câu gốc có thuật ngữ Anh tương ứng (None = luôn cấm)
CAM = {'tác nhân': 'agent', 'đặc vụ': 'agent', 'lời nhắc': 'prompt', 'kỹ năng': 'skill', 'cam kết': 'commit',
       'chi nhánh': 'branch', 'yêu cầu kéo': 'pull request', 'cây công trình': 'worktree',
       'không gian làm việc': 'workspace', 'tập tin': None, 'người mẫu': 'model', 'công nhân': 'worker',
       'hộp cát': 'sandbox', 'hái anh đào': 'cherry'}
GIU = ['worktree', 'workspace', 'agent', 'pull request', 'terminal', 'plugin']
TEN_PHIM = r'(?:Ctrl|Cmd|Shift|Alt|Option|Enter|Return|Esc|Escape|Backspace|Tab|Space)'
# Chỉ tính là phím khi: ký hiệu ⌘⇧⌥⌃↵, đứng cạnh dấu +, hoặc ngay sau press/hit/tap (Anh) — "Enter a URL" là động từ, không phải phím
PHIM_EN = re.compile(r'[⌘⇧⌥⌃↵]|' + TEN_PHIM + r'(?=\s*\+)|(?<=\+)\s*' + TEN_PHIM + r'\b|(?:(?<=press )|(?<=Press )|(?<=hit )|(?<=Hit )|(?<=tap )|(?<=Tap ))' + TEN_PHIM + r'\b')

TO_HOP = re.compile(r'(?:\b(?:Ctrl|Cmd|Shift|Alt|Option|Mod)|[⌘⇧⌥⌃])(?:\s*\+\s*(?:F\d{1,2}\b|' + TEN_PHIM + r'\b|[A-Za-z0-9](?![A-Za-z0-9])|[⌘⇧⌥⌃↵\[\]\\/.,;=`-]))+')

def phim(s):
    return sorted(x.strip() for x in PHIM_EN.findall(s))

# Khóa nối mệnh đề: Orca chỉ viết thường chữ đầu mệnh đề sau với en/es/fr/pt/ru/tr
# (LOWERCASE_CONTINUATION_LANGUAGES trong native-chat-tool-run-sentence.ts), tiếng Việt thì giữ chữ hoa
# ("Đã dùng 1 công cụ và Đã chạy 4 lệnh"). Không được nối bằng "và"/"," — dùng dấu "·".
KHOA_NOI_MENH_DE = {'components.native-chat.tool.runPair', 'components.native-chat.tool.runList',
                    'components.native-chat.tool.runListSeparator'}

# Luật nhất quán (rà giao diện 16/12/2026): tên mục/tính năng phải theo bảng thuật ngữ, không để tiếng Anh lẫn.
# Mỗi luật: (tên, điều kiện trên EN, mẫu sai trên VI). Không áp cho khóa Orca bảo vệ (gói không ghi đè được).
LUAT_NHAT_QUAN = [
    ('"Connectors" phải là "Kết nối"', re.compile(r'\bConnectors?\b'), re.compile(r'\bConnectors?\b')),
    ('"hosted review" phải là "PR/MR"', re.compile(r'(?i)hosted[- ]review'), re.compile(r'(?i)hosted[- ]review')),
    ('"Source Control" phải là "Quản lý mã nguồn"', re.compile(r'Source Control'), re.compile(r'Source Control|Quản lý mã nguồn AI')),
    ('"[Optional]/(optional)" phải là "không bắt buộc"', re.compile(r'(?i)[\[(]optional[\])]|^Optional\.'), re.compile(r'(?i)[\[(]tùy chọn[\])]|^Tùy chọn\.')),
    ('trang "Tasks" phải là "Công việc"', re.compile(r'\bTasks\b'), re.compile(r'(?<!^)(?<![.!?] )(?<!Công )(?<!công )\bViệc\b|Nguồn việc')),
    ('"Assignee" phải là "Giao cho"', re.compile(r'^Assignees?$'), re.compile(r'^(?!Giao cho$)')),
]

def kiem_cap(en, vi, khoa=''):
    loi, cb = [], []
    if not isinstance(vi, str) or not vi.strip():
        return ['trống'], cb
    if khoa in KHOA_NOI_MENH_DE and '·' not in vi:
        loi.append('khóa nối mệnh đề phải dùng "·" (Orca không viết thường mệnh đề sau cho tiếng Việt)')
    if not (khoa and bi_bao_ve(khoa)):
        for ten, m_en, m_vi in LUAT_NHAT_QUAN:
            if m_en.search(en) and m_vi.search(vi):
                loi.append(ten)
    bien_vi = cac_bien(vi)
    if khoa.endswith('_one') and '{{count}}' in bien_vi and '{{count}}' not in cac_bien(en):
        bien_vi.remove('{{count}}')  # dạng số ít tiếng Anh viết chữ "1"; tiếng Việt dùng {{count}} là đúng
    if cac_bien(en) != bien_vi:
        loi.append(f'biến/thẻ lệch: EN {cac_bien(en)} VI {cac_bien(vi)}')
    if en.count('\n') != vi.count('\n'):
        loi.append(f'số dòng lệch: EN {en.count(chr(10))} VI {vi.count(chr(10))}')
    for a, b in (('…', '…'), ('...', '...')):
        if en.rstrip().endswith(a) and not vi.rstrip().endswith(b):
            loi.append(f'mất "{a}" cuối chuỗi')
    if khoa not in KHOA_NOI_MENH_DE and (en[:1].isspace() != vi[:1].isspace() or en[-1:].isspace() != vi[-1:].isspace()):
        loi.append('khoảng trắng đầu/cuối lệch')
    if thu_tu_the(en) != thu_tu_the(vi) and sorted(thu_tu_the(en)) == sorted(thu_tu_the(vi)):
        loi.append('thứ tự thẻ lệch')
    for th in TO_HOP.findall(en):
        if vi.count(th) < en.count(th):
            loi.append(f'mất tổ hợp phím "{th}"')
    for k in set(phim(en)):
        if len(re.findall(r'(?<![A-Za-z])' + re.escape(k) + r'(?![A-Za-z])', vi)) < phim(en).count(k):
            loi.append(f'mất phím tắt "{k}"')
    tv = vi.lower()
    for w, goc in CAM.items():
        if goc is not None and not re.search(r'\b' + goc, en, re.I):
            continue
        if re.search(r'(?<!\w)' + re.escape(w) + r'(?!\w)', tv) and w not in en.lower():
            loi.append(f'từ cấm "{w}"')
    if re.search(r'(?<!\w)(hãy|vui lòng)(?!\w)', tv) and not re.search(r'\bplease\b', en, re.I):
        loi.append('"hãy"/"vui lòng" khi gốc không có "please"')
    if re.search(r'\b(thay thế|thay vào đó)\s*[.!]?\s*$', tv) and re.search(r'\binstead\b', en, re.I):
        loi.append('"thay thế/thay vào đó" ở cuối câu (instead)')
    if 'ghép đôi' in tv and re.search(r'\bpair', en, re.I):
        loi.append('"ghép đôi" (dùng "ghép nối")')
    if 'nhàn rỗi' in tv:
        loi.append('"nhàn rỗi" (dùng "rảnh")')
    for w in GIU:
        if re.search(r'\b' + w + r's?\b', en, re.I) and w not in tv:
            cb.append(f'thiếu thuật ngữ giữ nguyên "{w}"')
    if re.search(r'\bbạn\b', tv) and not re.search(r'\byou', en, re.I):
        cb.append('thêm "bạn" khi gốc không có "you"')
    if vi == en and len(re.findall(r'[A-Za-z]{3,}', en)) >= 3:
        cb.append('giữ nguyên tiếng Anh')
    return loi, cb
