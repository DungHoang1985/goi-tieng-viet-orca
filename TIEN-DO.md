# Tiến độ — gói "Tiếng Việt (chuẩn)" cho Orca

Viết 15/12/2026. Phiên sau: kiểm lại trạng thái thật (git status, các tệp trong lo/) trước khi làm tiếp.
Kỹ năng nên gọi: gui-lo-batch (chạy lô), orca-plugin-authoring (`orca skills get orca-plugin-authoring`).

## Đích
Orca đang cài: 1.4.310. Bản Anh gốc: `reference/en.json` = stablyai/orca@v1.4.310 `src/renderer/src/i18n/locales/en.json` (28.414 chuỗi; gói cũ chỉ theo 1.4.309, 25.205 chuỗi).
Mã nguồn Orca clone chỉ đọc ở `%TEMP%\orca-src` (tag v1.4.310).

## Đã làm
- [x] Khung plugin `orca-plugin.json` (id vietnamese-chuan, execution data, languagePacks vi-VN). Không dùng lại gì của gói longnm2704 (LICENSE MIT riêng).
- [x] Bộ dò ngữ cảnh `cong-cu/ngu_canh.py`: 27.937/28.414 khóa (98%) tìm được chỗ dùng trong mã; thêm bản Pháp có sẵn cho chuỗi ≤40 ký tự.
- [x] Chia nhóm `cong-cu/tao_viec.py`: 1.030 việc, TB 27 chuỗi/việc, mã nguồn gộp theo tệp ở đầu mỗi việc.
- [x] Kiểm chuỗi `cong-cu/kiem_chuoi.py` + `lo/dich-vi/kiem.py`; phép kiểm `kiem-thu/test_kiem_chuoi.py` 21/21 (12 ca cố ý sai đều bị chặn).
- [x] Ghép gói `cong-cu/ghep_goi.py`, kiểm cả gói `cong-cu/kiem_goi.py`, đồng bộ bản mới `cong-cu/dong_bo.py`.
- [x] Bảng thuật ngữ `tieng-viet/thuat-ngu.md` — điều phối duyệt 15/12 (sửa theme = chủ đề, appearance = giao diện). Bổ sung khi dịch thử: server Orca, hồ sơ (Thủy Còi duyệt 15/12).
- [x] 4.1 Dịch thử 6 nhóm / 285 chuỗi trong phiên (gồm nhóm dài nhất n0401) — `lo/dich-vi/thu-mau/MAU-DICH-THU.md`; kiem.py đạt cả 6.
- [x] 4.2 kiem-de-bai: hợp lệ, 1.030 việc, opus-5-5 medium, cache 1h, max_tokens 12000.
- [ ] 4.3 uoc-tinh bằng công cụ: CHƯA chạy được vì thiếu key. Ước tính thô ngoài máy: có cache ~23 USD, không cache ~30 USD, trần lý thuyết ~137 USD. **Đang chờ duyệt chi phí + key (điểm dừng 2).**

## Đã làm 15/12/2026 (chiều, sau khi anh Dũng duyệt chi phí)
- [x] uoc-tinh: 22,20 USD có cache / 31,82 không cache / trần lý thuyết 136,88.
- [x] Lô đầu 14 việc 0,1377 USD; chạy hết 1.030/1.030 việc. Lần đầu 51 việc bị loại do kiem.py quá chặt (hiểu "Enter a URL" là phím Enter; cấm "lời nhắc" cả khi gốc là reminder) → sửa phép kiểm, lay-lai không mất tiền. 2 việc lỗi thật trượt 2 lần cùng lỗi → sửa tay (`tieng-viet/sua-tay.json`), không gửi lại mù.
- [x] Phản biện chỉ đọc (`phan-bien/ket-qua-phan-bien.md`) → thêm 4 luật chặn bằng máy + lô sửa `lo/sua-1` (201 chuỗi, 0,2557 USD) + 15 mục sửa tay.
- [x] Kiểm máy toàn gói: 28.414/28.414 khóa, 0 lỗi chặn, 97 cảnh báo (URL, đường dẫn, tên riêng giữ nguyên — hợp lệ), 2,11 MiB. `kiem-thu/test_kiem_chuoi.py` 38/38, `kiem-thu/test_kiem_goi.py` 5/5.
- [x] `orca plugin dev load .` → `local.vietnamese-chuan` đã nạp (content-only). KHÔNG đổi ngôn ngữ đang dùng.
- Tổng chi: 18,50 + 0,2557 = **18,76 USD** (trần tự đặt lô chính 164,40 USD; ước có cache 22,20 USD).

