# Bảng thuật ngữ và văn phong — gói "Tiếng Việt (chuẩn)" cho Orca

Duyệt 15/12/2026 (điều phối Thủy Côi, theo quyền anh Dũng giao), có sửa: theme = chủ đề, appearance = giao diện. Bảng này được đưa nguyên văn vào lời dặn của mọi việc dịch.

## 1. Văn phong

1. Viết như chữ trên giao diện phần mềm: ngắn, rõ, dùng động từ trực tiếp. Nút và mục menu là cụm động từ ngắn: "Lưu", "Mở thư mục", "Xóa worktree".
2. Không thêm chủ ngữ "bạn" khi câu gốc không cần. "Sign in to continue" → "Đăng nhập để tiếp tục", không viết "Bạn hãy đăng nhập để tiếp tục". Chỉ dùng "bạn" khi câu không có nó thì sai nghĩa hoặc cụt ("You are offline" → "Bạn đang ngoại tuyến" được; "Đang ngoại tuyến" cũng được, ưu tiên bản ngắn).
3. Không dùng "hãy", "vui lòng", "xin" trừ khi câu gốc có "please" (máy kiểm chặn). Mệnh lệnh viết thẳng: "Thêm tệp thủ công.", không "Hãy thêm tệp...".
10. "instead": đưa "Thay vào đó," lên đầu câu hoặc bỏ hẳn nếu câu vẫn rõ; không để "thay thế." / "thay vào đó." ở cuối câu (máy kiểm chặn).
4. Không dịch từng chữ. Dịch theo việc chuỗi làm trên màn hình (đọc tên khóa và đoạn mã đi kèm). Ví dụ: `AccountSwitchList.left` = phần trăm hạn mức **còn lại** → "Còn lại", không phải "Trái".
5. Viết hoa: chỉ viết hoa chữ đầu câu/nhãn và tên riêng. Tiêu đề kiểu Anh "Open Recent Project" → "Mở dự án gần đây".
6. Dấu câu theo bản gốc: gốc có dấu chấm thì giữ, gốc không có thì không thêm. Dấu ba chấm "..." hoặc "…" giữ đúng ký tự gốc.
7. Chính tả: dấu thanh đặt kiểu mới ("hóa", "thủy", "khỏe"), thống nhất "tệp" (không "tập tin"), "thư mục", "cài đặt".
8. Số nhiều: tiếng Việt không chia số nhiều. Khóa `_one` và `_other` đều dịch thành câu đúng với mọi số đếm; `_other` là bản Orca dùng cho tiếng Việt nên phải đúng cả khi `{{count}}` = 1.
9. Câu ghép từ nhiều mảnh ({{name}}, {{count}}...): đặt biến vào vị trí tự nhiên trong câu tiếng Việt, được đổi thứ tự.

## 2. Phải giữ nguyên tuyệt đối (máy kiểm từng chuỗi)

- Biến `{{...}}`, `{x}`, `%s`, `%d`, `$t(...)`: giữ đủ, đúng chính tả, không dịch tên biến.
- Thẻ `<b>…</b>`, `<code>…</code>`, `<actor/>`... : giữ đủ số lượng và tên thẻ; dịch chữ bên trong thẻ (trừ `<code>`).
- Ký tự xuống dòng, phím tắt (`Ctrl`, `Shift`, `Alt`, `Cmd`, `Enter`, `Esc`, `Tab`, `⌘`, `⇧`), tên lệnh, đường dẫn, tên tệp, mã lệnh, URL, biến môi trường, cờ dòng lệnh (`--force`).
- Tên riêng sản phẩm/dịch vụ: Orca, GitHub, GitLab, Linear, Jira, Slack, Claude, Claude Code, Codex, Gemini, OpenCode, Cursor, VS Code, WSL, SSH, Docker, macOS, Windows, Linux...
- Không để trống. Chuỗi chỉ gồm tên riêng/biến thì chép nguyên.

