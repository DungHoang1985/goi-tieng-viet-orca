"""Kiểm một cặp (tiếng Anh, tiếng Việt). Trả danh sách lỗi (chặn) và cảnh báo (không chặn)."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from chung import cac_bien, thu_tu_the, lam_phang, doc_json, GOC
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

# Đối chiếu 15/12/2026 (Thủy Còi giao 6 nhóm). Thêm vào LUAT_NHAT_QUAN:
LUAT_NHAT_QUAN += [
    # Nhóm 2: task của Orca/Linear (trang Tasks, Task sources, task status/view/mode, linked task) là "công việc".
    ('"task" (trang/nguồn/trạng thái) phải là "công việc"',
     re.compile(r'(?i)^\s*tasks?\s*$|\btask[- ](?:sources?|status|views?|mode)\b|\blinked tasks?\b|\bLinear tasks?\b|\bfrom tasks\b'),
     re.compile(r'(?<![Cc]ông )(?<![Ll]àm )\b[Vv]iệc\b|[Tt]ác vụ')),
    # Nhóm 1: "WSL host" = "máy chủ WSL".
    ('"WSL host" phải là "máy chủ WSL"', re.compile(r'WSL hosts?\b'), re.compile(r'(?i)\bmáy WSL')),
    # Soát Muse 22/12/2026: các lỗi lệch thuật ngữ đã gặp lại sau nhiều đợt dịch bổ sung.
    # Chuỗi chỉ gồm "api key" là từ khóa tìm kiếm, được viết "khóa API (api key)".
    ('"API key" giữ nguyên, không dịch "khóa API"',
     re.compile(r'(?i)^(?!\s*api keys?\s*$).*\bAPI[ -]keys?\b', re.S), re.compile(r'(?i)khóa API')),
]

# Soát hai bản dịch 23/12/2026 (bản 0.3.7): chặn các cách dịch đã sửa quay lại khi dịch bổ sung.
LUAT_NHAT_QUAN += [
    ('nút/câu "Discard" là "Bỏ", không dùng "Hủy" (trùng Cancel)', re.compile(r'^Discard\b'), re.compile(r'^Hủy')),
    ('"destroy" (VM) là "xóa", không "hủy"', re.compile(r'(?i)\bdestroy'), re.compile(r'(?i)\bhủy')),
    ('"forget" là "xóa"/"gỡ", không "quên"', re.compile(r"(?i)^(?!.*(?:don[’']t|never) forget).*\bforg(?:et|ot)", re.S), re.compile(r'(?i)\bquên\b')),
    ('"base branch/ref" là "nhánh/ref cơ sở"', re.compile(r'(?i)\bbase (?:branch|ref)'), re.compile(r'(?i)(?:nhánh|ref) gốc')),
    ('"effort" (model) là "mức độ suy luận"', re.compile(r'(?i)\beffort\b'), re.compile(r'(?i)nỗ lực')),
    ('"dictation" là "nhập bằng giọng nói"', re.compile(r'(?i)\bdictat'), re.compile(r'(?i)chính tả')),
    ('"coordinator" là "agent điều phối"', re.compile(r'(?i)\bcoordinator'), re.compile(r'(?i)điều phối viên')),
    # Chữ trên màn hình terminal của Codex (không phải chuỗi của Orca) nên người dùng chỉ thấy tiếng Anh.
    ('"Hooks need review" giữ nguyên tiếng Anh', re.compile(r'Hooks need review'), re.compile(r'^(?!.*Hooks need review)', re.S)),
    ('"self-hosted" là "tự vận hành"', re.compile(r'(?i)self[- ]hosted'), re.compile(r'(?i)tự lưu trữ')),
]

# Soát Muse lần 3 (23/12/2026): một khái niệm một cách gọi. Áp cả khóa Orca bảo vệ để cả gói thống nhất.
LUAT_CA_GOI = [
    ('"approve" là "phê duyệt", không "duyệt" trơn', re.compile(r'(?i)\b(?:auto-?)?approv'), re.compile(r'(?<![Pp]hê )(?<![Tt]rình )\b[Dd]uyệt\b')),
    ('"start/launch an agent" là "khởi chạy agent"', re.compile(r'(?i)\b(?:start|launch)\w* (?:(?:an?|the|new|another) )*agents?\b'), re.compile(r'(?i)(?:khởi động|bắt đầu)(?: một| được)? agent\b')),
    ('"didn\'t run" là "đã không chạy", không "chưa chạy"', re.compile(r"(?i)\b(?:didn[’']t|did not) run\b"), re.compile(r'(?i)chưa chạy')),
    ('"Home Chat" là "Trò chuyện chính"', re.compile(r'\bHome Chats?\b'), re.compile(r'^(?!.*Trò chuyện chính)', re.S)),
    ('"host thread" là cuộc thảo luận trên GitHub/GitLab, không "trên máy chủ"', re.compile(r'(?i)host threads?\b|thread on the host'), re.compile(r'(?i)trên máy chủ')),
    ('"Forget…" server ghép nối là "Bỏ liên kết…"', re.compile(r'Forget…'), re.compile(r'^(?!.*Bỏ liên kết…)', re.S)),
    ('"grace" (chạy bù) là "thời hạn chạy bù"', re.compile(r'(?i)missed-run grace|\bgrace period\b|^No grace$'), re.compile(r'(?i)ân hạn|chờ bù')),
    ('"rewound" là "quay về"', re.compile(r'(?i)\brewound\b'), re.compile(r'(?i)quay lại')),
]

# Nhóm 1: server chung (của dịch vụ ngoài) = "máy chủ"; còn lại (server Orca, MCP, SSH, Discord, language server) giữ "server".
SERVER_CHUNG = re.compile(r"(?i)\bserver errors?\b|\bservers? busy\b|provider[’']s servers?|\blocal servers\b|\bthe update server\b")

def kiem_server(en, vi):
    tv = vi.lower()
    if SERVER_CHUNG.search(en):
        return ['"server" chung (lỗi máy chủ, máy chủ cập nhật, máy chủ của nhà cung cấp) phải là "máy chủ"'] if 'máy chủ' not in tv else []
    # Chỉ chặn khi chắc là server của Orca/MCP/SSH/Discord; server khác (dịch vụ ngoài) để người dịch tự chọn.
    if re.search(r"(?i)\b(?:Orca(?:[’']s)?|MCP|SSH|sshd|Discord|paired|remote|this|that|its) servers?\b|^\s*servers?\s*$|\bmy server\b|another server", en) \
            and not re.search(r'(?i)\bhost', en) and 'máy chủ' in tv:
        return ['server Orca/MCP/SSH phải giữ "server", "máy chủ" chỉ cho host (thuat-ngu.md §4)']
    return []

# Nhóm 3: chữ "session(s)" phải dịch "phiên"; bỏ qua biến, mã, đường dẫn, tên tệp, cờ dòng lệnh.
def _bo_ma(s):
    s = re.sub(r'\{\{[^}]*\}\}|\{[^}]*\}|`[^`]*`|<[^>]*>|(?<![\w-])--?[\w-]+|\S*[/\\]\S*|\S+\.\w{1,5}\b|\w*_\w*', ' ', s)
    return s

def kiem_session(en, vi):
    if re.search(r'(?i)\bsessions?\b', _bo_ma(en)) and re.search(r'(?i)\bsessions?\b', _bo_ma(vi)):
        return ['"session" phải là "phiên"']
    return []

# Nhóm 4: chuỗi giống hệt tiếng Anh mà là câu chữ.
# (a) "A & B" giữa hai chữ: lỗi chặn. Có từ nối tiếng Anh (and/the/for…): chỉ cảnh báo, vì tên riêng như
#     "Git for Windows" được giữ nguyên hợp lệ và không được làm hỏng lô dịch bổ sung (cap-nhat.py).
CAU_ANH = re.compile(r'[A-Za-z] & [A-Za-z]')
CAU_ANH_NHE = re.compile(r'(?i)\b(?:and|or|the|to|of|with|in|on|is|are|not|your|this|from|by|at)\b')
# (b) từ khóa tìm kiếm là từ thường có nghĩa tiếng Việt: phải dịch (Orca vẫn giữ từ khóa Anh qua translateSearchKeyword).
TU_KHOA_PHAI_DICH = {
    'model context protocol': 'giao thức ngữ cảnh model', 'access token': 'token truy cập', 'api key': 'khóa API',
    'browser use': 'điều khiển trình duyệt', 'computer use': 'điều khiển máy tính', 'cache': 'bộ nhớ đệm',
    'camera': 'máy ảnh', 'client': 'máy khách', 'console': 'bảng điều khiển', 'control': 'điều khiển',
    'emulator attach': 'gắn trình giả lập', 'emulator tap': 'chạm trên trình giả lập', 'emulator type': 'gõ trên trình giả lập',
    'focus': 'tiêu điểm', 'hostname': 'tên máy chủ', 'minimap': 'bản đồ thu nhỏ', 'overlay': 'lớp phủ',
    'popover': 'bảng nổi', 'recipe': 'công thức', 'scrollback': 'lịch sử cuộn', 'setup': 'thiết lập',
    'simulator': 'trình giả lập', 'telemetry': 'dữ liệu đo từ xa', 'toast': 'thông báo nổi', 'tunnel': 'đường hầm',
    'web client': 'ứng dụng web', 'wrapper': 'trình bao bọc', 'workflow': 'quy trình', 'yen': 'yên',
    'auto': 'tự động', 'schema': 'lược đồ', 'symlink': 'liên kết tượng trưng', 'ui': 'giao diện',
    'i18n': 'đa ngôn ngữ',
}

def kiem_giu_tieng_anh(en, vi, khoa):
    if vi != en:
        return []
    if CAU_ANH.search(en) and not re.search(r'[{};/<>]|\$\w|\bgh |--|\w\.\w', en):
        return ['câu tiếng Anh chưa dịch']
    if re.search(r'(?i)search|keyword', khoa) and en in TU_KHOA_PHAI_DICH:
        return [f'từ khóa tìm kiếm chưa dịch (gợi ý: "{TU_KHOA_PHAI_DICH[en]} ({en})")']
    return []

def canh_bao_tieng_anh(en, vi):
    if vi == en and CAU_ANH_NHE.search(en) and not re.search(r'[{};/<>]|\$\w|\bgh |--|\w\.\w', en):
        return ['có thể là câu tiếng Anh chưa dịch (tên riêng thì bỏ qua)']
    return []

# Nhãn Orca khóa (nằm ở khóa bảo vệ nên màn hình luôn hiện tiếng Anh): câu nhắc tới nhãn phải giữ nguyên tên.
# (a) các tên được nhắc không kèm động từ; (b) tự dò: "Choose/Click/Use… <nhãn chỉ có ở khóa bảo vệ>".
NHAN_KHOA_LUON = ('Approve for me', 'Full access', 'Edit details', 'Update in Slack')
_NHAN_TU_DO = None

def nhan_chi_bao_ve():
    """Chữ Anh ngắn kiểu nhãn chỉ xuất hiện ở khóa bảo vệ (không có khóa nào gói dịch được)."""
    global _NHAN_TU_DO
    if _NHAN_TU_DO is None:
        en = lam_phang(doc_json(GOC / 'reference/en.json'))
        mau = re.compile(r"[A-Z][A-Za-z’'-]*(?: [A-Za-z0-9’'-]+){0,4}")
        tu_do = {e for k, e in en.items() if not bi_bao_ve(k)}
        _NHAN_TU_DO = {e for k, e in en.items() if bi_bao_ve(k) and mau.fullmatch(e)} - tu_do
    return _NHAN_TU_DO

def kiem_nhan_khoa(en, vi):
    nhan = {n for n in NHAN_KHOA_LUON if re.search(r'(?<![\w-])' + re.escape(n) + r'(?![\w-])', en)}
    for m in re.finditer(r"(?:[Cc]hoose|[Cc]lick|[Uu]se|[Ss]elect|[Pp]ress|[Tt]ap|[Pp]ick) (?=[A-Z])", en):
        con = en[m.end():]
        for n in nhan_chi_bao_ve():
            if con.startswith(n) and not re.match(r'[\w-]| [A-Z]', con[len(n):]):
                nhan.add(n)
    return [f'nhãn bị Orca khóa phải giữ nguyên tiếng Anh: "{n}"' for n in sorted(nhan) if en != n and n not in vi]

def kiem_cap(en, vi, khoa=''):
    loi, cb = [], []
    if not isinstance(vi, str) or not vi.strip():
        return ['trống'], cb
    if khoa in KHOA_NOI_MENH_DE and '·' not in vi:
        loi.append('khóa nối mệnh đề phải dùng "·" (Orca không viết thường mệnh đề sau cho tiếng Việt)')
    loi += [ten for ten, m_en, m_vi in LUAT_CA_GOI if m_en.search(en) and m_vi.search(vi)]
    if not (khoa and bi_bao_ve(khoa)):
        for ten, m_en, m_vi in LUAT_NHAT_QUAN:
            if m_en.search(en) and m_vi.search(vi):
                loi.append(ten)
        loi += kiem_server(en, vi) + kiem_session(en, vi) + kiem_giu_tieng_anh(en, vi, khoa) + kiem_nhan_khoa(en, vi)
        if re.search(r'(?i)\bcredits?\b(?! cards?)', en) and 'tín dụng' in vi.lower() and not re.search(r'(?i)search|keyword', khoa):
            loi.append('"credit" giữ nguyên, không dịch "tín dụng" (trừ từ khóa tìm kiếm)')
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
    cb += canh_bao_tieng_anh(en, vi)
    if vi == en and len(re.findall(r'[A-Za-z]{3,}', en)) >= 3:
        cb.append('giữ nguyên tiếng Anh')
    return loi, cb