## Chưa làm
- [ ] Ảnh chụp giao diện tiếng Việt (15/12: điều phối chọn B — chờ anh Dũng tự chọn 'Tiếng Việt (chuẩn)' trong Cài đặt → Giao diện → Ngôn ngữ, Thủy Côi báo lại thì chụp bằng `orca plugin shot --window`; auto mode chặn đổi ngôn ngữ qua RPC, không xin quyền đó): `orca plugin shot --window` chụp theo ngôn ngữ đang chọn, nên muốn chụp bản Việt phải đổi ngôn ngữ Orca của anh Dũng → chờ anh cho phép.
- [ ] Bật gói cho anh dùng (Cài đặt → Giao diện → Ngôn ngữ → "Tiếng Việt (chuẩn)") — chờ anh quyết.

## Quy trình đồng bộ khi Orca ra bản mới
1. Clone/checkout tag mới vào %TEMP%\orca-src.
2. `python -X utf8 cong-cu/dong_bo.py <en.json mới> lo/dong-bo-<ban>/khoa.txt`
3. `python -X utf8 cong-cu/ngu_canh.py %TEMP%\orca-src ngu-canh/ngu-canh.json`
4. `python -X utf8 cong-cu/tao_viec.py <en.json mới> ngu-canh/ngu-canh.json lo/dong-bo-<ban> --src %TEMP%\orca-src --chi-khoa lo/dong-bo-<ban>/khoa.txt --tien-to d`
   rồi chép de-bai.json, luoc-do.json, kiem.py từ lo/dich-vi, `cong-cu/dung_loi_dan.py lo/dong-bo-<ban>`; chạy lô theo gui-lo-batch.
5. Chép en.json mới đè `reference/en.json`; `ghep_goi.py reference/en.json lo/dong-bo-<ban> --khoa lo/dong-bo-<ban>/khoa.txt` (CHỈ ghép thư mục mới; vi-VN.json đã chứa phần cũ; sua-tay.json đè cuối). Nếu dong_bo.py in "CAN XEM LAI" thì xem lại các mục sửa tay đó; `kiem_goi.py reference/en.json locales/vi-VN.json` phải DAT; tăng `version`.

## 15/12/2026 — điểm dừng 2 chưa có trả lời
Điều phối dừng mà không trả lời câu hỏi duyệt chi phí. Quyết định: KHÔNG tự duyệt chi tiền và không chạy lô (vẫn chưa có key ở %LOCALAPPDATA%\cong-cu-lo\khoa-anthropic.txt). Việc dừng ở đây cho tới khi anh Dũng duyệt chi phí và dán key.
Làm tiếp: `python -X utf8 C:\Users\Admin\.claude\skills\gui-lo-batch\scripts\lo.py uoc-tinh lo\dich-vi` → báo số → `chay lo\dich-vi --co-lo 5` → chạy hết → `cong-cu/ghep_goi.py reference/en.json lo/dich-vi` → `cong-cu/kiem_goi.py reference/en.json locales/vi-VN.json` → phản biện → cài thử Development folder.

