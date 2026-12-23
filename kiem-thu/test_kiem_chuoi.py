"""Phép kiểm cho kiem_chuoi: ca đúng phải qua, ca cố ý sai phải trượt."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'cong-cu'))
from kiem_chuoi import kiem_cap

DUNG = [
    ('Left', 'Còn lại'),
    ('Delete {{count}} files', 'Xóa {{count}} tệp'),
    ('Open <b>{{name}}</b> in terminal', 'Mở <b>{{name}}</b> trong terminal'),
    ('Line one\nLine two', 'Dòng một\nDòng hai'),
    ('Press Ctrl+Enter to send', 'Nhấn Ctrl+Enter để gửi'),
    ('Loading...', 'Đang tải...'),
    ('Connected to {host}', 'Đã kết nối tới {host}'),
    ('Failed: %s', 'Thất bại: %s'),
    ('<actor/> commented', '<actor/> đã bình luận'),
    ('Enter a valid URL.', 'Nhập URL hợp lệ.'),                       # Enter là động từ
    ('Waiting on reminder', 'Đang chờ lời nhắc'),                     # reminder: "lời nhắc" hợp lệ
    ('Use Shift+Tab to go back', 'Dùng Shift+Tab để quay lại'),
    ('Please sign in again.', 'Vui lòng đăng nhập lại.'),
    ('Instead, save an API key.', 'Thay vào đó, lưu API key.'),
    ('Pair this Mac', 'Ghép nối máy Mac này'),
    ('Press Cmd+K to search', 'Nhấn Cmd+K để tìm'),
    ('Run `git status` first', 'Chạy `git status` trước'),
    ('Connect with ssh %h', 'Kết nối bằng ssh %h'),
    ('Show tabs in Table view', 'Hiện tab ở chế độ Bảng'),
    ('Ctrl+click to open', 'Ctrl+nhấp để mở'),
]
DUNG_KHOA = [('a.b', 'Add GitHub from a bot’s Connectors.', 'Thêm GitHub từ mục Kết nối của một bot.'),
             ('a.c', 'Open hosted review after creation', 'Mở PR/MR sau khi tạo'),
             ('a.d', 'Refresh Source Control.', 'Làm mới Quản lý mã nguồn.'),
             ('a.e', 'Agent [Optional]', 'Agent [Không bắt buộc]'),
             ('a.f', 'Show in Tasks', 'Hiện trong Công việc'),
             ('a.g', 'Assignee', 'Giao cho'),
             ('a.h', 'Optional arguments', 'Tham số tùy chọn'),
             ('auto.components.settings.PluginKhoaThu.add', 'Connectors', 'Connectors'),
             ('components.native-chat.tool.runPair', '{{value0}} and {{value1}}', '{{value0}} · {{value1}}'),
             ('x.notListed_one', '1 more workspace is not listed.', '{{count}} workspace nữa không được liệt kê.'),
             # đối chiếu 15/12/2026
             ('d.s1', 'The SSH server blocks browser traffic', 'Server SSH chặn lưu lượng trình duyệt'),
             ('d.s2', 'Server busy · retrying', 'Máy chủ bận · đang thử lại'),
             ('d.s3', 'Remote host', 'Máy chủ từ xa'),
             ('d.s4', 'Update the Orca server on {{host}}', 'Cập nhật server Orca trên {{host}}'),
             ('d.s5', 'WSL hosts', 'Máy chủ WSL'),
             ('d.t1', 'Task sources', 'Nguồn công việc'),
             ('d.t2', 'Every task you hand it.', 'Mọi việc bạn giao.'),
             ('d.t3', 'Task status sync failed', 'Đồng bộ trạng thái công việc thất bại'),
             ('d.p1', '{{sessions}} sessions searchable', 'Có thể tìm kiếm {{sessions}} phiên'),
             ('d.p2', 'src/auth/session.ts', 'src/auth/session.ts'),
             ('d.p3', 'Kimi received conflicting options: --continue, --session.', 'Kimi nhận tùy chọn xung đột: --continue, --session.'),
             ('d.e1', 'GitHub Copilot', 'GitHub Copilot'),
             ('d.e2', '/path/to/destination', '/path/to/destination'),
             ('d.e3', 'div.card:nth-of-type(1) > a.cta', 'div.card:nth-of-type(1) > a.cta'),
             ('x.search.k', 'popover', 'bảng nổi (popover)'),
             ('d.c1', 'Usage credits', 'Credit sử dụng'), ('x.search.c', 'credits', 'tín dụng'),
             # ca phản biện: không được bắt nhầm (sẽ làm hỏng lô dịch bổ sung)
             ('d.f1', 'Git for Windows', 'Git for Windows'), ('d.f2', 'Sign in with Google', 'Sign in with Google'),
             ('d.f3', 'The server returned an error', 'Máy chủ trả về lỗi'), ('d.f4', 'GitHub server unreachable', 'Không kết nối được máy chủ GitHub'),
             ('d.f5', 'Task completed. You can start the next one.', 'Công việc đã hoàn tất. Có thể bắt đầu việc tiếp theo.'),
             ('d.f6', 'Add a credit card', 'Thêm thẻ tín dụng'), ('d.f7', 'Copy <session-id>', 'Sao chép <session-id>')]
SAI_KHOA = [('a.b', 'Add GitHub from a bot’s Connectors.', 'Thêm GitHub từ mục Connectors của một bot.'),
            ('a.c', 'Open hosted review after creation', 'Mở hosted review sau khi tạo'),
            ('a.d', 'Refresh Source Control.', 'Làm mới Source Control.'),
            ('a.d2', 'Update Source Control AI settings.', 'Cập nhật cài đặt Quản lý mã nguồn AI.'),
            ('a.e', 'Agent [Optional]', 'Agent [Tùy chọn]'),
            ('a.f', 'Show in Tasks', 'Hiện trong Việc'),
            ('a.g', 'Assignee', 'Người được giao'),
            ('components.native-chat.tool.runPair', '{{value0}} and {{value1}}', '{{value0}} và {{value1}}'),
            ('components.native-chat.tool.runListSeparator', ', ', ', '),
            ('x.notListed_other', '{{count}} more', 'thêm nhiều'), ('x.a', 'One more', 'Thêm {{count}}'),
            # đối chiếu 15/12/2026: mỗi luật mới có ca cố ý sai
            ('d.s1', 'The SSH server blocks browser traffic', 'Máy chủ SSH chặn lưu lượng trình duyệt'),
            ('d.s2', 'Server busy · retrying', 'Server bận · đang thử lại'),
            ('d.s3', 'Couldn\'t reach the update server.', 'Không thể kết nối tới server cập nhật.'),
            ('d.s5', 'WSL hosts', 'Máy WSL'),
            ('d.t1', 'Task sources', 'Nguồn việc'),
            ('d.t2', 'Task', 'Việc'),
            ('d.t3', 'Linear task mode', 'Chế độ việc Linear'),
            ('d.p1', 'Close it in Terminal → Manage Sessions.', 'Đóng trong Terminal → Manage Sessions.'),
            ('d.e1', 'Commit & Force Push', 'Commit & Force Push'),
            ('d.e2', 'Email & API token', 'Email & API token'),
            ('d.t4', 'Tasks', 'Việc'), ('d.t5', 'Task', 'Tác vụ'),
            ('x.search.k', 'popover', 'popover'),
            ('d.c1', 'Usage credits', 'Tín dụng sử dụng'),
            ('x.searchKeywords.m', 'model context protocol', 'model context protocol')]
SAI = [
    ('Left', ''),                                           # trống
    ('Delete {{count}} files', 'Xóa {{số}} tệp'),            # đổi tên biến
    ('Delete {{count}} files', 'Xóa các tệp'),               # mất biến
    ('Open <b>{{name}}</b>', 'Mở {{name}}'),                 # mất thẻ
    ('Line one\nLine two', 'Dòng một dòng hai'),             # mất xuống dòng
    ('Press Ctrl+Enter to send', 'Nhấn Điều khiển+Enter'),   # mất phím
    ('Loading...', 'Đang tải'),                              # mất ...
    ('Connected to {host}', 'Đã kết nối tới máy'),           # mất {host}
    ('Failed: %s', 'Thất bại'),                              # mất %s
    ('Start agent', 'Khởi động tác nhân'),                   # từ cấm
    ('Commit changes', 'Cam kết thay đổi'),                  # từ cấm
    (' and more', 'và thêm'),                                # mất khoảng trắng đầu
    ('Press Enter to send', 'Nhấn để gửi'),                  # mất phím sau press
    ('Use Shift+Tab to go back', 'Dùng Shift để quay lại'),  # mất Tab trong tổ hợp
    ('Edit the prompt', 'Sửa lời nhắc'),                     # prompt -> lời nhắc bị cấm
    ('<question>', 'câu hỏi'),                               # mất thẻ giữ chỗ
    ('Add the file instead.', 'Hãy thêm tệp.'),              # "hãy" khi gốc không có please
    ('Save an API key instead.', 'Lưu API key thay thế.'),   # instead -> cuối câu
    ('Pair this Mac', 'Ghép đôi máy Mac này'),
    ('Idle', 'Nhàn rỗi'),
    ('Press Cmd+K to search', 'Nhấn Cmd+L để tìm'),          # đổi phím chữ trong tổ hợp
    ('Press Ctrl+1', 'Nhấn Ctrl+2'),
    ('Run `git status` first', 'Chạy `trạng thái git` trước'),  # dịch mã trong backtick
    ('Connect with ssh %h', 'Kết nối bằng ssh'),             # mất %h
    ('<b>Bold</b> text', '</b>Đậm<b> chữ'),                  # đảo thứ tự thẻ
    ('Use Shift+Tab', 'Dùng Shift+Tabs'),                     # "Tabs" không phải phím Tab
]
DUNG += [('Approve for me', 'Phê duyệt thay tôi'), ('Agents without Approve for me', 'Agent không có "Approve for me"'),
         ('If prompted, choose Allow.', 'Nếu được hỏi, chọn Allow.'), ('Use Add Project to enter a path.', 'Dùng Thêm dự án để nhập đường dẫn.'), ('api key', 'khóa API (api key)'), ('Get API key', 'Lấy API key')]
SAI += [('Agents without Approve for me', 'Agent không hỗ trợ Duyệt thay tôi'),
        ('{{agent}} won\'t use Full access as root.', '{{agent}} không dùng Toàn quyền khi chạy dưới root.'),
        ('If prompted, choose Allow.', 'Nếu được hỏi, chọn Cho phép.'), ('Work started. Use End all again to review.', 'Dùng Kết thúc tất cả lần nữa.'),
        ('Get API key', 'Lấy khóa API'),
        ('No subscription plan — API key billing', 'Không có gói đăng ký — tính phí theo khóa API')]
DUNG += [('Discard all', 'Bỏ tất cả'), ('This cancels the merge and can discard fixes.', 'Thao tác này hủy merge và có thể làm mất phần sửa.'),
         ("Don't forget to save.", 'Đừng quên lưu.'), ('Forget key', 'Xóa key'), ('Base branch', 'Nhánh cơ sở')]
SAI += [('Discard all', 'Hủy tất cả'), ('Dismiss destroys the VM.', 'Bỏ qua sẽ hủy VM.'), ('Forget key', 'Quên key'),
        ('Base branch', 'Nhánh gốc'), ('Effort', 'Mức nỗ lực'), ('Start dictation', 'Bắt đầu đọc chính tả'),
        ('Waiting on coordinator', 'Đang chờ điều phối viên'), ('Self-hosted', 'Tự lưu trữ'),
        ('Someone must review ("Hooks need review").', 'Cần người xem ("Hook cần xem xét").')]
DUNG += [('Approve plan', 'Phê duyệt kế hoạch'), ('Start agent', 'Khởi chạy agent'), ("Setup didn't run.", 'Thiết lập đã không chạy.'),
         ('Open Home Chat', 'Mở Trò chuyện chính'), ('Chat was rewound.', 'Đã quay về trong cuộc trò chuyện.'), ('No grace', 'Không có thời hạn chạy bù')]
SAI += [('Approve plan', 'Duyệt kế hoạch'), ('Start agent', 'Khởi động agent'), ("Setup didn't run.", 'Chưa chạy thiết lập.'),
        ('Open Home Chat', 'Mở trang chủ'), ('Orca resolves the selected host threads.', 'Orca resolve các luồng trên máy chủ.'),
        ('Choose Forget… to continue.', 'Chọn Gỡ… để tiếp tục.'), ('No grace', 'Không có thời gian chờ bù'),
        ('Chat was rewound.', 'Đã quay lại cuộc trò chuyện.')]
from kiem_chuoi import NHAN_KHOA_LUON, nhan_chi_bao_ve
cu = [n for n in NHAN_KHOA_LUON if n not in nhan_chi_bao_ve()]
if cu: print('CANH BAO nhãn không còn bị khóa, xem lại NHAN_KHOA_LUON:', cu)  # không đỏ: Orca đổi khi dịch bổ sung
hong = 0
for en, vi in DUNG:
    l, _ = kiem_cap(en, vi)
    if l: print('CA DUNG BI CHAN:', en, vi, l); hong += 1
for en, vi in SAI:
    l, _ = kiem_cap(en, vi)
    if not l: print('CA SAI LOT QUA:', en, repr(vi)); hong += 1
for k, en, vi in DUNG_KHOA:
    l, _ = kiem_cap(en, vi, k)
    if l: print('CA DUNG BI CHAN:', k, vi, l); hong += 1
for k, en, vi in SAI_KHOA:
    l, _ = kiem_cap(en, vi, k)
    if not l: print('CA SAI LOT QUA:', k, repr(vi)); hong += 1
tong = len(DUNG) + len(SAI) + len(DUNG_KHOA) + len(SAI_KHOA)
print(f'{tong-hong}/{tong} DAT'); sys.exit(1 if hong else 0)
