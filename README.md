# Gói tiếng Việt cho Orca — "Tiếng Việt (chuẩn)"

Gói ngôn ngữ (language pack) đưa giao diện [Orca](https://github.com/stablyai/orca) sang tiếng Việt.

> [!IMPORTANT]
> **Kho này dừng cập nhật từ 23/12/2026.** Orca đã có gói tiếng Việt chính thức, do đội Orca bảo trì.
>
> - **Cài gói chính thức:** trong Orca trên máy tính, mở trang Plugin, cài **Tiếng Việt**, rồi chọn ngôn ngữ này trong Cài đặt.
> - **Báo câu dịch sai:** [stablyai/orca-plugins](https://github.com/stablyai/orca-plugins/issues), kèm câu tiếng Anh, câu tiếng Việt và chỗ hiện.
> - **English:** this community pack is no longer updated. Please use the official Vietnamese plugin from Orca's plugins page.

> **Bản dịch cộng đồng, không chính thức.** Gói này không do Stably / Orca làm hay bảo trợ. Tên "Orca" thuộc chủ sở hữu của nó.

## Điểm khác

- **Dịch theo ngữ cảnh.** Mỗi chuỗi được dịch kèm tên khóa và đoạn mã nguồn Orca dùng nó (98% chuỗi tìm được chỗ dùng). Ví dụ `Left` ở thanh hạn mức dịch là "Còn lại", không phải "Trái".
- **Giữ thuật ngữ lập trình quen dùng:** agent, worktree, workspace, commit, pull request, terminal, prompt, skill… Bảng thuật ngữ và văn phong: [`tieng-viet/thuat-ngu.md`](tieng-viet/thuat-ngu.md).
- **Kiểm bằng máy từng chuỗi:** đủ khóa, giữ nguyên biến `{{...}}`, thẻ `<...>`, phím tắt, xuống dòng; chặn từ dịch sai đã biết và các lỗi lệch thuật ngữ.
- **Rà bằng ảnh giao diện thật:** bảng lỗi đã sửa ở [`ra-soat-giao-dien/BANG-LOI.md`](ra-soat-giao-dien/BANG-LOI.md).

Bản hiện tại theo Orca **1.4.310** (28.414 chuỗi).

## Cài đặt

Cần Orca 1.4.309 trở lên. Gói chỉ có dữ liệu (`execution: data`), không chạy mã nào, nên Orca không đòi cấp quyền.

**Cách 1 — từ Git (khuyên dùng):** Orca → Cài đặt → Plugin → *Thêm plugin* → từ Git, dán:

```
https://github.com/DungHoang1985/goi-tieng-viet-orca
```

**Cách 2 — thư mục trên máy (để thử hoặc sửa):**

```sh
git clone https://github.com/DungHoang1985/goi-tieng-viet-orca
orca plugin dev load ./goi-tieng-viet-orca
```

## Cách dùng

Cài đặt → Giao diện → **Ngôn ngữ** → chọn **Tiếng Việt (chuẩn)**. Muốn quay lại tiếng Anh thì chọn lại ở cùng chỗ.

### Vì sao vẫn còn một số chữ tiếng Anh?

- **Chuỗi được Orca bảo vệ** (khoảng 2.900): hộp xác nhận xóa, hỏi quyền, nội dung về bảo mật, phần lớn trang Plugin. Orca cố ý không cho gói ngôn ngữ thay các chuỗi này, để không ai đánh tráo lời cảnh báo. Danh sách nằm trong [`reference/protected-copy-keys.json`](reference/protected-copy-keys.json); công cụ của gói biết luật này ([`cong-cu/bao_ve.py`](cong-cu/bao_ve.py)).
- **Chữ Orca viết cứng trong mã**, ví dụ dòng "Community translation by … Switch back to …" dưới mục Ngôn ngữ.
- **Tên riêng, lệnh, đường dẫn** giữ nguyên có chủ ý.

## Đóng góp

Thấy chữ dịch chưa ổn:

1. Mở issue, ghi: màn hình, chữ đang hiện, đề xuất sửa (kèm ảnh nếu được).
2. Hoặc gửi pull request:
   - Sửa trong [`tieng-viet/sua-tay.json`](tieng-viet/sua-tay.json) (khóa → bản Việt). Tệp này được ghép đè sau cùng và giữ qua các lần cập nhật. Tìm khóa bằng cách tìm chữ tiếng Anh trong `reference/en.json`.
   - Chạy:
     ```sh
     python -X utf8 cong-cu/ghep_goi.py reference/en.json
     python -X utf8 cong-cu/kiem_goi.py reference/en.json locales/vi-VN.json
     python -X utf8 kiem-thu/test_kiem_chuoi.py
     ```
     Lệnh kiểm phải in `KET QUA: DAT`.
   - Đổi thuật ngữ chung thì sửa cả `tieng-viet/thuat-ngu.md` và nêu lý do.

## Chế độ dịch bổ sung

Khi Orca cập nhật, chỉ cần dịch phần chữ mới hoặc đổi.

**Kiểm (miễn phí, không gọi AI, không cần mạng):**

```sh
python -X utf8 cong-cu/cap-nhat.py --kiem
```

So bản tiếng Anh của Orca **đang cài trên máy** (đọc trong thư mục cài đặt) với bản gói đã dịch (`reference/en.json`).
Thoát `0` khi có chuỗi mới hoặc đổi (cần dịch); `1` khi không có gì cần dịch (chỉ có chuỗi bị bỏ cũng là `1`, gói vẫn dùng được); `2` khi lỗi. Hợp để đặt lịch chạy hằng ngày.

**Cập nhật:**

```sh
python -X utf8 cong-cu/cap-nhat.py            # ngưỡng mặc định 2 USD
python -X utf8 cong-cu/cap-nhat.py --nguong 5 # nâng ngưỡng sau khi đã duyệt
```

Các bước:
1. Trích chuỗi mới, đổi, bỏ.
2. Lấy mã nguồn Orca đúng phiên bản (clone vào `%TEMP%`, chỉ đọc) để có ngữ cảnh; cập nhật danh sách khóa được bảo vệ.
3. Chỉ dịch phần mới hoặc đổi, qua công cụ lô dùng chung `gui-lo-batch`. Cấu hình: Claude Opus 5.5, effort medium, cùng lời dặn và bảng thuật ngữ, có cache.
4. **Ước tính trước khi chi tiền.** Vượt ngưỡng thì dừng (mã `3`), in ba con số để xin duyệt. Khi chạy, tổng chi cộng dồn của lần cập nhật cũng bị chặn ở mức ngưỡng (`--tran`).
5. Ghép vào gói, kiểm máy toàn gói (không đạt thì trả gói về như cũ, mã `5`), nạp lại gói, tăng `version`, commit và đẩy lên GitHub (`--khong-day` để chỉ commit).

Ngắt giữa chừng hay lỗi: mọi tệp của gói được trả về như trước. Chạy lại thì lệnh tiếp tục thư mục `lo/dong-bo-<bản>` cũ, không dịch lại phần đã trả tiền (kể cả khi Orca đã lên thêm một bản). Bản sửa tay của chuỗi có chữ Anh đổi được gỡ, để dùng bản dịch mới. Cây làm việc phải sạch thì lệnh mới chạy; commit tự động chỉ gồm tệp của gói.
Công cụ lô cần key Anthropic theo hướng dẫn của `gui-lo-batch`; người đóng góp không có key vẫn có thể sửa tay theo mục *Đóng góp*.

## Kiểm thử tự động

GitHub Actions ([`.github/workflows/kiem-thu.yml`](.github/workflows/kiem-thu.yml)) chạy khi đẩy lên `main` và khi mở hoặc cập nhật pull request: kiểm cả gói và bốn phép thử trong `kiem-thu/` (gồm manifest `orca-plugin.json` và đối chiếu `tieng-viet/sua-tay.json` với gói) (ubuntu, Python 3.14, không cần key). Chạy trên máy:

```sh
python -X utf8 cong-cu/kiem_goi.py reference/en.json locales/vi-VN.json
python -X utf8 kiem-thu/test_kiem_chuoi.py
python -X utf8 kiem-thu/test_kiem_goi.py
python -X utf8 kiem-thu/test_bao_ve.py
python -X utf8 kiem-thu/test_cap_nhat.py
```

Bỏ qua trên GitHub, chỉ chạy trên máy cục bộ của người bảo trì: `cap-nhat.py --kiem` và dịch bổ sung thật (cần Orca đã cài, công cụ `gui-lo-batch`, key Anthropic), `orca plugin dev load` (cần Orca).

## Cấu trúc

| Thư mục / tệp | Nội dung |
|---|---|
| `orca-plugin.json`, `locales/vi-VN.json` | Gói Orca nạp |
| `reference/` | Bản tiếng Anh gốc của Orca, danh sách khóa được bảo vệ, giấy phép Orca |
| `tieng-viet/` | Bảng thuật ngữ, lời dặn dịch, bản sửa tay |
| `cong-cu/` | Công cụ dò ngữ cảnh, chia việc, kiểm, ghép, đồng bộ |
| `kiem-thu/` | Phép kiểm cho công cụ (có ca cố ý sai) |
| `lo/` | Kết quả các lô dịch (để truy lại nguồn gốc từng chuỗi) |
| `phan-bien/`, `ra-soat-giao-dien/` | Kết quả phản biện và rà giao diện |

## Giấy phép

Mã và bản dịch của gói: [MIT](LICENSE).

Bản dịch dựa trên các chuỗi giao diện của Orca (stablyai/orca, giấy phép MIT, Copyright (c) 2026 Lovecast Inc.). `reference/en.json` chép nguyên từ Orca; giấy phép gốc ở [`reference/ORCA-LICENSE`](reference/ORCA-LICENSE).