## 3. Giữ tiếng Anh (thuật ngữ lập trình người dùng Orca quen dùng)

| Tiếng Anh | Cách viết | Ghi chú |
|---|---|---|
| agent, subagent | agent, subagent | "3 agent" (không thêm s) |
| worktree | worktree | |
| workspace | workspace | khái niệm riêng của Orca (một worktree + phiên làm việc); không dịch "không gian làm việc" |
| repository / repo | repo | "kho mã" chỉ dùng nếu câu cần trang trọng; mặc định "repo" |
| branch | nhánh | dịch, đã quen |
| commit (danh từ, động từ) | commit | "Commit thay đổi", "3 commit" |
| pull request, PR | pull request, PR | |
| merge request, MR | merge request, MR | |
| merge, rebase, cherry-pick, push, pull, fetch, stash, checkout, clone, fork | giữ nguyên khi là lệnh Git | "Push lên remote", "Đã merge" |
| stage / unstage (Git) | stage / bỏ stage | |
| diff | diff | |
| remote (Git) | remote | |
| terminal | terminal | "Mở terminal", "phiên terminal" |
| shell | shell | |
| prompt (lời gửi cho agent) | prompt | "permission prompt" = "hộp hỏi quyền", "prompted" = "được hỏi" |
| skill, hook, webhook, plugin, MCP server | giữ nguyên | |
| model (AI) | model | |
| token | token | |
| runtime, daemon, sandbox, worker, endpoint, payload, artifact, snapshot | giữ nguyên | |
| issue (GitHub/Jira) | issue | |
| tab | tab | |
| SSH, WSL, VM, CLI, API, URL, JSON, YAML | giữ nguyên | |
| bot | bot | |
| emulator | trình giả lập | ngoại lệ: dịch |

## 4. Dịch sang tiếng Việt