## 16/12/2026
- Rà giao diện bằng ảnh (51 màn hình, chế độ nền): sửa 104 chuỗi, 6 luật nhất quán chặn bằng máy, luật khóa bảo vệ của Orca (`cong-cu/bao_ve.py`). Bảng lỗi: `ra-soat-giao-dien/BANG-LOI.md`.
- Công khai: https://github.com/DungHoang1985/goi-tieng-viet-orca (lịch sử đã đổi email tác giả sang noreply GitHub).
- Chế độ dịch bổ sung: `cong-cu/cap-nhat.py` (`--kiem` thoát 0 khi cần cập nhật). Phép thử `kiem-thu/test_cap_nhat.py`.
- Quy trình đồng bộ thủ công ở trên được thay bằng `cap-nhat.py`.

## 15/12/2026 22:40 — đối chiếu vi-VN.json ↔ en.json (Thủy Còi giao 6 nhóm), bản 0.3.0
Kỹ năng nên gọi: gui-lo-batch (nếu cần lô), orca-plugin-authoring.
Phiên sau: kiểm lại `git status`, `python -X utf8 cong-cu/kiem_goi.py reference/en.json locales/vi-VN.json` trước khi làm tiếp.
- Sửa 107 chuỗi (so với commit trước) bằng tay qua `ra-soat-giao-dien/sua_doi_chieu.py` → `tieng-viet/sua-tay.json`; bảng: `ra-soat-giao-dien/BANG-LOI-DOI-CHIEU.md`. Không gửi lô, chi 0 USD.
  - 1 server/máy chủ: 21 (12 server bị dịch "máy chủ", 1 lỗi server chung, 8 "máy WSL" → "máy chủ WSL"). Số đếm thô 665/886 phần lớn đúng nghĩa (host → máy chủ).
  - 2 công việc: 22. Trong 293 chữ "việc" đứng riêng chỉ 27 là dịch từ "task"; còn lại là từ thường ("việc xóa", "việc cập nhật") nên giữ.
  - 3 session: 1 thật ("Manage Sessions" → "Quản lý phiên"); 12 còn lại là biến {{sessions}}, đường dẫn, cờ --session.
  - 4 giữ tiếng Anh: 52 (16 nhãn + 36 từ khóa tìm kiếm "tiếng Việt (tiếng Anh)"). Còn ~1.300 chuỗi giống hệt là tên sản phẩm/lệnh/thuật ngữ giữ nguyên — hợp lệ.
  - 5 khóa bảo vệ: 0 sửa — Orca bỏ qua bản dịch của gói cho mọi khóa bảo vệ; lý do từng khóa: `ra-soat-giao-dien/KHOA-BAO-VE.md` (đếm lại ra 69, phiếu ghi 63).
  - 6 menu chuột phải / thanh trạng thái / bảng nổi / chú thích: đọc 939 chuỗi, sửa 11.
- Phản biện chỉ đọc (tác tử phụ, 15/12): luật quá rộng có thể làm hỏng lô cap-nhat.py → thu hẹp: câu có từ nối chỉ cảnh báo ("Git for Windows" hợp lệ), kiem_server chỉ chặn server Orca/MCP/SSH/Discord/this/remote, luật task chỉ cho nhãn; trả lại "Fast-forward {{count}} commit" và "Cloud VM"; sửa ngày, cơ chế khóa bảo vệ, số 468.
- Luật máy mới (`cong-cu/kiem_chuoi.py`): kiem_server, "WSL host", "task"→công việc, kiem_session, kiem_giu_tieng_anh (CAU_ANH + TU_KHOA_PHAI_DICH), credit≠tín dụng. Phép kiểm `kiem-thu/test_kiem_chuoi.py` 106/106 (mỗi luật có ca cố ý sai, thêm 7 ca không được bắt nhầm).
- Bản nháp đề xuất Orca (CHƯA ĐĂNG, chờ anh Dũng duyệt): `de-xuat-orca/01-them-vi-vao-lowercase-continuation.md`, `de-xuat-orca/02-chuoi-tieng-anh-chua-dich-duoc.md`.
- Còn để ngỏ: hậu tố thời gian thu gọn thanh trạng thái "ph/g/ng" (Orca ghép liền số, "3ng" khó đọc) — chờ ảnh chụp thật mới quyết.

