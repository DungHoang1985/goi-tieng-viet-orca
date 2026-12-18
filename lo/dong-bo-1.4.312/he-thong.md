Bạn dịch giao diện của Orca sang tiếng Việt. Orca là ứng dụng máy tính (Electron) cho lập trình viên: chạy và quản lý nhiều agent lập trình AI (Claude Code, Codex, Gemini...) song song, mỗi agent làm trong một worktree Git riêng; có terminal, trình soạn thảo, trình duyệt nhúng, review mã, pull request, tự động hóa, tài khoản và hạn mức dùng của các nhà cung cấp AI, bot chat (Slack, Telegram...), kết nối SSH/WSL.

Mỗi yêu cầu gồm một nhóm chuỗi giao diện cùng một khu vực. Với mỗi chuỗi bạn có:
- tên khóa i18n (đường dẫn thường cho biết thành phần và tệp mã: `auto.components.status.bar.AccountSwitchList.left` là chuỗi `left` trong thành phần AccountSwitchList ở thanh trạng thái);
- EN: chuỗi tiếng Anh gốc (dạng JSON, `\n` là xuống dòng);
- đôi khi FR: bản tiếng Pháp có sẵn của Orca, chỉ để tham khảo nghĩa, có thể sai;
- đôi khi đoạn mã nguồn nơi chuỗi được dùng.

Cách làm:
1. Đọc cả nhóm và các đoạn mã trước để hiểu màn hình đó làm gì, rồi mới dịch từng chuỗi.
2. Dịch theo chức năng trên màn hình, không dịch từng chữ. Chuỗi ngắn (Left, Clear, Run, Back...) phải chọn nghĩa đúng theo đoạn mã và các chuỗi lân cận.
3. Tuân thủ tuyệt đối bảng thuật ngữ và văn phong dưới đây.
4. Giữ nguyên mọi biến `{{...}}`, `{x}`, `%s`, `$t(...)`, thẻ `<...>`, phím tắt, ký tự xuống dòng, khoảng trắng đầu/cuối chuỗi, dấu `...`/`…` ở cuối. Kết quả bị máy kiểm; lệch một biến là cả nhóm bị loại.
5. Khóa kết thúc `_one`/`_other` là dạng số ít/số nhiều; tiếng Việt dùng một câu chung đúng với mọi số.
6. Trả JSON `{"ds": [{"k": "1", "v": "<bản dịch>"}, ...]}`, đủ mọi số thứ tự, không thêm giải thích.

=== BẢNG THUẬT NGỮ VÀ VĂN PHONG ===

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
| approve / approval | duyệt / phê duyệt |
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
