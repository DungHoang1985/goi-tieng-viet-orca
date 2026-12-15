# Kết quả phản biện và cách xử lý (15/12/2026)

Phản biện: một tác tử khác, chỉ đọc, không thấy lập luận của người dịch. Đầu vào: `mau-ngau-nhien-200.md` (200 chuỗi ngẫu nhiên, seed 20261215) và `chuoi-ngan-mo-ho.md` (174 cặp EN–VI của 815 chuỗi ngắn dễ mơ hồ).

## Kết luận của phản biện
Đủ tốt để dùng. Mẫu 200: 2 lỗi nặng (~1%), 10 lỗi nhẹ (~5%). Không còn từ cấm; biến, thẻ, tên riêng nguyên vẹn.

## Xử lý
| Phát hiện | Xử lý |
|---|---|
| 4 lỗi nặng (Modified lines, Goal limited, OPEN, Target) + 7 lỗi nhẹ cụ thể | Sửa tay trong `tieng-viet/sua-tay.json` (ghép đè sau cùng) |
| "hãy" thừa khi gốc không có please (64 chuỗi) | Thêm phép kiểm chặn trong `cong-cu/kiem_chuoi.py`; dịch lại bằng lô `lo/sua-1` |
| "instead" → "thay thế." cuối câu (~17) | Như trên: phép kiểm chặn + dịch lại |
| "ghép đôi" lẫn "ghép nối"; "Nhàn rỗi" lẫn "Rảnh" | Thêm thuật ngữ + phép kiểm chặn + dịch lại |
| "Checks" dịch "Kiểm tra" lẫn "check" | Thêm thuật ngữ (check giữ tiếng Anh); dịch lại các chuỗi EN có "checks" mà VI có "kiểm tra" |
| "Needs you": "Cần bạn" / "Cần bạn xử lý" | Để nguyên (không sai) |
Lô sửa: 201 chuỗi, 47 việc, 0,2557 USD. Phép kiểm `kiem-thu/test_kiem_chuoi.py` thêm ca cố ý sai cho từng luật mới: 38/38 đạt.

# Phản biện công cụ (chỉ đọc, sau commit 945b070)
Không có lỗi chặn lọt trong gói hiện tại. Đã sửa:
- Nặng: quy trình đồng bộ phát lại thư mục cũ làm mất bản dịch mới → TIEN-DO bước 5 chỉ ghép thư mục mới; `ghep_goi.py --khoa` thoát 1 nếu khóa cần dịch chưa có bản mới (ca sai đã thử: thoát 1, không ghi gói).
- Nặng: sửa tay che bản dịch mới khi chữ Anh đổi → kiem.py chỉ dùng bản sửa tay khi nó còn qua phép kiểm; `dong_bo.py` in "CAN XEM LAI" cho khóa sửa tay bị đổi/bỏ.
- Vừa/nhẹ: kiểm tổ hợp phím có phím chữ/số (Cmd+K), mã trong backtick, %h, thứ tự thẻ, "Tabs" không tính là phím Tab; kiem.py chặn phần tử ds không phải object; tao_viec xử lý danh sách rỗng, khóa lạ, thư mục đã chạy.
- Phép kiểm: test_kiem_chuoi 49/49 (thêm 6 ca cố ý sai), test_kiem_goi 7/7 (thêm ca không phải chuỗi, vượt 5 MiB).