## 22/12/2026 — sửa theo bảng soát của Muse, bản 0.3.6
Phiên sau: kiểm lại `git status`, PR của nhánh `DungHoang1985/orca-session-task` và `gh pr checks` trước khi làm tiếp. Kỹ năng nên gọi: orca-plugin-authoring.
- Bảng từng dòng (nhận/bỏ, lý do, độ tin của Muse 29/40): `ra-soat-giao-dien/BANG-SOAT-MUSE.md`. Nhận 254, bỏ 158; không gửi lô, 0 USD.
- Máy chặn thêm (`cong-cu/kiem_chuoi.py`): "API key" dịch thành "khóa API"; "Approve for me" dịch "Duyệt giúp tôi". Phân biệt remove/delete chưa chặn được bằng máy: "xóa" đúng hay sai tùy câu.
- `bots.access.titleMixed` là khóa Orca bảo vệ: đã sửa trong gói nhưng Orca vẫn hiện tiếng Anh.
- Còn lại: 576 câu dịch nhiều kiểu (chờ bảng thống nhất của Muse); 172 khóa của bản Orca mới hơn 1.4.316 (danh sách cuối bảng, để lịch dịch bổ sung làm); kiểm mù Codex/Gemini.

## 22/12/2026 (tối) — thống nhất câu trùng theo bảng Muse lần 2
Phiên sau: kiểm lại `git status`, `gh pr checks 3` trước khi làm tiếp. Kỹ năng nên gọi: orca-plugin-authoring.
- Bảng từng câu và độ tin của Muse: `ra-soat-giao-dien/BANG-THONG-NHAT-MUSE.md`. Không gửi lô, 0 USD.
- Phép kiểm mới trên CI: `cong-cu/kiem_trung.py` + `tieng-viet/ngoai-le-trung.json` + `kiem-thu/test_kiem_trung.py`. `ghep_goi.py` khi dịch bổ sung tự đưa khóa mới về cách dịch đã có để lịch hằng sáng không làm CI đỏ (khi câu tiếng Anh cũ bị đổi chữ vẫn có thể phát sinh; xem CI).
- Còn lại: kiểm mù Codex/Gemini; PR #3 vẫn nháp.

## 22/12/2026 (đêm) — đối chiếu 15 mục nhận xét bản dịch chính thức
Phiên sau: kiểm lại `git status`, `gh pr checks 3`. Kỹ năng nên gọi: orca-plugin-authoring.
- Đã sửa trên gói (xem commit và `tieng-viet/thuat-ngu.md` §8). Luật máy mới: nhãn bị Orca khóa phải giữ tiếng Anh (`kiem_nhan_khoa`).
- Chờ quyết: host = "máy chủ" (gói) hay "host" (bản chính thức). Còn kiểm mù Codex.

## 23/12/2026 — sửa theo Codex kiểm mù (550f720: CHƯA DUYỆT)
Phiên sau: kiểm lại `git status`, `gh pr checks 3`. Kỹ năng nên gọi: orca-plugin-authoring.
- Sửa câu xóa/quyền: thao tác xóa hẳn dùng "xóa", không "gỡ" (`thuat-ngu.md` §8). Bác một điểm: khóa `tab.create.menu.options.a63847a742` là từ khóa tìm kiếm (đã tra mã), không phải nhãn menu.
- `ngoai-le-trung.json` khóa theo từng khóa + bản dịch. `ghep_goi.py` không ghi đè nữa, ghi `tieng-viet/cho-xem.json`; `cap-nhat.py` commit kèm tệp này. Lịch hằng sáng chạy từ cây của `main`: chỉ có hiệu lực sau khi gộp.

## 23/12/2026 — Codex vòng 2 (c1e3512)
Sửa `kiem_trung.py`: khóa đã duyệt luôn đối chiếu trước, lệch là lỗi, không vào `cho-xem.json`; hai ca của Codex thành phép thử. KHÔNG gộp: gộp vào main là người dùng nhận bản mới, chờ anh Dũng.