| Tiếng Anh | Tiếng Việt |
|---|---|
| project | dự án |
| settings / preferences | cài đặt |
| account | tài khoản |
| sign in / sign out | đăng nhập / đăng xuất |
| usage | mức dùng |
| quota, limit (hạn mức dùng của tài khoản/gói) | hạn mức |
| limit (giới hạn kỹ thuật: số cột, kích thước, số ký tự) | giới hạn |
| left (hạn mức) / used | còn lại / đã dùng |
| reset (hạn mức) | đặt lại / làm mới (theo ngữ cảnh: "Làm mới lúc 14:00") |
| session | phiên (cả trong tên mục: "Manage Sessions" = "Quản lý phiên"); chỉ giữ "session" trong biến, đường dẫn, cờ lệnh. Máy kiểm: `kiem_session` |
| pair / re-pair (ghép thiết bị, máy) | ghép nối / ghép nối lại (không dùng "ghép đôi") |
| checks (CI/PR checks, danh từ) | check ("3 check", "Check PR: Đạt"); "kiểm tra" chỉ dùng cho động từ |
| idle (agent, phiên) | rảnh / đang rảnh (không "nhàn rỗi"); "không hoạt động" chỉ cho workspace lâu không dùng |
| usage limited / budget limited | chạm hạn mức |
| conversation / chat | cuộc trò chuyện / trò chuyện |
| thread | luồng |
| pane | ô (vùng chia trong cửa sổ) |
| panel | bảng |
| sidebar | thanh bên |
| status bar | thanh trạng thái |
| tooltip | chú thích |
| dialog | hộp thoại |
| command palette | bảng lệnh |
| shortcut / keybinding | phím tắt |
| review (code) | review / xem xét: "Review" khi là tính năng review mã; "xem xét" trong câu thường |
| comment | bình luận |
| approve / approval | phê duyệt |
| permission | quyền |
| automation | tự động hóa |
| task | công việc: trang/nút Tasks, Task sources (Nguồn công việc), task status/view/mode, linked task, task của Linear/GitHub đều là "công việc" (máy kiểm chặn "Việc"). "việc" đứng riêng chỉ khi là từ thường ("việc cần làm", "giao việc cho bot", "việc xóa"). Chốt 15/12/2026 |
| board | bảng |
| label | nhãn |
| status | trạng thái |
| preview | xem trước |
| notification | thông báo |
| provider | nhà cung cấp |
| integration | tích hợp |
| host | máy chủ (remote host, SSH host, "WSL host" = "máy chủ WSL", hostname = tên máy chủ) / máy (local host) theo ngữ cảnh |
| server (Orca server, tiến trình Orca chạy trên máy khác) | server Orca (bổ sung khi dịch thử, Thủy Còi duyệt 15/12) |
| server (MCP server, SSH server/sshd, Discord server, language server, dev server, "remote server", "Update server") | giữ "server" ("Server SSH", "Thêm server khác", "Cập nhật server"). Chốt 15/12/2026 |
| server chung của dịch vụ ngoài: server error, Server busy, update server, provider's servers, local (model) servers | "máy chủ" ("lỗi máy chủ", "Máy chủ bận", "máy chủ cập nhật"). Máy kiểm: `kiem_chuoi.kiem_server` |
| profile (hồ sơ trình duyệt, hồ sơ người dùng) | hồ sơ (bổ sung khi dịch thử, Thủy Còi duyệt 15/12) |
| local / remote (không phải Git remote) | cục bộ / từ xa |
| file / folder / directory | tệp / thư mục / thư mục |
| path | đường dẫn |
| editor | trình soạn thảo |
| browser | trình duyệt |
| search / find / replace | tìm kiếm / tìm / thay thế |
| filter | lọc |
| sync | đồng bộ |
| update / upgrade | cập nhật / nâng cấp |
| install / uninstall | cài đặt / gỡ cài đặt |
| enable / disable | bật / tắt |
| open / close | mở / đóng |
| run / stop / restart | chạy / dừng / khởi động lại |
| retry | thử lại |
| cancel | hủy |
| discard | bỏ ("Bỏ thay đổi"); không dùng "hủy" vì trùng nút Cancel |
| clear | xóa (khi xóa nội dung), "bỏ chọn" (khi bỏ lọc/chọn) |
| delete / remove | xóa / gỡ (gỡ khỏi danh sách, không xóa dữ liệu) |
| archive | lưu trữ |
| pin / unpin | ghim / bỏ ghim |
| copy / paste | sao chép / dán |
| back / forward | quay lại / tiến tới |
| loading... | đang tải... |
| error / warning | lỗi / cảnh báo |
| failed to X | không thể X / X thất bại |
| onboarding | làm quen (màn hình hướng dẫn ban đầu) |
| vault (AI vault) | kho |
| dashboard | bảng tổng quan |
| theme | chủ đề ("Chủ đề màu", "Chủ đề terminal") |
| appearance | giao diện (mục cài đặt Appearance = "Giao diện") |
| language pack | gói ngôn ngữ |

## 4b. Chuỗi giống hệt tiếng Anh (chốt 15/12/2026)

- Được giữ nguyên: tên sản phẩm, lệnh, đường dẫn, URL, mẫu nhập, biến, và nhãn chỉ gồm thuật ngữ giữ tiếng Anh ở mục 3 ("Push {{count}} commit", "Agent", "Worktree").
- Phải dịch: nhãn có "&" (máy chặn) hoặc là câu tiếng Anh có từ nối (máy cảnh báo, vì tên riêng như "Git for Windows" giữ nguyên) ("Commit & Push" → "Commit và push", "Email & API token" → "Email và API token"); từ khóa tìm kiếm là từ thường → "tiếng Việt (tiếng Anh)" — BẮT BUỘC giữ phần tiếng Anh trong ngoặc vì một số khóa đọc bằng t() trơn, không có từ dự phòng tiếng Anh, ví dụ "giao thức ngữ cảnh model (model context protocol)". Máy kiểm: `kiem_giu_tieng_anh`, danh sách `TU_KHOA_PHAI_DICH`.
- Khóa Orca bảo vệ (`cong-cu/bao_ve.py`) gói không ghi đè được, để nguyên: `ra-soat-giao-dien/KHOA-BAO-VE.md`.
- credit (hạn mức AI) = "credit", không "tín dụng" (từ khóa tìm kiếm được có "tín dụng"); API key = "API key". Máy kiểm trong `kiem_cap`.

