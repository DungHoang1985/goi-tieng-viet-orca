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
             ('auto.components.settings.PluginAddMenu.add', 'Connectors', 'Connectors'),
             ('components.native-chat.tool.runPair', '{{value0}} and {{value1}}', '{{value0}} · {{value1}}'),
             ('x.notListed_one', '1 more workspace is not listed.', '{{count}} workspace nữa không được liệt kê.')]
SAI_KHOA = [('a.b', 'Add GitHub from a bot’s Connectors.', 'Thêm GitHub từ mục Connectors của một bot.'),
            ('a.c', 'Open hosted review after creation', 'Mở hosted review sau khi tạo'),
            ('a.d', 'Refresh Source Control.', 'Làm mới Source Control.'),
            ('a.d2', 'Update Source Control AI settings.', 'Cập nhật cài đặt Quản lý mã nguồn AI.'),
            ('a.e', 'Agent [Optional]', 'Agent [Tùy chọn]'),
            ('a.f', 'Show in Tasks', 'Hiện trong Việc'),
            ('a.g', 'Assignee', 'Người được giao'),
            ('components.native-chat.tool.runPair', '{{value0}} and {{value1}}', '{{value0}} và {{value1}}'),
            ('components.native-chat.tool.runListSeparator', ', ', ', '),
            ('x.notListed_other', '{{count}} more', 'thêm nhiều'), ('x.a', 'One more', 'Thêm {{count}}')]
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