## 5. Cấm dùng (lỗi dịch máy hay gặp)

"tác nhân", "đặc vụ" (agent) · "lời nhắc" (prompt) · "kỹ năng" (skill) · "cam kết" (commit) · "chi nhánh" (branch) · "yêu cầu kéo" (pull request) · "cây công trình" (worktree) · "không gian làm việc" (workspace) · "tập tin" (tệp) · "Trái"/"Phải" khi không chỉ hướng · "người mẫu" (model) · "công nhân" (worker) · "hộp cát" (sandbox) · "hái anh đào" (cherry-pick).

## 6. Câu ngắn dễ mơ hồ — luôn đọc ngữ cảnh

Left, Right, Back, Clear, Run, Open, Reset, Apply, Done, Close, Pin, Stage, Pull, Push, Fetch, Sync, Review, Issue, Ready, Idle, Busy, Draft, Default, Auto, None, All, New, Used, Free, Plan, Limit, Rate, Session, Usage.
Nếu đoạn mã không đủ rõ, chọn nghĩa phổ biến nhất trong Orca (phần mềm quản lý agent lập trình) và dịch ngắn.

## 7. Chốt 22/12/2026 (đối chiếu bảng thuật ngữ Muse đề nghị)

Phần lớn bảng Muse trùng mục 3–5 nên giữ nguyên bảng của kho. Bổ sung hoặc làm rõ:

| Tiếng Anh | Cách viết | Vì sao |
|---|---|---|
| lock / clear the lock | khóa / gỡ khóa chặn | kho chưa có; "xóa khóa" dễ đọc thành xóa API key |
| clear (bộ lọc) / clear (lựa chọn) | bỏ lọc / bỏ chọn | nhận của Muse: đúng cách gói đang dùng |
| revoke | thu hồi | chỉ cho quyền, liên kết, phê duyệt đã cấp; remove vẫn là gỡ |
| dismiss | bỏ qua | |
| Open (nút) / Open (trạng thái) | mở / đang mở | |
| Completed (trạng thái) | đã hoàn thành | Muse vừa ghi "đã hoàn thành" vừa đề nghị "Hoàn tất"; chọn theo bảng |
| recommended | khuyên dùng | |
| rate limit (GitHub, GitLab) | giới hạn tần suất | không theo Muse ("tốc độ"): đa số trong gói là "tần suất" |
| checks (danh từ) | check | giữ bảng của kho, bỏ các đề xuất "kiểm tra" của Muse |
| hosted review | PR/MR | giữ bảng của kho, bỏ "review trên nền tảng lưu trữ" |
| chat | trò chuyện | giữ bảng của kho, bỏ "Giao diện chat" |
| Artifact | Artifact (không thêm "s") | |
| "Duyệt thay tôi", tên tùy chọn được nhắc trong câu | đúng như nhãn tùy chọn | Muse đề nghị "Khớp terminal" trong khi nhãn là "Theo terminal" |

Câu tiếng Anh giống hệt thì dịch giống nhau. Cần khác (nút và trạng thái, đối tượng khác) thì ghi vào `tieng-viet/ngoai-le-trung.json`: lý do và từng khóa kèm bản dịch đã duyệt; `cong-cu/kiem_trung.py` chạy trên CI chặn khóa chưa duyệt. `ghep_goi.py` khi dịch bổ sung không ghi đè, chỉ ghi câu cần xem vào `tieng-viet/cho-xem.json` (CI cảnh báo, không đỏ).

## 8. Chốt 22/12/2026 (học từ bản dịch chính thức của Orca)

| Tiếng Anh | Cách viết | Ghi chú |
|---|---|---|
| nhãn bị Orca khóa được nhắc trong câu ("Approve for me", "Full access", "Allow", "End all", "Edit details", "Update in Slack") | giữ đúng chữ Anh, đặt trong ngoặc kép | màn hình hiện tiếng Anh; máy kiểm `kiem_nhan_khoa` |
| destroy (VM) | xóa VM / xóa hẳn VM | "hủy" đọc như Cancel, người dùng tưởng máy ảo vẫn còn |
| approve / approval | phê duyệt | "duyệt" còn là duyệt web |
| recipe (VM, tạo văn bản) | recipe | "Action recipes" vẫn là "Công thức thao tác"; từ khóa tìm kiếm "recipe" viết "công thức (recipe)" |
| Computer Use | Computer Use | tên tính năng; từ khóa tìm kiếm vẫn "điều khiển máy tính (computer use)" |
| SSH target | máy chủ SSH | không "đích SSH" |
| thread bình luận review (GitHub) | cuộc thảo luận | thread trò chuyện vẫn là "luồng" |
| soul (bot) | tính cách | đúng nhãn trên màn hình |

Đã cân nhắc và giữ cách của gói: "máy chủ" cho host (bản chính thức viết "host"; đổi sẽ đụng hơn 800 câu, chờ quyết), "mức dùng", "ô" (pane), "credit", "API key", "agent con" (child agent).
| remove khi thao tác xóa hẳn workspace, worktree, tệp, khóa đã lưu, biến, dòng dữ liệu, skill | xóa | "gỡ" chỉ khi tách ra mà dữ liệu còn (gỡ dự án khỏi Orca, gỡ khỏi nhóm, gỡ bộ lọc); hộp xác nhận dọn workspace ghi "Xóa vĩnh viễn" |

## 9. Chốt 23/12/2026 (soát hai bản dịch, bản 0.3.7)

| Tiếng Anh | Cách viết | Ghi chú |
|---|---|---|
| base branch / base ref | nhánh cơ sở / ref cơ sở | không "nhánh gốc" |
| dictation | nhập bằng giọng nói | không "đọc chính tả" |
| coordinator | agent điều phối | không "điều phối viên" (gợi người thật) |
| effort (model) | mức độ suy luận | |
| forget (key, cookie, bộ nhớ) / forget (server ghép nối) | xóa / gỡ | không "quên" |
| self-hosted | tự vận hành | |
| annotation | chú thích | |
| file encoding | bảng mã tệp | "mã hóa" đọc thành encryption |
| translucent | trong mờ | |
| rewind | quay về; rewind files = khôi phục tệp | |
| unload (tab, model) | dỡ | |
| archive script | script archive | khớp khóa `archive:` trong orca.yaml |
| weekdays | ngày trong tuần | |
| All {{count}} agents ... | Tất cả {{count}} agent đều ... | |
| Dismiss (thông báo cập nhật) / Dismiss agent | đóng thông báo / ẩn agent | còn lại vẫn "bỏ qua" |
| Close as ... | Đóng với trạng thái ... | |

## 10. Một khái niệm một cách gọi (23/12/2026, soát lần 3)

| Tiếng Anh | Cách viết | Ghi chú |
|---|---|---|
| approve | phê duyệt | kể cả nhãn "Phê duyệt thay tôi" |
| start / launch an agent | khởi chạy agent | |
| didn't run | đã không chạy | "chưa chạy" gợi còn chạy sau |
| Home Chat / Home | Trò chuyện chính / Trang chính | |
| Forget… (server ghép nối) | Bỏ liên kết… | thay dòng "gỡ" ở mục 9 |
| Forget (workspace Slack) | Gỡ khỏi Orca | bot vẫn còn bên Slack |
| Rewind kèm tệp | hoàn tác thay đổi tệp | phải cho biết thay đổi sau đó bị hoàn tác |
| missed-run grace | thời hạn chạy bù | |
| host thread (review) | cuộc thảo luận trên GitHub/GitLab | |
