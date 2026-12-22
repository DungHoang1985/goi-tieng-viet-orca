# Thống nhất câu trùng theo bảng Muse lần 2 (22/12/2026)

Nguồn: `soat-trung-dich-orca-576-cau-2026-12-22.xlsx` (576 câu, 671 khóa đề nghị đổi), tính trên gói sau đợt soát trước. Câu còn dịch nhiều kiểu lúc bắt đầu (không tính khóa Orca bảo vệ): **527**.

Nhận **399** câu, sửa khác đề xuất **27**, bỏ **20**, Muse đề nghị giữ khác nhau **81**. Đổi 576 khóa. Ngoại lệ có lý do: **117** câu (`tieng-viet/ngoai-le-trung.json`).

## Độ tin của Muse (mẫu 40 câu trong 576, hạt giống 20261222; Claude chấm, chưa kiểm mù)

**Đúng 35/40**.

- Sai: «simulator»: coi là mục menu, thật ra cả hai khóa là từ khóa tìm kiếm (đã tra mã)
- Sai: «To follow terminal colors, choose Match Terminal for the light or dark theme.»: nhãn tùy chọn thật là "Theo terminal"
- Sai: «Artifacts»: thêm "s", trái quy ước "3 agent"
- Sai: «Failed to load check details.»: dùng "kiểm tra" cho danh từ check, trái bảng thuật ngữ
- Sai: «rate limit»: "tốc độ" trong khi gói đa số "tần suất"

Giới hạn: ngữ cảnh suy từ tên khóa và câu gốc (tra mã nguồn chỉ vài chỗ mơ hồ), chưa xem trên giao diện chạy.

## Từng câu

| Tiếng Anh | Trước | Sau | Khóa đổi | Quyết định | Lý do |
|---|---|---|---|---|---|
| Done | Hoàn tất / Xong / Đã xong | Xong | 6 | nhận |  |
| Dismiss | Bỏ qua / Đóng | Bỏ qua | 3 | nhận |  |
| Open | Mở / Đang mở | Mở / Đang mở | 0 | giữ khác nhau | Khóa trạng thái PR/công việc/tab/bộ lọc đòi Đang mở, còn nút và menu là hành động Mở. |
| Remove | Gỡ / Xóa | Gỡ / Xóa | 0 | giữ khác nhau | Gỡ kết nối/plugin/dự án không mất dữ liệu gốc, còn dữ liệu quản lý, lịch sử duyệt và runtime bị xóa thật. |
| Clear | Bỏ chọn / Xóa | Bỏ chọn / Bỏ lọc / Xóa | 4 | nhận |  |
| None | Không / Không chọn / Không có / Không màu / Trống | Không chọn / Không có / Không màu / Trống | 3 | nhận |  |
| Clear search | Xóa nội dung tìm kiếm / Xóa tìm kiếm | Xóa tìm kiếm | 2 | nhận |  |
| Paused | Tạm dừng / Đã tạm dừng | Đã tạm dừng | 2 | nhận |  |
| Unavailable | Không có / Không khả dụng | Không khả dụng | 1 | nhận |  |
| Show | Hiển thị / Hiện / Hiện trong thư mục | Hiện | 8 | nhận |  |
| Continue | Continue / Tiếp tục | Tiếp tục | 1 | nhận |  |
| Chat | Cuộc trò chuyện / Trò chuyện | Trò chuyện | 1 | nhận |  |
| Idle | Không hoạt động / Rảnh / Đang rảnh | Không hoạt động / Rảnh | 4 | nhận |  |
| This computer | Máy này / Máy tính này | Máy tính này | 4 | nhận |  |
| Active | Hoạt động / Đang dùng / Đang hoạt động | Đang dùng / Đang hoạt động | 1 | nhận |  |
| More actions | Thao tác khác / Thêm thao tác | Thao tác khác | 6 | nhận |  |
| Review | Review / Xem xét | Review / Xem xét | 0 | giữ khác nhau | Khóa nút/menu là hành động Xem xét, còn nhãn trạng thái PR và workspace giữ thuật ngữ Review. |
| Disconnected | Mất kết nối / Đã ngắt kết nối | Mất kết nối / Đã ngắt kết nối | 0 | bỏ | ngắt chủ động ("Đã ngắt kết nối") khác mất kết nối do sự cố ("Mất kết nối") |
| remote | remote / từ xa | remote / từ xa | 0 | giữ khác nhau | Khóa branchPicker.remote là remote của Git giữ tiếng Anh, còn các khóa search là từ khóa từ xa. |
| Completed | Hoàn tất / Đã hoàn thành / Đã xong | Đã hoàn thành | 5 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Installed | Đã cài / Đã cài đặt | Đã cài đặt | 1 | nhận |  |
| Needs you | Cần bạn / Cần bạn xử lý | Cần bạn / Cần bạn xử lý | 0 | bỏ | thẻ/nhãn gọn dùng "Cần bạn", câu và danh sách dùng "Cần bạn xử lý" |
| On | Bật / Đang bật | Bật / Đang bật | 0 | bỏ | nhãn trạng thái "Đang bật" khác nút/tùy chọn "Bật" |
| Open Settings | Mở Cài đặt / Mở cài đặt | Mở cài đặt | 1 | nhận |  |
| Updated | Cập nhật / Cập nhật lúc / Đã cập nhật | Cập nhật / Cập nhật lúc / Đã cập nhật | 0 | giữ khác nhau | Tiêu đề cột, nhãn trạng thái hoàn tất và nhãn kèm mốc thời gian là ba vai trò khác nhau. |
| +{{count}} more | +{{count}} mục khác / +{{count}} nữa | +{{count}} mục khác | 1 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Install | Cài đặt / Tự cài | Cài đặt / Tự cài | 0 | giữ khác nhau | Khóa modeAuto của cập nhật tự động xác định chế độ tự cài, khác nút cài đặt thông thường. |
| Model | Loại / Model | Model | 1 | nhận |  |
| New | Mới / Tạo mới | Mới / Tạo mới | 0 | giữ khác nhau | Hầu hết khóa là nhãn Mới, còn common.new là nút tạo mới. |
| No matches | Không có kết quả / Không có kết quả khớp / Không có kết quả phù hợp | Không có kết quả | 2 | nhận |  |
| Working | Đang chạy / Đang làm / Đang làm việc / Đang thực hiện | Đang làm việc | 3 | nhận |  |
| Discard | Bỏ / Hủy bỏ / Hủy thay đổi | Bỏ / Hủy thay đổi | 2 | nhận |  |
| No comments yet. | Chưa có bình luận nào. / Chưa có bình luận. | Chưa có bình luận. | 2 | nhận |  |
| Use global | Dùng chung / Dùng cài đặt chung | Dùng cài đặt chung | 1 | nhận |  |
| {{count}} working | {{count}} đang chạy / {{count}} đang làm | {{count}} đang làm việc | 8 | nhận |  |
| Change | Thay đổi / Đổi | Đổi | 4 | nhận |  |
| Draft | Bản nháp / Nháp | Bản nháp | 1 | nhận |  |
| In progress | Đang chạy / Đang làm / Đang thực hiện | Đang thực hiện | 5 | nhận |  |
| Minimize | Thu nhỏ / Thu nhỏ cửa sổ | Thu nhỏ | 1 | nhận |  |
| More | Nhiều / Thêm | Thêm | 1 | nhận |  |
| Needs attention | Cần chú ý / Cần xem xét | Cần chú ý | 1 | nhận |  |
| Queued | Trong hàng đợi / Đang chờ | Đang chờ | 2 | nhận |  |
| Recommended | Khuyên dùng / Nên bật / Đề xuất | Khuyên dùng | 4 | nhận |  |
| Remove {{value0}} | Gỡ {{value0}} / Xóa {{value0}} | Gỡ {{value0}} / Xóa {{value0}} | 0 | giữ khác nhau | Đối tượng theo khóa gồm mục liên kết bị gỡ, lệnh/mục bị xóa và quyền bị thu hồi. |
| Show more | Hiện thêm / Xem thêm | Xem thêm | 1 | nhận |  |
| Started | Bắt đầu / Đã bắt đầu / Đã khởi động | Bắt đầu / Đã bắt đầu / Đã khởi động | 0 | bỏ | cột/nhãn thời điểm "Bắt đầu" khác trạng thái "Đã khởi động", "Đã bắt đầu" |
| Unassigned | Chưa giao / Chưa gán | Chưa giao / Chưa gán | 0 | giữ khác nhau | Khóa Jira/TaskPage chỉ việc chưa giao cho người, còn cổng/phím tắt/pty là chưa gán nên giữ hai cách nói. |
| this computer | máy này / máy tính này | máy tính này | 1 | nhận |  |
| unknown | không rõ / không xác định | không rõ | 2 | nhận |  |
| {{count}} needs you | {{count}} cần bạn / {{count}} cần bạn xử lý / {{count}} đang chờ bạn | {{count}} cần bạn xử lý | 2 | nhận |  |
| {{count}} removed | Đã gỡ {{count}} / đã gỡ {{count}} / đã xóa {{count}} | Đã gỡ {{count}} / đã gỡ {{count}} / đã xóa {{count}} | 0 | giữ khác nhau | Khóa summaryRemoved là mảnh tóm tắt cập nhật bộ nhớ viết thường và chỉ mục bộ nhớ bị xóa, khác thông báo gỡ độc lập. |
| Clear filters | Bỏ chọn bộ lọc / Bỏ lọc | Bỏ lọc | 3 | nhận |  |
| Current | Hiện tại / Đang dùng | Hiện tại / Đang dùng | 0 | bỏ | ngôn ngữ "Đang dùng" khác mục "Hiện tại" |
| Image | Hình ảnh / Ảnh | Hình ảnh | 1 | nhận |  |
| Linear issue | Issue Linear / issue Linear | Issue Linear / issue Linear | 0 | bỏ | mảnh câu viết thường "issue Linear", đứng đầu nhãn thì "Issue Linear" |
| Message | Thông điệp / Tin nhắn | Thông điệp / Tin nhắn | 0 | giữ khác nhau | Khóa SourceControl/gitGraph chỉ thông điệp commit, còn native-chat/Slack chỉ tin nhắn nên giữ khác nhau. |
| Show fewer | Hiện ít hơn / Thu gọn / Ẩn bớt | Thu gọn | 3 | nhận |  |
| Status unavailable | Không có thông tin trạng thái / Không có trạng thái / Không rõ trạng thái | Không lấy được trạng thái | 6 | nhận |  |
| Up to date | Đã cập nhật / Đã cập nhật mới nhất | Đã cập nhật mới nhất | 3 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| View | Chế độ xem / Hiển thị / Xem | Chế độ xem / Hiển thị / Xem | 0 | giữ khác nhau | Nút và menu ngữ cảnh là Xem, tiêu đề mục là Hiển thị, còn mục trong menu mức dùng là Chế độ xem. |
| background | chạy nền / chạy nền (background) / nền | chạy nền (background) / nền (background) | 5 | nhận |  |
| {{value0}} of {{value1}} | {{value0}} / {{value1}} / {{value0}}/{{value1}} | {{value0}}/{{value1}} | 1 | nhận |  |
| ,  |  ·  / ,  |  ·  / ,  | 0 | bỏ | khóa nối mệnh đề phải dùng "·" (luật kiểm của gói) |
| Cursor | Con trỏ / Cursor | Con trỏ / Cursor | 0 | giữ khác nhau | Khóa tài khoản/agent/ứng dụng chỉ sản phẩm Cursor, còn ThemeStep/terminal chỉ con trỏ nên giữ khác nhau. |
| Don't show again | Không hiển thị lại / Không hiện lại | Không hiện lại | 2 | nhận |  |
| Home | Home / Màn hình chính / Thư mục chính / Trang chính | Màn hình chính / Thư mục chính / Trang chính | 1 | nhận |  |
| Move | Chuyển / Di chuyển | Chuyển / Di chuyển | 0 | giữ khác nhau | Khóa QuickOpen/palette chỉ di chuyển lựa chọn, còn thư mục/máy chủ MCP/WSL chỉ chuyển đối tượng nên giữ khác nhau. |
| Never | Chưa bao giờ / Không bao giờ | Chưa bao giờ / Không bao giờ | 0 | giữ khác nhau | Khóa automationPageParts ghi lần chạy chưa bao giờ xảy ra, các khóa còn lại là lựa chọn không bao giờ nên giữ khác nhau. |
| Read | Read / Đã đọc / Đọc | Đã đọc / Đọc | 1 | nhận |  |
| Restore | Khôi phục / Khôi phục kích thước | Khôi phục / Khôi phục kích thước | 0 | bỏ | nút thu cửa sổ terminal về đúng cỡ: "Khôi phục kích thước" |
| Setup script | Script setup / Script thiết lập | Script thiết lập | 1 | nhận |  |
| Sign in to Orca | Đăng nhập Orca / Đăng nhập vào Orca | Đăng nhập vào Orca | 4 | nhận |  |
| System default | Mặc định của hệ thống / Mặc định hệ thống | Mặc định hệ thống | 2 | nhận |  |
| Table | Bảng / Dạng bảng | Bảng | 1 | nhận |  |
| Uncommitted changes | Có thay đổi chưa commit / Thay đổi chưa commit | Thay đổi chưa commit | 1 | nhận |  |
| cursor | con trỏ / cursor | con trỏ / cursor | 0 | giữ khác nhau | Khóa tài khoản/menu mở ứng dụng chỉ sản phẩm Cursor, còn tìm kiếm terminal chỉ con trỏ nên giữ khác nhau. |
| idle | không hoạt động / rảnh / đang rảnh | không hoạt động / rảnh / đang rảnh | 0 | bỏ | từ khóa tìm kiếm: "không hoạt động" (workspace) và "rảnh" (agent) là hai khái niệm |
| input | nhập / nhập liệu / đầu vào | nhập liệu / đầu vào | 1 | nhận |  |
| now | bây giờ / hiện tại / vừa xong | bây giờ / hiện tại / vừa xong | 0 | giữ khác nhau | Khóa thời gian tương đối, mốc bây giờ trên thanh mức dùng và trạng thái chủ đề hiện tại khác vai trò. |
| rate limit | giới hạn tốc độ / hạn mức / hạn mức tần suất / hạn mức tốc độ | giới hạn tần suất | 5 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| template | mẫu / ví dụ | mẫu | 1 | nhận |  |
| working | đang chạy / đang làm / đang làm việc | đang chạy / đang làm việc | 2 | nhận |  |
| {{count}} idle | {{count}} rảnh / {{count}} đang rảnh | {{count}} rảnh | 3 | nhận |  |
| {{count}} need you | {{count}} cần bạn / {{count}} cần bạn xử lý / {{count}} mục cần bạn | {{count}} cần bạn xử lý | 2 | nhận |  |
| All time | Mọi lúc / Toàn bộ thời gian | Toàn bộ thời gian | 1 | nhận |  |
| Arguments | Tham số / Đối số | Đối số | 2 | nhận |  |
| Artifacts | Artifact / Artifacts | Artifact | 1 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Bold | In đậm / Đậm | In đậm | 2 | nhận |  |
| Clear all | Bỏ chọn tất cả / Xóa tất cả | Bỏ chọn tất cả / Xóa tất cả | 0 | giữ khác nhau | Khóa markup và hàng đợi tin nhắn xóa nội dung thật, còn khóa nhập chủ đề và bộ lọc chỉ bỏ lựa chọn. |
| Configure mobile emulator support for Orca and coding agents. | Cấu hình hỗ trợ trình giả lập di động cho Orca và agent lập trình. / Cấu hình hỗ trợ trình giả lập di động cho Orca và các agent lập trình. | Cấu hình hỗ trợ trình giả lập di động cho Orca và agent lập trình. | 1 | nhận |  |
| Conversation | Cuộc trò chuyện / Trò chuyện | Cuộc trò chuyện | 2 | nhận |  |
| Enabled | Đang bật / Đã bật | Đã bật | 1 | nhận |  |
| Failed to load check details. | Không thể tải chi tiết check. / Không thể tải chi tiết kiểm tra. / Không thể tải chi tiết lượt kiểm tra. | Không thể tải chi tiết check. | 3 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Italic | In nghiêng / Nghiêng | In nghiêng | 2 | nhận |  |
| Left | Bên trái / Còn lại / Trái | Còn lại / Trái | 1 | nhận |  |
| Linked | Liên kết / Đã liên kết | Đã liên kết | 1 | nhận |  |
| Loading check details… | Đang tải chi tiết check… / Đang tải chi tiết kiểm tra… | Đang tải chi tiết check… | 2 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Mondays at 9 AM | 9:00 sáng thứ Hai hằng tuần / Thứ Hai lúc 9 giờ sáng | Thứ Hai lúc 9 giờ sáng | 1 | nhận |  |
| Monitoring background tasks | Đang theo dõi công việc chạy nền / Đang theo dõi công việc nền | Đang theo dõi công việc chạy nền | 1 | nhận |  |
| Navigate to a directory and click Select to choose it. | Đi tới một thư mục và nhấp Chọn để chọn thư mục đó. / Đi đến một thư mục và nhấn Chọn để chọn thư mục đó. | Đi tới một thư mục và nhấp Chọn để chọn thư mục đó. | 2 | nhận |  |
| Next | Lần tới / Sau / Tiếp | Lần tới / Tiếp | 1 | nhận |  |
| No checks found | Không tìm thấy check / Không tìm thấy check nào | Không tìm thấy check nào | 2 | nhận |  |
| No description provided. | Chưa có mô tả. / Không có mô tả. | Chưa có mô tả. | 1 | nhận |  |
| Onboarding checklist | Danh sách làm quen / Danh sách việc cần làm khi làm quen | Danh sách làm quen | 1 | nhận |  |
| Open System Settings | Mở Cài đặt hệ thống / Mở System Settings | Mở Cài đặt hệ thống | 1 | nhận |  |
| Open in | Mở bằng / Mở trong | Mở bằng | 2 | nhận |  |
| People | Mọi người / Người dùng | Mọi người | 2 | nhận |  |
| Preview unavailable | Không có bản xem trước / Không thể xem trước | Không có bản xem trước | 1 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Source | Mã nguồn / Nguồn | Mã nguồn / Nguồn | 0 | giữ khác nhau | Khóa EditorViewToggle và source control chỉ mã nguồn, các khóa còn lại chỉ nguồn gốc/dữ liệu nên giữ khác nhau. |
| Start | Bắt đầu / Khởi động | Bắt đầu / Khởi động | 0 | giữ khác nhau | Khóa hostOutage.start là khởi động lại host, các khóa còn lại là bắt đầu công việc. |
| Untitled | Chưa đặt tên / Không có tiêu đề | Chưa đặt tên / Không có tiêu đề | 0 | giữ khác nhau | Khóa QuickCommandsPane chỉ lệnh nhanh chưa đặt tên, các khóa còn lại chỉ mục không có tiêu đề. |
| Update Orca on {{host}} to change this setting there. | Cập nhật Orca trên {{host}} để thay đổi cài đặt này ở đó. / Cập nhật Orca trên {{host}} để đổi cài đặt này ở đó. | Cập nhật Orca trên {{host}} để thay đổi cài đặt này ở đó. | 1 | nhận |  |
| Updates | Bản cập nhật / Cập nhật | Bản cập nhật | 2 | nhận |  |
| Weekdays at 9 AM | 9:00 sáng các ngày trong tuần / Các ngày trong tuần lúc 9 giờ sáng / Các ngày trong tuần lúc 9:00 | Các ngày trong tuần lúc 9 giờ sáng | 3 | nhận |  |
| args | args / tham số / đối số | đối số | 3 | nhận |  |
| arguments | tham số / đối số | đối số | 3 | nhận |  |
| check # | check # / kiểm tra # | check # | 2 | nhận |  |
| default | default / mặc định | default / mặc định | 0 | giữ khác nhau | Khóa awsProfilePlaceholder là tên profile AWS mẫu giữ nguyên «default», các khóa tìm kiếm còn lại dịch là mặc định. |
| source | mã nguồn / nguồn | mã nguồn / nguồn | 0 | giữ khác nhau | Khóa markdownSourceKw chỉ mã nguồn Markdown, các khóa còn lại là từ khóa nguồn nói chung. |
| {{count}} failing | {{count}} không đạt / {{count}} thất bại | {{count}} không đạt | 2 | nhận |  |
| {{value0}} working | {{value0}} đang chạy / {{value0}} đang làm | {{value0}} đang chạy / {{value0}} đang làm | 0 | giữ khác nhau | Khóa backgroundTasks đếm công việc nền đang chạy, khóa subagents đếm subagent đang làm việc. |
| + Assignee | + Người phụ trách / + Người được giao | + Người được giao | 1 | nhận |  |
| Action recipes | Công thức hành động / Công thức thao tác | Công thức thao tác | 1 | nhận |  |
| Add WSL distro | Thêm bản phân phối WSL / Thêm distro WSL | Thêm distro WSL | 1 | nhận |  |
| All unsent notes | Mọi ghi chú chưa gửi / Tất cả ghi chú chưa gửi | Tất cả ghi chú chưa gửi | 2 | nhận |  |
| Blue | Xanh dương / Xanh lam | Xanh dương | 1 | nhận |  |
| Built-in | Có sẵn / Tích hợp sẵn | Tích hợp sẵn | 1 | nhận |  |
| Checklist | Danh sách kiểm / Danh sách việc cần làm | Danh sách kiểm tra | 3 | nhận |  |
| Choose the agent and edit the full command input before launch. | Chọn agent và chỉnh sửa toàn bộ lệnh nhập trước khi chạy. / Chọn agent và chỉnh sửa toàn bộ lệnh đầu vào trước khi chạy. / Chọn agent và chỉnh toàn bộ lệnh đầu vào trước khi chạy. | Chọn agent và chỉnh sửa toàn bộ lệnh đầu vào trước khi chạy. | 2 | nhận |  |
| Cleanup | Dọn dẹp / Làm gọn | Dọn dẹp / Làm gọn | 0 | giữ khác nhau | Khóa VM và quản lý tài nguyên là dọn dẹp, còn mục cleanup trong cài đặt giọng nói là làm gọn nội dung. |
| Clear all filters | Bỏ chọn mọi bộ lọc / Bỏ tất cả bộ lọc | Bỏ tất cả bộ lọc | 1 | nhận |  |
| Created {{value0}} | Tạo lúc {{value0}} / Đã tạo {{value0}} | Đã tạo {{value0}} | 1 | nhận |  |
| Cut | Cắt / Đã cắt | Cắt / Đã cắt | 0 | giữ khác nhau | Hai khóa menu là lệnh Cắt, còn khóa toast báo việc cắt phần tử đã hoàn tất. |
| Duplicate | Nhân bản / Trùng lặp | Nhân bản / Trùng lặp | 0 | giữ khác nhau | Khóa trạng thái issue nghĩa là trùng lặp, còn khóa tệp và tab là hành động nhân bản. |
| Enables agents to hand off context and coordinate work through Orca. | Cho phép agent chuyển giao ngữ cảnh và phối hợp công việc qua Orca. / Cho phép các agent chuyển giao ngữ cảnh và phối hợp công việc qua Orca. | Cho phép agent chuyển giao ngữ cảnh và phối hợp công việc qua Orca. | 1 | nhận |  |
| Enter a reviewer | Nhập người review / Nhập reviewer | Nhập người review | 1 | nhận |  |
| Environment | Biến môi trường / Môi trường | Biến môi trường / Môi trường | 0 | giữ khác nhau | Khóa launch.env của MCP chỉ mục biến môi trường, hai khóa còn lại là nhãn môi trường chung. |
| Failed to remove reviewer | Không thể gỡ người review / Không thể gỡ reviewer | Không thể gỡ người review | 1 | nhận |  |
| Failed to request reviewer | Không thể yêu cầu người review / Không thể yêu cầu reviewer | Không thể yêu cầu người review | 1 | nhận |  |
| File Explorer | File Explorer / Trình duyệt tệp | File Explorer / Trình duyệt tệp | 0 | giữ khác nhau | Khóa nhãn trình quản lý tệp cục bộ là tên ứng dụng hệ thống, còn hai khóa phím tắt chỉ tính năng của Orca. |
| Fix | Khắc phục / Sửa lỗi | Khắc phục | 1 | nhận |  |
| Forget key | Quên key / Xóa key | Quên key | 1 | nhận |  |
| Forward | Chuyển tiếp / Tiến tới | Chuyển tiếp / Tiến tới | 0 | giữ khác nhau | Khóa điều hướng trình duyệt là tiến tới, còn khóa bảng cổng là chuyển tiếp cổng. |
| Full Disk Access | Quyền truy cập toàn bộ ổ đĩa / Truy cập toàn bộ ổ đĩa | Truy cập toàn bộ ổ đĩa | 1 | nhận |  |
| Granted | Đã cấp / Đã cấp quyền | Đã cấp quyền | 2 | nhận |  |
| Hide CLI-created | Ẩn mục do CLI tạo / Ẩn workspace do CLI tạo | Ẩn mục do CLI tạo / Ẩn workspace do CLI tạo | 0 | giữ khác nhau | Khóa phạm vi hoạt động ẩn mục chung, còn hai khóa lọc thanh bên ẩn workspace cụ thể. |
| Hide automation-created | Ẩn mục do tự động hóa tạo / Ẩn workspace do tự động hóa tạo | Ẩn mục do tự động hóa tạo / Ẩn workspace do tự động hóa tạo | 0 | giữ khác nhau | Khóa phạm vi hoạt động ẩn mục chung, còn hai khóa lọc thanh bên ẩn workspace cụ thể. |
| Hourly | Hằng giờ / Mỗi giờ | Mỗi giờ | 1 | nhận |  |
| Inline | Gộp dòng / Nội dòng / Nội tuyến | Gộp dòng / Nội dòng | 1 | nhận |  |
| Manage keys | Quản lý key / Quản lý khóa | Quản lý key | 1 | nhận |  |
| Microphone | Micro / Micrô | Micrô | 1 | nhận |  |
| Minimal | Tối giản / Tối thiểu | Tối giản / Tối thiểu | 0 | giữ khác nhau | Khóa composer/thinking chỉ mức suy nghĩ còn worktreeCardStyle chỉ kiểu thẻ giao diện nên hai nghĩa khác nhau. |
| Missing | Bị thiếu / Không tìm thấy / Thiếu | Không tìm thấy / Thiếu | 1 | nhận |  |
| More issue workspace actions | Thêm thao tác workspace cho issue / Thêm thao tác workspace của issue | Thao tác khác cho workspace của issue | 3 | nhận |  |
| More {{value0}} actions | Thêm thao tác cho {{value0}} / Thêm thao tác {{value0}} | Thao tác khác cho {{value0}} | 3 | nhận |  |
| Needs a manual action on GitHub (e.g. approving the run) to unblock merging. | Cần thao tác thủ công trên GitHub (ví dụ duyệt lượt chạy) để có thể merge. / Cần thao tác thủ công trên GitHub (ví dụ: duyệt lượt chạy) để có thể merge. / Cần thao tác thủ công trên GitHub (ví dụ: duyệt lần chạy) để có thể merge. | Cần thao tác thủ công trên GitHub (ví dụ: duyệt lượt chạy) để có thể merge. | 2 | nhận |  |
| Neutral | Trung lập / Trung tính | Trung tính | 2 | nhận |  |
| No broken checks to fix. | Không có check bị lỗi nào cần sửa. / Không có check lỗi nào cần sửa. | Không có check bị lỗi nào cần sửa. | 1 | nhận |  |
| No inline details are available for this check. | Không có chi tiết hiển thị trực tiếp cho check này. / Không có chi tiết hiển thị trực tiếp cho lượt kiểm tra này. / Không có chi tiết trực tiếp cho lượt kiểm tra này. | Không có chi tiết hiển thị trực tiếp cho check này. | 2 | nhận |  |
| No matching reviewers. | Không có người review phù hợp. / Không có reviewer phù hợp. | Không có người review phù hợp. | 1 | nhận |  |
| Open Markdown Preview | Mở bản xem trước Markdown / Mở xem trước Markdown | Mở xem trước Markdown | 1 | nhận |  |
| Open as Folder | Mở dưới dạng thư mục / Mở dạng thư mục | Mở dạng thư mục | 1 | nhận |  |
| Open in apps | Ứng dụng trong menu Mở bằng / Ứng dụng trong menu Mở trong | Ứng dụng trong menu Mở bằng | 1 | nhận |  |
| Open run | Mở lượt chạy / Mở lần chạy | Mở lượt chạy | 2 | nhận |  |
| OpenAI transcription | Chuyển giọng nói thành văn bản OpenAI / Chuyển văn bản OpenAI | Chuyển giọng nói thành văn bản OpenAI | 1 | nhận |  |
| Opened macOS Privacy & Security | Đã mở Privacy & Security của macOS / Đã mở Quyền riêng tư & Bảo mật của macOS | Đã mở Privacy & Security của macOS | 2 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Orca stats plus Claude, Codex, OpenCode, Muse token analytics and Grok subscription usage. | Thống kê Orca cùng phân tích token của Claude, Codex, OpenCode, Muse và mức dùng gói Grok. / Thống kê Orca cùng phân tích token của Claude, Codex, OpenCode, Muse và mức dùng gói đăng ký Grok. | Thống kê Orca cùng phân tích token của Claude, Codex, OpenCode, Muse và mức dùng gói đăng ký Grok. | 2 | nhận |  |
| Orca worktrees only | Chỉ worktree Orca / Chỉ worktree của Orca | Chỉ worktree của Orca | 1 | nhận |  |
| Owner | Chủ sở hữu / Người sở hữu | Chủ sở hữu | 1 | nhận |  |
| Plan | Gói / Kế hoạch | Gói / Kế hoạch | 0 | giữ khác nhau | Khóa Cursor chỉ gói tài khoản, khóa planMode là chế độ lập kế hoạch, khóa notices là danh từ kế hoạch. |
| Previous | Cách cũ / Phiên bản trước / Trước | Cách cũ / Phiên bản trước / Trước | 0 | giữ khác nhau | Khóa plugin xác định phiên bản trước, khóa queueTag chỉ cách xếp hàng đợi cũ, còn khóa còn lại là điều hướng chung. |
| Priority | Mức ưu tiên / Độ ưu tiên | Độ ưu tiên | 1 | nhận |  |
| Publish Branch | Publish nhánh / Xuất bản nhánh | Publish nhánh | 1 | nhận |  |
| Removed | Đã gỡ / Đã xóa | Đã gỡ / Đã xóa | 0 | giữ khác nhau | Workspace và mục bộ nhớ bị loại bỏ hẳn nên là đã xóa, còn công cụ chỉ bị gỡ khỏi danh sách. |
| Replace key | Thay key / Thay khóa | Thay key | 2 | nhận |  |
| Reset to default | Đặt lại mặc định / Đặt lại về mặc định | Đặt lại về mặc định | 1 | nhận |  |
| Resets {{when}} | Làm mới {{when}} / Đặt lại {{when}} | Đặt lại {{when}} | 1 | nhận |  |
| Resolved | Đã giải quyết / Đã xử lý | Đã giải quyết / Đã xử lý | 0 | giữ khác nhau | Khóa xung đột và check chỉ việc đã giải quyết, còn biên nhận trong chat chỉ yêu cầu đã được xử lý. |
| Reviewer removed | Đã gỡ người review / Đã gỡ reviewer | Đã gỡ người review | 1 | nhận |  |
| Reviewer requested | Đã yêu cầu người review / Đã yêu cầu reviewer | Đã yêu cầu người review | 1 | nhận |  |
| Reviewers removed | Đã gỡ các reviewer / Đã gỡ người review | Đã gỡ người review | 1 | nhận |  |
| Right | Bên phải / Phải | Phải | 1 | nhận |  |
| Scheduled | Theo lịch / Đã lên lịch | Theo lịch / Đã lên lịch | 0 | giữ khác nhau | Khóa triggerScheduled chỉ loại kích hoạt theo lịch, hai khóa còn lại chỉ trạng thái đã lên lịch của lượt chạy. |
| Search bots | Tìm bot / Tìm kiếm bot | Tìm kiếm bot | 1 | nhận |  |
| Search workspaces... | Tìm kiếm workspace... / Tìm workspace... | Tìm kiếm workspace... | 1 | nhận |  |
| Searching… | Đang tìm kiếm… / Đang tìm… | Đang tìm kiếm… | 1 | nhận |  |
| Select distro | Chọn bản phân phối / Chọn distro | Chọn distro | 1 | nhận |  |
| Share your skills with an unlisted link. Anyone who has it can install them. | Chia sẻ skill của bạn qua liên kết không công khai. Ai có liên kết đều có thể cài đặt. / Chia sẻ skill qua một liên kết không công khai. Ai có liên kết đều cài đặt được. | Chia sẻ skill qua liên kết không hiện trong danh sách công khai. Ai có liên kết đều cài đặt được. | 3 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Show Source Control AI actions | Hiện thao tác AI cho quản lý mã nguồn / Hiện thao tác AI trong quản lý mã nguồn | Hiện thao tác AI trong quản lý mã nguồn | 1 | nhận |  |
| Started an AI agent for the broken checks. | Đã khởi chạy một agent AI để sửa các check bị lỗi. / Đã khởi động agent AI cho các check bị lỗi. | Đã khởi động agent AI cho các check bị lỗi. | 1 | nhận |  |
| Starting… | Đang bắt đầu… / Đang khởi động… | Đang khởi động… | 1 | nhận |  |
| Test | Kiểm tra / Thử | Kiểm tra / Thử | 0 | giữ khác nhau | Khóa SSH và tích hợp chỉ việc kiểm tra kết nối, còn khóa micTest chỉ việc thử micrô. |
| Type | Gõ / Loại | Gõ / Loại | 0 | giữ khác nhau | Hai khóa là tiêu đề cột loại, còn khóa hình minh họa trình soạn thảo chỉ hành động gõ phím. |
| Unable to read saved Linear login. Reconnect it in Settings. | Không thể đọc thông tin đăng nhập Linear đã lưu. Kết nối lại trong Cài đặt. / Không đọc được thông tin đăng nhập Linear đã lưu. Kết nối lại trong Cài đặt. | Không đọc được thông tin đăng nhập Linear đã lưu. Kết nối lại trong Cài đặt. | 2 | nhận |  |
| Unchanged | Không thay đổi / Không đổi | Không thay đổi | 1 | nhận |  |
| Unknown process | Tiến trình không rõ / Tiến trình không xác định | Tiến trình không xác định | 1 | nhận |  |
| Update all | Cập nhật hết / Cập nhật tất cả | Cập nhật hết / Cập nhật tất cả | 0 | giữ khác nhau | Khóa updateAllNarrow là biến thể cho bề ngang hẹp nên cần bản ngắn hơn. |
| Updated {{time}} | Cập nhật lúc {{time}} / Cập nhật {{time}} | Cập nhật {{time}} | 1 | nhận |  |
| Working… | Đang làm việc… / Đang làm… / Đang xử lý… | Đang làm việc… | 2 | nhận |  |
| You can request up to 15 reviewers | Chỉ có thể yêu cầu tối đa 15 người review / Chỉ có thể yêu cầu tối đa 15 reviewer / Có thể yêu cầu tối đa 15 người review | Có thể yêu cầu tối đa 15 người review | 2 | nhận |  |
| Zoom | Phóng to / Thu phóng | Phóng to / Thu phóng | 0 | bỏ | "Zoom" ở bản đồ dung lượng là phóng to, ở menu là thu phóng |
| active | đang dùng / đang hoạt động | đang dùng / đang hoạt động | 0 | giữ khác nhau | Khóa tìm kiếm trong cài đặt tài khoản chỉ tài khoản đang dùng, còn khóa terminal và đích agent chỉ trạng thái đang hoạt động. |
| auto | tự động / tự động (auto) | tự động (auto) | 2 | nhận |  |
| automations | các tự động hóa / tự động hóa | tự động hóa | 1 | nhận |  |
| bots | bot / bots | bot | 1 | nhận |  |
| cache | bộ nhớ đệm / bộ nhớ đệm (cache) | bộ nhớ đệm (cache) | 2 | nhận |  |
| clipboard | bộ nhớ tạm / bộ nhớ tạm (clipboard) | bộ nhớ tạm (clipboard) | 2 | nhận |  |
| compact | gọn / nén / nén (compact) | gọn (compact) / nén (compact) | 2 | nhận |  |
| copy | sao chép / sao chép (copy) | sao chép (copy) | 2 | nhận |  |
| deploy | deploy / triển khai | deploy / triển khai | 0 | giữ khác nhau | Hai khóa placeholder là tên người dùng SSH mẫu phải giữ nguyên, còn khóa bots là trạng thái chờ triển khai. |
| desktop | màn hình nền / máy tính | máy tính | 1 | nhận |  |
| distro | bản phân phối / distro | bản phân phối | 1 | nhận |  |
| done | xong / đã xong | xong | 1 | nhận |  |
| file explorer | trình duyệt tệp / trình quản lý tệp | trình duyệt tệp | 1 | nhận |  |
| global | global / toàn cục | global / toàn cục | 0 | giữ khác nhau | Khóa vị trí Antigravity là giá trị global giữ nguyên, còn hai khóa tìm kiếm dịch là toàn cục. |
| iphone | iPhone / iphone | iPhone | 2 | nhận |  |
| open | mở / đang mở | mở / đang mở | 1 | nhận |  |
| support | hỗ trợ / ủng hộ | hỗ trợ / ủng hộ | 0 | bỏ | từ khóa "support": hỗ trợ (trợ giúp) và ủng hộ (dự án) |
| updated {{time}} | cập nhật {{time}} / đã cập nhật {{time}} | cập nhật {{time}} | 1 | nhận |  |
| {{count}} added | Đã thêm {{count}} / đã thêm {{count}} | Đã thêm {{count}} / đã thêm {{count}} | 0 | giữ khác nhau | Khóa bots là nhãn độc lập viết hoa, còn summary là mảnh trong câu tóm tắt viết thường. |
| {{count}} changed file | {{count}} tệp thay đổi / {{count}} tệp đã thay đổi | {{count}} tệp đã thay đổi | 1 | nhận |  |
| {{count}} changed files | {{count}} tệp thay đổi / {{count}} tệp đã thay đổi | {{count}} tệp đã thay đổi | 1 | nhận |  |
| {{count}} reset available | Có {{count}} lượt đặt lại / Có {{count}} lượt đặt lại hạn mức | Có {{count}} lượt đặt lại / Có {{count}} lượt đặt lại hạn mức | 0 | giữ khác nhau | Thanh trạng thái cần ngắn, còn chú thích rateLimit nêu rõ đối tượng hạn mức. |
| {{count}} resets available | Có {{count}} lượt đặt lại / Có {{count}} lượt đặt lại hạn mức | Có {{count}} lượt đặt lại / Có {{count}} lượt đặt lại hạn mức | 0 | giữ khác nhau | Thanh trạng thái cần ngắn, còn chú thích rateLimit nêu rõ đối tượng hạn mức. |
| {{count}} shown | Đang hiển thị {{count}} / Đang hiện {{count}} | Đang hiện {{count}} | 1 | nhận |  |
| {{count}} skipped | Bỏ qua {{count}} / {{count}} bị bỏ qua | {{count}} bị bỏ qua | 1 | nhận |  |
| {{count}} updates | {{count}} bản cập nhật / {{count}} cập nhật | {{count}} bản cập nhật / {{count}} cập nhật | 0 | giữ khác nhau | Khóa server và attention là bản cập nhật phần mềm, còn botFold là các mục cập nhật trong chat. |
| {{names}} and {{count}} more | {{names}} và {{count}} bot khác / {{names}} và {{count}} mục khác | {{names}} và {{count}} bot khác / {{names}} và {{count}} mục khác | 0 | giữ khác nhau | Khóa batchMenu xác định đối tượng là bot, hai khóa còn lại chỉ là mục chung. |
| {{value0}} shortcut | Phím tắt {{value0}} / {{value0}} phím tắt | Phím tắt {{value0}} | 1 | nhận |  |
| +{{value0}} more | +{{value0}} khác / +{{value0}} tin nữa | +{{value0}} khác / +{{value0}} tin nữa | 0 | giữ khác nhau | Khóa queuedMessages xác định đối tượng là tin nhắn, khóa còn lại là mục chung. |
| 5-hour reset | lượt đặt lại 5 giờ / Đặt lại 5 giờ | lượt đặt lại 5 giờ / Đặt lại 5 giờ | 0 | giữ khác nhau | Một khóa là tiêu đề, khóa _one là cụm danh từ đếm lượt trong câu nên giữ hai vai trò. |
| Add a persistent machine you can log into over SSH. | Thêm một máy cố định có thể đăng nhập qua SSH. / Thêm một máy cố định mà bạn có thể đăng nhập qua SSH. | Thêm một máy cố định có thể đăng nhập qua SSH. | 1 | nhận |  |
| Adds action recipes for Source Control commit, pull request, branch-name, and fix actions. | Thêm công thức thao tác cho commit, pull request, tên nhánh và sửa lỗi trong quản lý mã nguồn. / Thêm công thức thao tác cho các thao tác commit, pull request, tên nhánh và sửa lỗi trong quản lý mã nguồn. | Thêm công thức thao tác cho commit, pull request, tên nhánh và sửa lỗi trong Quản lý mã nguồn. | 2 | nhận |  |
| Adjust normal, fast and full-screen terminal scrolling. | Điều chỉnh tốc độ cuộn terminal thường, nhanh và toàn màn hình. / Điều chỉnh tốc độ cuộn terminal ở chế độ thường, nhanh và toàn màn hình. | Điều chỉnh tốc độ cuộn terminal ở chế độ thường, nhanh và toàn màn hình. | 1 | nhận |  |
| Agent, CLI arguments, and command template used by each Source Control AI button. | Agent, tham số CLI và mẫu lệnh mà mỗi nút AI trong quản lý mã nguồn sử dụng. / Agent, đối số CLI và mẫu lệnh dùng cho từng nút AI trong Quản lý mã nguồn. | Agent, đối số CLI và mẫu lệnh dùng cho từng nút AI trong Quản lý mã nguồn. | 1 | nhận |  |
| Allow clipboard writes (OSC 52) | Cho phép ghi vào bộ nhớ tạm (OSC 52) / Cho phép ghi vào clipboard (OSC 52) | Cho phép ghi vào bộ nhớ tạm (OSC 52) | 1 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Always | Luôn bật / Luôn luôn | Luôn bật / Luôn luôn | 0 | bỏ | chế độ "Luôn bật" (tắt/tự động/bật) khác trạng từ "Luôn luôn" |
| Annotate | Chú giải / Chú thích | Chú thích | 1 | nhận |  |
| Anyone who can ask {{bot}} can use it | Ai có thể hỏi {{bot}} đều dùng được / Ai hỏi được {{bot}} đều dùng được | Ai có thể hỏi {{bot}} đều dùng được | 1 | nhận |  |
| Appears in the Dock and window switcher. | Hiển thị trong Dock và trình chuyển cửa sổ. / Hiển thị trên Dock và trình chuyển cửa sổ. | Hiển thị trong Dock và trình chuyển cửa sổ. | 1 | nhận |  |
| Applies to editors, diffs and Markdown code. Leave blank to use the terminal font. | Áp dụng cho trình soạn thảo, diff và mã Markdown. Để trống để dùng phông chữ terminal. / Áp dụng cho trình soạn thảo, diff và mã trong Markdown. Để trống để dùng phông chữ terminal. | Áp dụng cho trình soạn thảo, diff và mã Markdown. Để trống để dùng phông chữ terminal. | 1 | nhận |  |
| Ask every time | Hỏi mỗi lần / Luôn hỏi | Hỏi mỗi lần | 1 | nhận |  |
| Ask which bot | Hỏi chọn bot nào / Hỏi dùng bot nào | Hỏi chọn bot nào | 1 | nhận |  |
| Automation run | Lượt chạy tự động hóa / Lần chạy tự động hóa | Lượt chạy tự động hóa | 1 | nhận |  |
| Available | Có sẵn / Khả dụng | Có sẵn | 1 | nhận |  |
| Back to projects | Quay lại danh sách dự án / Quay lại dự án | Quay lại danh sách dự án | 1 | nhận |  |
| Background opacity | Độ mờ đục của nền / Độ mờ đục nền | Độ mờ đục của nền | 1 | nhận |  |
| Behind | Bị tụt sau / Chậm hơn nhánh gốc | Chậm hơn nhánh gốc | 1 | nhận |  |
| Bots on another computer's WSL host can only be in a group with bots on that same host. | Bot trên máy chủ WSL của máy tính khác chỉ có thể ở chung nhóm với các bot trên cùng máy chủ đó. / Bot trên máy chủ WSL của một máy tính khác chỉ có thể ở chung nhóm với các bot trên cùng máy chủ đó. | Bot trên máy chủ WSL của máy tính khác chỉ có thể ở chung nhóm với các bot trên cùng máy chủ đó. | 1 | nhận |  |
| Branch name command template | Mẫu lệnh tạo tên nhánh / Mẫu lệnh đặt tên nhánh | Mẫu lệnh tạo tên nhánh | 1 | nhận |  |
| Browsing through {{value0}} | Duyệt web qua {{value0}} / Đang duyệt web qua {{value0}} | Đang duyệt web qua {{value0}} | 1 | nhận |  |
| CLI arguments | Tham số CLI / Đối số CLI | Đối số CLI | 1 | nhận |  |
| Catalog | Catalog / Danh mục | Danh mục | 1 | nhận |  |
| Changes requested | Yêu cầu thay đổi / Đã yêu cầu thay đổi | Yêu cầu thay đổi | 1 | nhận |  |
| Chat UI | Giao diện chat / Giao diện trò chuyện | Giao diện trò chuyện | 1 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Checks failed | Check không đạt / Check thất bại | Check không đạt | 1 | nhận |  |
| Choose PROJ-123 or proj-123 in suggested workspace and branch names. Existing and manually entered names stay unchanged. | Chọn PROJ-123 hoặc proj-123 trong tên workspace và tên nhánh được gợi ý. Các tên đã có và tên nhập thủ công không thay đổi. / Chọn PROJ-123 hoặc proj-123 trong tên workspace và tên nhánh được gợi ý. Tên hiện có và tên nhập thủ công không đổi. | Chọn PROJ-123 hoặc proj-123 trong tên workspace và tên nhánh được gợi ý. Tên hiện có và tên nhập thủ công không đổi. | 1 | nhận |  |
| Choose a WSL distro before projects can inherit WSL. | Chọn một bản phân phối WSL để các dự án có thể dùng WSL. / Chọn một distro WSL để các dự án có thể kế thừa WSL. | Chọn một distro WSL để các dự án có thể kế thừa WSL. | 1 | nhận |  |
| Choose the default behavior when a setup script is available. | Chọn hành vi mặc định khi có script setup. / Chọn hành vi mặc định khi có sẵn script setup. | Chọn hành vi mặc định khi có sẵn script setup. | 1 | nhận |  |
| Choose whether this project runs on Windows or WSL. | Chọn chạy dự án này trên Windows hay WSL. / Chọn dự án này chạy trên Windows hay WSL. | Chọn dự án này chạy trên Windows hay WSL. | 1 | nhận |  |
| Choose who handles a shortcut when both Orca and the terminal use it. | Chọn bên xử lý phím tắt khi cả Orca và terminal cùng dùng phím đó. / Chọn bên xử lý phím tắt khi cả Orca và terminal đều dùng nó. | Chọn bên xử lý phím tắt khi cả Orca và terminal cùng dùng phím tắt đó. | 2 | nhận |  |
| Claude usage is unavailable right now. | Hiện không có dữ liệu mức dùng Claude. / Hiện không xem được mức dùng Claude. | Hiện không xem được mức dùng Claude. | 1 | nhận |  |
| Cleaning up… | Đang chỉnh sửa văn bản… / Đang chỉnh sửa… | Đang chỉnh sửa… | 1 | nhận |  |
| Close the window to keep Orca running in the tray. On Linux without a detected tray, Orca minimizes. | Đóng cửa sổ để Orca tiếp tục chạy trong khay hệ thống. Trên Linux không phát hiện được khay, Orca sẽ thu nhỏ. / Đóng cửa sổ để Orca tiếp tục chạy trong khay hệ thống. Trên Linux nếu không phát hiện khay, Orca sẽ thu nhỏ. | Đóng cửa sổ để Orca tiếp tục chạy trong khay hệ thống. Trên Linux nếu không phát hiện khay, Orca sẽ thu nhỏ. | 1 | nhận |  |
| Compare commits against the repository default or the branch’s upstream. If there’s no upstream, use the repository default. Override per worktree in Git. PR and rebase targets stay unchanged. | So sánh commit với nhánh mặc định của repo hoặc nhánh upstream của nhánh hiện tại. Nếu không có upstream, dùng nhánh mặc định của repo. Có thể ghi đè cho từng worktree trong Git. Đích của PR và rebase không thay đổi. / So sánh commit với nhánh mặc định của repo hoặc upstream của nhánh. Nếu không có upstream, dùng nhánh mặc định của repo. Ghi đè cho từng worktree trong Git. Đích PR và rebase không đổi. | So sánh commit với nhánh mặc định của repo hoặc upstream của nhánh. Nếu không có upstream, dùng nhánh mặc định của repo. Ghi đè cho từng worktree trong Git. Đích PR và rebase không đổi. | 1 | nhận |  |
| Connect GitHub, GitLab, Linear, and source-hosting services. | Kết nối GitHub, GitLab, Linear và các dịch vụ lưu trữ mã nguồn. / Kết nối GitHub, GitLab, Linear và dịch vụ lưu trữ mã nguồn. | Kết nối GitHub, GitLab, Linear và các dịch vụ lưu trữ mã nguồn. | 1 | nhận |  |
| Connect providers, install the Linear skill, and choose what appears in Tasks. | Kết nối nhà cung cấp, cài skill Linear và chọn nội dung hiển thị trong Công việc. / Kết nối nhà cung cấp, cài đặt skill Linear và chọn nội dung hiển thị trong Công việc. | Kết nối nhà cung cấp, cài đặt skill Linear và chọn nội dung hiển thị trong Công việc. | 1 | nhận |  |
| Copy failed | Không thể sao chép / Sao chép thất bại | Sao chép thất bại | 1 | nhận |  |
| Copy key | Sao chép khóa / Sao chép mã issue | Sao chép khóa / Sao chép mã issue | 0 | giữ khác nhau | Khóa Jira chỉ mã issue, khóa webhook chỉ khóa bí mật, hai đối tượng khác nhau. |
| Could not run the plugin command. | Không thể chạy lệnh của plugin. / Không thể chạy lệnh plugin. | Không thể chạy lệnh plugin. | 1 | nhận |  |
| Couldn't verify which host owns this file. Reopen the file and try again. | Không thể xác minh máy chủ nào sở hữu tệp này. Mở lại tệp rồi thử lại. / Không thể xác minh máy nào sở hữu tệp này. Mở lại tệp và thử lại. | Không thể xác minh máy nào sở hữu tệp này. Mở lại tệp và thử lại. | 1 | nhận |  |
| Create a group and move this project into it. | Tạo một nhóm và chuyển dự án này vào đó. / Tạo nhóm và chuyển dự án này vào đó. | Tạo nhóm và chuyển dự án này vào đó. | 1 | nhận |  |
| Create workspaces inside a repo-named subfolder. | Tạo workspace trong thư mục con mang tên repo. / Tạo workspace trong thư mục con đặt theo tên repo. | Tạo workspace trong thư mục con đặt theo tên repo. | 1 | nhận |  |
| Created | Ngày tạo / Đã tạo | Ngày tạo / Đã tạo | 0 | giữ khác nhau | Khóa bảng AiVault là nhãn trường thời gian tạo, khóa bot là trạng thái đã tạo xong. |
| Current GitLab CLI REST rate-limit headers when available. | Giới hạn tốc độ REST hiện tại của GitLab CLI (theo header) khi có. / Header giới hạn tốc độ REST hiện tại của GitLab CLI (khi có). | Header giới hạn tần suất REST hiện tại của GitLab CLI (khi có). | 2 | sửa khác đề xuất |  |
| Cursor opacity | Độ mờ con trỏ / Độ mờ đục con trỏ | Độ mờ con trỏ | 1 | nhận |  |
| Cursor shape | Hình dạng con trỏ / Kiểu con trỏ | Hình dạng con trỏ | 1 | nhận |  |
| Daily usage | Mức dùng hằng ngày / Mức dùng theo ngày | Mức dùng theo ngày | 1 | nhận |  |
| Default comparison base | Gốc so sánh mặc định / Mốc so sánh mặc định | Mốc so sánh mặc định | 1 | sửa khác đề xuất | thống nhất thêm |
| Default cursor appearance for Orca terminal panes. | Giao diện con trỏ mặc định cho các ô terminal của Orca. / Kiểu con trỏ mặc định cho các ô terminal của Orca. | Giao diện con trỏ mặc định cho các ô terminal của Orca. | 1 | nhận |  |
| Default terminal font size for new panes and live updates. | Cỡ chữ mặc định của terminal cho ô mới và cập nhật trực tiếp. / Cỡ chữ mặc định của terminal cho ô mới và khi cập nhật trực tiếp. | Cỡ chữ mặc định của terminal cho ô mới và cập nhật trực tiếp. | 1 | nhận |  |
| Default zoom | Mức thu phóng mặc định / Thu phóng mặc định | Thu phóng mặc định | 1 | nhận |  |
| Delivered | Đã chuyển / Đã gửi tới | Đã chuyển / Đã gửi tới | 0 | giữ khác nhau | Một khóa là trạng thái chuyển webhook, khóa kia là trạng thái tin nhắn đã tới nơi. |
| Dev-only tools for exercising UI states. | Công cụ chỉ dành cho dev để thử các trạng thái giao diện. / Công cụ chỉ dành cho phát triển để thử các trạng thái giao diện. | Công cụ chỉ dành cho phát triển để thử các trạng thái giao diện. | 1 | nhận |  |
| Dictate into any pane | Nhập bằng giọng nói vào bất kỳ ô nào / Đọc chính tả vào bất kỳ ô nào | Nhập bằng giọng nói vào bất kỳ ô nào | 1 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Dim panes that don’t have focus. | Làm mờ các ô không được chọn. / Làm mờ các ô không được focus. | Làm mờ các ô không được chọn. | 1 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Discard unsaved changes? | Bỏ các thay đổi chưa lưu? / Hủy các thay đổi chưa lưu? | Bỏ các thay đổi chưa lưu? | 1 | nhận |  |
| Does | Làm gì / Thực hiện | Làm gì | 1 | nhận |  |
| Draft by default | Mặc định là bản nháp / Mặc định là nháp | Mặc định là bản nháp | 1 | nhận |  |
| Draft review | Review bản nháp / Review nháp | Review bản nháp | 1 | nhận |  |
| Drop path list is too large. | Danh sách đường dẫn thả quá lớn. / Danh sách đường dẫn thả vào quá lớn. | Danh sách đường dẫn thả vào quá lớn. | 1 | nhận |  |
| Edited | Đã chỉnh sửa / Đã sửa | Đã chỉnh sửa | 1 | nhận |  |
| Est. API-equivalent cost | Chi phí ước tính theo giá API / Chi phí ước tính tương đương API | Chi phí ước tính tương đương API | 1 | nhận |  |
| Every 7 days | 7 ngày một lần / Mỗi 7 ngày | Mỗi 7 ngày | 1 | nhận |  |
| Every 7 days after {{time}} | 7 ngày một lần sau {{time}} / Mỗi 7 ngày sau {{time}} | Mỗi 7 ngày sau {{time}} | 1 | nhận |  |
| Every day | Hằng ngày / Mỗi ngày | Mỗi ngày | 1 | nhận |  |
| Every day after {{time}} | Hằng ngày sau {{time}} / Mỗi ngày sau {{time}} | Mỗi ngày sau {{time}} | 1 | nhận |  |
| Example | Mẫu / Ví dụ | Ví dụ | 1 | nhận |  |
| Expand image | Phóng to hình ảnh / Phóng to ảnh | Phóng to ảnh | 1 | nhận |  |
| Fable reset | lượt đặt lại Fable / Đặt lại Fable | lượt đặt lại Fable / Đặt lại Fable | 0 | giữ khác nhau | Khóa Title là tiêu đề viết hoa, khóa _one là mảnh đếm số lượt viết thường ghép vào câu. |
| Failed to post reply. | Không thể đăng phản hồi. / Không thể đăng trả lời. | Không thể đăng trả lời. | 1 | nhận |  |
| Fetch | Fetch / Lấy | Fetch | 1 | nhận |  |
| Find any past conversation by what was said in it, then pick up where the agent left off. | Tìm bất kỳ cuộc trò chuyện nào trước đây theo nội dung đã trao đổi, rồi tiếp tục từ chỗ agent dừng lại. / Tìm lại mọi cuộc trò chuyện cũ theo nội dung đã nói, rồi tiếp tục từ chỗ agent dừng lại. | Tìm bất kỳ cuộc trò chuyện cũ nào theo nội dung đã nói, rồi tiếp tục từ chỗ agent dừng lại. | 2 | nhận |  |
| Finish the core workflows that make Orca useful for parallel agent work. | Hoàn tất các quy trình cốt lõi giúp Orca hữu ích khi chạy agent song song. / Hoàn tất các quy trình cốt lõi giúp Orca hữu ích khi làm việc song song với agent. | Hoàn tất các quy trình cốt lõi giúp Orca hữu ích khi chạy agent song song. | 1 | nhận |  |
| Finished | Hoàn tất / Đã xong | Hoàn tất | 1 | nhận |  |
| Font ligatures | Chữ ghép của phông / Ligature phông chữ | Chữ ghép phông chữ | 2 | nhận |  |
| Fridays at 4 PM | 4:00 chiều thứ Sáu hằng tuần / Thứ Sáu lúc 16:00 | Thứ Sáu lúc 16:00 | 1 | nhận |  |
| Full | Toàn bộ / Đầy đủ | Đầy đủ | 1 | nhận |  |
| GitHub avatar | Avatar GitHub / Ảnh đại diện GitHub | Ảnh đại diện GitHub | 1 | nhận |  |
| GitHub issue | Issue GitHub / issue GitHub | Issue GitHub / issue GitHub | 0 | giữ khác nhau | Khóa waitingOn là mảnh viết thường ghép sau trạng thái chờ, khóa kind là nhãn loại liên kết viết hoa. |
| Go to file | Đi đến tệp / Đến tệp | Đi đến tệp | 1 | nhận |  |
| Google verification help | Trợ giúp xác minh Google / Trợ giúp xác minh của Google | Trợ giúp xác minh Google | 1 | nhận |  |
| Grab | Chụp / Lấy | Chụp / Lấy | 0 | bỏ | nút lấy phần tử ("Lấy") và hộp xác nhận ảnh chụp ("Chụp") |
| Green | Xanh lá / Xanh lục | Xanh lá | 1 | nhận |  |
| Group | Nhóm / Nhóm theo | Nhóm / Nhóm theo | 0 | giữ khác nhau | Khóa controls là nhãn điều khiển nhóm theo tiêu chí, khóa groupTag là thẻ danh từ chỉ nhóm người. |
| Here, Fridays at 4 PM | Tại đây, 4:00 chiều thứ Sáu hằng tuần / Tại đây, thứ Sáu lúc 16:00 | Tại đây, thứ Sáu lúc 16:00 | 1 | nhận |  |
| Here, Mondays at 9 AM | Tại đây, 9:00 sáng thứ Hai hằng tuần / Tại đây, thứ Hai lúc 9 giờ sáng | Tại đây, thứ Hai lúc 9:00 | 2 | nhận |  |
| Here, weekdays at 9 AM | Tại đây, 9:00 sáng các ngày trong tuần / Tại đây, các ngày trong tuần lúc 9:00 | Tại đây, các ngày trong tuần lúc 9:00 | 1 | nhận |  |
| Hidden | Đã ẩn / Ẩn | Đã ẩn / Ẩn | 0 | giữ khác nhau | Khóa cài đặt là giá trị tùy chọn ẩn, khóa hiddenLabel là nhãn trạng thái đã ẩn của tab. |
| Hide detached HEAD | Ẩn HEAD tách rời / Ẩn detached HEAD | Ẩn detached HEAD | 1 | nhận |  |
| Horizontal padding | Khoảng đệm ngang / Lề ngang | Khoảng đệm ngang | 1 | nhận |  |
| Hosted-review creation defaults | Mặc định khi tạo PR/MR / Mặc định khi tạo review trên nền tảng lưu trữ | Mặc định khi tạo PR/MR | 1 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Icon bar on the left edge for switching between workspaces and other pages. | Thanh biểu tượng ở cạnh trái để chuyển giữa các workspace và các trang khác. / Thanh biểu tượng ở mép trái để chuyển giữa các workspace và các trang khác. | Thanh biểu tượng ở mép trái để chuyển giữa các workspace và các trang khác. | 1 | nhận |  |
| Identity | Danh tính / Nhận diện | Danh tính / Nhận diện | 0 | giữ khác nhau | Khóa repo chỉ phần nhận diện của repo, khóa bots.new chỉ danh tính của bot mới. |
| Ignored | Bỏ qua / Đã bỏ qua | Đã bỏ qua | 1 | nhận |  |
| Image unavailable | Không có ảnh / Không thể hiển thị hình ảnh | Ảnh không khả dụng | 2 | nhận |  |
| Import cookies from Chrome, Edge, or other browsers so agents can reuse your logins. | Nhập cookie từ Chrome, Edge hoặc trình duyệt khác để agent dùng lại các lần đăng nhập của bạn. / Nhập cookie từ Chrome, Edge hoặc trình duyệt khác để agent dùng lại các phiên đăng nhập của bạn. | Nhập cookie từ Chrome, Edge hoặc trình duyệt khác để agent dùng lại các phiên đăng nhập của bạn. | 1 | nhận |  |
| Inactive pane opacity | Độ mờ ô không hoạt động / Độ mờ đục ô không hoạt động | Độ mờ ô không hoạt động | 1 | nhận |  |
| Install CLI & Skills | Cài đặt CLI & skill / Cài đặt CLI và skill | Cài đặt CLI và skill | 1 | nhận |  |
| Install the Browser Use skill so agents can operate Orca's browser. | Cài đặt skill Browser Use để agent có thể điều khiển trình duyệt của Orca. / Cài đặt skill Browser Use để agent điều khiển trình duyệt của Orca. | Cài đặt skill Browser Use để agent điều khiển trình duyệt của Orca. | 1 | nhận |  |
| Jira issue key case | Kiểu chữ của mã issue Jira / Kiểu chữ hoa/thường của khóa issue Jira | Kiểu chữ hoa/thường của mã issue Jira | 2 | nhận |  |
| Jump to Worktree | Chuyển đến worktree / Đi tới worktree | Chuyển đến worktree | 1 | nhận |  |
| Jump to a worktree with <shortcut> | Chuyển nhanh đến worktree bằng <shortcut> / Chuyển đến worktree bằng <shortcut> | Chuyển đến worktree bằng <shortcut> | 1 | nhận |  |
| Jump to workspace | Chuyển đến workspace / Đi tới workspace | Chuyển đến workspace | 1 | nhận |  |
| Keep editing | Tiếp tục chỉnh sửa / Tiếp tục sửa | Tiếp tục chỉnh sửa | 1 | nhận |  |
| Keyboard shortcuts | Phím tắt / Phím tắt bàn phím | Phím tắt | 1 | nhận |  |
| Last known usage — the latest refresh failed: {{reason}} | Mức dùng ghi nhận gần nhất — lần làm mới mới nhất thất bại: {{reason}} / Mức dùng gần nhất đã biết — lần làm mới mới nhất thất bại: {{reason}} | Mức dùng ghi nhận gần nhất — lần làm mới mới nhất thất bại: {{reason}} | 1 | nhận |  |
| Lead | Người phụ trách / Phụ trách | Người phụ trách | 1 | nhận |  |
| Leave blank to open an empty tab. | Để trống để mở tab trắng. / Để trống để mở tab trống. | Để trống để mở tab trống. | 1 | nhận |  |
| Let agents on {{server}} message bots here? | Cho phép agent trên {{server}} nhắn tin cho bot ở đây? / Cho phép agent trên {{server}} nhắn tin cho các bot ở đây? | Cho phép agent trên {{server}} nhắn tin cho các bot ở đây? | 1 | nhận |  |
| Link routing | Điều hướng liên kết / Định tuyến liên kết | Định tuyến liên kết | 1 | nhận |  |
| Listens while {{host}} is awake. | Lắng nghe khi {{host}} đang thức. / Nghe khi {{host}} đang thức. | Lắng nghe khi {{host}} đang thức. | 1 | nhận |  |
| Listens while {{host}} is running. | Lắng nghe khi {{host}} đang chạy. / Nghe khi {{host}} đang chạy. | Lắng nghe khi {{host}} đang chạy. | 1 | nhận |  |
| Localhost worktree labels | Nhãn localhost theo worktree / Nhãn worktree cho localhost | Nhãn localhost theo worktree | 1 | nhận |  |
| Make the selected cursor shape blink. | Làm kiểu con trỏ đã chọn nhấp nháy. / Làm nhấp nháy kiểu con trỏ đã chọn. | Làm nhấp nháy kiểu con trỏ đã chọn. | 1 | nhận |  |
| Middle-click paste from selection | Nhấn chuột giữa để dán vùng chọn / Nhấp chuột giữa để dán vùng chọn | Nhấp chuột giữa để dán vùng chọn | 1 | nhận |  |
| Minimize to tray on close | Thu nhỏ xuống khay hệ thống khi đóng / Thu nhỏ xuống khay khi đóng | Thu nhỏ xuống khay hệ thống khi đóng | 1 | nhận |  |
| Monitoring | Giám sát / Đang theo dõi | Giám sát / Đang theo dõi | 0 | giữ khác nhau | Một khóa là tên danh mục, khóa còn lại là nhãn trạng thái trên thẻ thanh bên. |
| More PR actions | Thêm thao tác PR / Thêm thao tác với PR | Thao tác khác với PR | 2 | nhận |  |
| More options | Các tùy chọn khác / Thêm tùy chọn | Các tùy chọn khác | 1 | sửa khác đề xuất | thống nhất thêm |
| Mute while focused | Tắt tiếng khi cửa sổ đang được chọn / Tắt tiếng khi đang tập trung | Tắt tiếng khi cửa sổ đang được chọn | 1 | nhận |  |
| Native | Gốc / Gốc của hệ thống | Gốc / Gốc của hệ thống | 0 | bỏ | phông chữ "Gốc của hệ thống" khác user agent "Gốc" |
| Needs permission | Cần cấp quyền / Cần quyền | Cần cấp quyền | 1 | nhận |  |
| New features that are still taking shape. Give them a try. | Các tính năng mới vẫn đang được hoàn thiện. Dùng thử ngay. / Tính năng mới vẫn đang hoàn thiện. Dùng thử ngay. | Tính năng mới vẫn đang hoàn thiện. Dùng thử ngay. | 1 | nhận |  |
| New group from project | Nhóm mới từ dự án / Tạo nhóm mới từ dự án | Tạo nhóm mới từ dự án | 1 | nhận |  |
| No | Không / Không tìm thấy tự động hóa | Không / Không tìm thấy tự động hóa | 0 | bỏ | "No" là mảnh câu ghép "No OpenClaw jobs found" |
| No PR | Chưa có PR / Không có PR | Chưa có PR | 1 | sửa khác đề xuất | thống nhất thêm |
| No activity yet. | Chưa có hoạt động nào. / Chưa có hoạt động. | Chưa có hoạt động nào. | 1 | nhận |  |
| No details are available for this check. | Không có chi tiết cho check này. / Không có thông tin chi tiết cho lượt kiểm tra này. | Không có chi tiết cho check này. | 1 | nhận |  |
| No enabled agents were detected on this workspace host. | Không phát hiện agent nào đã bật trên máy chủ của workspace này. / Không tìm thấy agent nào đang bật trên máy chủ của workspace này. | Không tìm thấy agent nào đang bật trên máy chủ của workspace này. | 1 | nhận |  |
| No grace | Không có thời gian chờ / Không có thời gian chờ bù | Không có thời gian chờ bù | 1 | nhận |  |
| No matches. | Không có kết quả phù hợp. / Không có kết quả. | Không có kết quả. | 1 | nhận |  |
| No matching hosts | Không có máy chủ khớp / Không có máy chủ phù hợp | Không có máy chủ phù hợp | 1 | nhận |  |
| No matching projects | Không có dự án khớp / Không có dự án phù hợp | Không có dự án phù hợp | 1 | nhận |  |
| No matching skills | Không có skill nào khớp / Không có skill phù hợp | Không có skill phù hợp | 1 | nhận |  |
| No pairing code available | Hiện không có mã ghép nối / Không có mã ghép nối | Hiện không có mã ghép nối | 1 | sửa khác đề xuất | thống nhất thêm |
| No runs yet | Chưa có lượt chạy nào / Chưa có lần chạy nào | Chưa có lượt chạy nào | 1 | nhận |  |
| None (standalone) | Không (độc lập) / Không có (độc lập) | Không có (độc lập) | 1 | nhận |  |
| Not started | Chưa bắt đầu / Chưa khởi động | Chưa bắt đầu / Chưa khởi động | 0 | giữ khác nhau | Nhóm bot là công việc chưa bắt đầu, còn MCP là tiến trình chưa khởi động. |
| Notification playground | Khu thử nghiệm thông báo / Khu thử thông báo | Khu thử nghiệm thông báo | 1 | nhận |  |
| OS-backed encryption is unavailable. | Không có mã hóa do hệ điều hành cung cấp. / Mã hóa do hệ điều hành cung cấp hiện không dùng được. | Mã hóa do hệ điều hành cung cấp hiện không dùng được. | 1 | sửa khác đề xuất | thống nhất thêm |
| Only you | Chỉ bạn / Chỉ mình bạn | Chỉ bạn | 1 | nhận |  |
| Open hosted review after creation | Mở PR/MR sau khi tạo / Mở review trên nền tảng lưu trữ sau khi tạo | Mở PR/MR sau khi tạo | 1 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Open pull request | Mở pull request / Pull request đang mở | Mở pull request / Pull request đang mở | 0 | giữ khác nhau | Khóa openPrBlocker nêu lý do chặn dọn workspace (trạng thái), còn openAction là hành động mở pull request. |
| Optional workspace ID override if the automatic lookup fails. | ID workspace ghi đè (tùy chọn) nếu tự động tra cứu thất bại. / ID workspace ghi đè tùy chọn, dùng khi tự động tìm thất bại. | ID workspace ghi đè (tùy chọn) nếu tự động tra cứu thất bại. | 1 | nhận |  |
| Orca not installed | Chưa cài Orca / Chưa cài đặt Orca | Chưa cài Orca | 1 | nhận |  |
| Override whether worktrees created outside Orca appear for this project. | Ghi đè việc có hiển thị các worktree tạo bên ngoài Orca cho dự án này hay không. / Ghi đè việc có hiển thị worktree tạo bên ngoài Orca cho dự án này hay không. | Ghi đè việc có hiển thị các worktree tạo bên ngoài Orca cho dự án này hay không. | 1 | nhận |  |
| Paths to materialize from the primary checkout into newly created worktrees. | Các đường dẫn sẽ được đưa từ bản checkout chính vào các worktree mới tạo. / Các đường dẫn được tạo từ bản checkout chính vào các worktree mới tạo. | Các đường dẫn cần tạo trong worktree mới, lấy từ bản checkout chính. | 2 | nhận |  |
| Permission denied. | Bị từ chối quyền. / Không có quyền. | Bị từ chối quyền. | 1 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| Plan usage | Mức dùng của gói / Mức dùng gói | Mức dùng gói | 1 | nhận |  |
| Preferred presentation format for showing git diffs by default. | Định dạng hiển thị diff git mặc định. / Định dạng hiển thị mặc định cho diff git. | Định dạng hiển thị diff git mặc định. | 1 | nhận |  |
| Privacy & telemetry | Quyền riêng tư & telemetry / Quyền riêng tư và telemetry | Quyền riêng tư và telemetry | 1 | nhận |  |
| Project already added | Dự án đã được thêm / Dự án đã được thêm trước đó | Dự án đã được thêm | 1 | nhận |  |
| Project on this host | Dự án trên máy chủ này / Dự án trên máy này | Dự án trên máy chủ này / Dự án trên máy này | 0 | giữ khác nhau | Khóa settingOwnership nói host nói chung, còn localHostProject chỉ rõ host cục bộ nên «máy này» đúng ngữ cảnh hơn. |
| Project-specific directory for new worktrees. | Thư mục riêng của dự án cho các worktree mới. / Thư mục riêng của dự án dành cho worktree mới. | Thư mục riêng của dự án cho các worktree mới. | 1 | nhận |  |
| Projects in {{distro}} opened from Windows are offline. Move them to the {{distro}} host, or remove them from Orca. | Các dự án trong {{distro}} mở từ Windows đang ngoại tuyến. Chuyển chúng sang máy chủ {{distro}}, hoặc gỡ khỏi Orca. / Các dự án trong {{distro}} được mở từ Windows đang ngoại tuyến. Chuyển chúng sang máy chủ {{distro}}, hoặc gỡ chúng khỏi Orca. | Các dự án trong {{distro}} được mở từ Windows đang ngoại tuyến. Chuyển chúng sang máy chủ {{distro}}, hoặc gỡ chúng khỏi Orca. | 1 | nhận |  |
| Prompt cache timer | Bộ hẹn giờ bộ nhớ đệm prompt / Bộ đếm giờ bộ nhớ đệm prompt | Bộ hẹn giờ bộ nhớ đệm prompt | 1 | nhận |  |
| Provisioning | Đang cấp phát / Đang khởi tạo | Đang cấp phát | 1 | nhận |  |
| Pull first | Cần pull trước / Pull trước | Cần pull trước / Pull trước | 0 | giữ khác nhau | Khóa blockedPullFirst là mục hành động khi bị chặn, còn statusPullFirst là dòng trạng thái nên cần «Cần». |
| Put idle agents to sleep | Cho agent đang rảnh ngủ / Cho agent đang rảnh ngủ đông | Cho agent đang rảnh ngủ đông | 1 | nhận |  |
| Recently edited these files | Gần đây đã sửa các tệp này / Mới chỉnh sửa các tệp này | Gần đây đã sửa các tệp này | 1 | nhận |  |
| Remote | Remote / Từ xa | Remote / Từ xa | 0 | giữ khác nhau | Khóa dashboard là nhãn tính từ chỉ chạy từ xa, còn defaultRemoteLabel là nhãn tên mặc định nên giữ «Remote». |
| Repair | Sửa / Sửa chữa | Sửa | 1 | nhận |  |
| Replaced · Your copy was saved as a backup | Đã thay thế · Bản của bạn đã được lưu thành bản sao lưu / Đã thay thế · Bản sao của bạn đã được lưu làm bản sao lưu | Đã thay thế · Bản của bạn đã được lưu thành bản sao lưu | 1 | nhận |  |
| Repository root | Gốc repo / Thư mục gốc của repo | Thư mục gốc của repo | 1 | nhận |  |
| Reset didn't finish. Retry won't use a second reset | Đặt lại chưa hoàn tất. Thử lại sẽ không dùng thêm lượt đặt lại / Đặt lại chưa hoàn tất. Thử lại sẽ không dùng thêm lượt đặt lại thứ hai | Đặt lại chưa hoàn tất. Thử lại sẽ không dùng thêm lượt đặt lại thứ hai | 1 | nhận |  |
| Resolved comment by {{author}} | Bình luận của {{author}} đã được giải quyết / Bình luận đã giải quyết của {{author}} | Bình luận của {{author}} đã được giải quyết | 1 | nhận |  |
| Resolved thread by {{author}} | Luồng của {{author}} đã được giải quyết / Luồng đã giải quyết của {{author}} | Luồng của {{author}} đã được giải quyết | 1 | nhận |  |
| Retry all | Thử lại hết / Thử lại tất cả | Thử lại hết / Thử lại tất cả | 0 | giữ khác nhau | Khóa retryAllNarrow là biến thể cho giao diện hẹp nên cố ý ngắn hơn bản thường. |
| Review requested | Yêu cầu review / Được yêu cầu review | Yêu cầu review / Được yêu cầu review | 0 | giữ khác nhau | Khóa PRFilterSections là mục lọc theo trạng thái được yêu cầu review, còn khóa automationRun là tên sự kiện đã xảy ra. |
| Review the workspace error below, then refresh. | Xem lỗi workspace bên dưới rồi làm mới. / Xem lỗi workspace bên dưới, rồi làm mới. | Xem lỗi workspace bên dưới, rồi làm mới. | 1 | nhận |  |
| Rich Markdown spellcheck | Kiểm tra chính tả Markdown đa dạng / Kiểm tra chính tả Markdown định dạng | Kiểm tra chính tả Markdown định dạng | 1 | nhận |  |
| Right-click a Markdown tab’s view switcher to change its opening view. | Nhấp chuột phải vào bộ chuyển chế độ xem của tab Markdown để đổi chế độ xem khi mở. / Nhấp chuột phải vào nút chuyển chế độ xem của tab Markdown để đổi chế độ xem khi mở. | Nhấp chuột phải vào nút chuyển chế độ xem của tab Markdown để đổi chế độ xem khi mở. | 1 | nhận |  |
| Right-click pastes the clipboard. Ctrl+right-click opens the context menu. | Nhấp chuột phải để dán bộ nhớ tạm. Ctrl+nhấp chuột phải để mở menu ngữ cảnh. / Nhấp chuột phải để dán từ bộ nhớ tạm. Ctrl+nhấp chuột phải để mở menu ngữ cảnh. | Nhấp chuột phải để dán từ bộ nhớ tạm. Ctrl+nhấp chuột phải để mở menu ngữ cảnh. | 1 | nhận |  |
| Run | Chạy / Lần chạy | Chạy / Lần chạy | 0 | giữ khác nhau | Khóa AutomationRunHistory là danh từ chỉ một lần chạy, các khóa còn lại là lệnh chạy. |
| Run terminal is unavailable. | Không có terminal của lượt chạy. / Terminal của lần chạy không khả dụng. | Terminal của lần chạy không khả dụng. | 1 | nhận |  |
| Safely fast-forward this fork from upstream. | Fast-forward an toàn fork này từ upstream. / Fast-forward fork này từ upstream một cách an toàn. | Fast-forward fork này từ upstream một cách an toàn. | 1 | nhận |  |
| Saved terminal commands, scoped globally or per project. | Lệnh terminal đã lưu, dùng chung hoặc theo từng dự án. / Lệnh terminal đã lưu, áp dụng toàn cục hoặc theo dự án. | Lệnh terminal đã lưu, áp dụng toàn cục hoặc theo dự án. | 1 | nhận |  |
| Saved value · enter to replace | Giá trị đã lưu · nhập để thay thế / Đã lưu giá trị · nhập để thay thế | Giá trị đã lưu · nhập để thay thế | 1 | nhận |  |
| Scrollback rows | Số dòng cuộn lại / Số dòng lịch sử cuộn | Số dòng lịch sử cuộn | 1 | nhận |  |
| Search agents... | Tìm agent... / Tìm kiếm agent... | Tìm kiếm agent... | 1 | nhận |  |
| Search hosts… | Tìm kiếm máy chủ… / Tìm máy chủ… | Tìm kiếm máy chủ… | 1 | nhận |  |
| Search projects/folders... | Tìm dự án/thư mục... / Tìm kiếm dự án/thư mục... | Tìm kiếm dự án/thư mục... | 1 | nhận |  |
| Send Feedback | Gửi góp ý / Gửi phản hồi | Gửi phản hồi | 1 | nhận |  |
| Send notes to | Gửi ghi chú cho / Gửi ghi chú đến | Gửi ghi chú cho | 1 | nhận |  |
| Share HTML and Markdown files with your team and manage their public links. | Chia sẻ tệp HTML và Markdown với nhóm của bạn và quản lý các liên kết công khai của chúng. / Chia sẻ tệp HTML và Markdown với nhóm và quản lý liên kết công khai của chúng. | Chia sẻ tệp HTML và Markdown với nhóm và quản lý liên kết công khai của chúng. | 1 | nhận |  |
| Shared | Dùng chung / Được chia sẻ | Dùng chung / Được chia sẻ | 0 | giữ khác nhau | Khóa Linear chỉ trạng thái được chia sẻ, còn khóa profileScope là tùy chọn hồ sơ dùng chung. |
| Shared Codex servers | Dùng chung server Codex / Server Codex dùng chung | Server Codex dùng chung | 1 | nhận |  |
| Shells, renderer, sessions, and terminal behavior. | Shell, renderer, phiên và hành vi terminal. / Shell, trình hiển thị, phiên và cách terminal hoạt động. | Shell, renderer, phiên và hành vi terminal. | 1 | nhận |  |
| Show Details | Hiện chi tiết / Xem chi tiết | Hiện chi tiết | 1 | nhận |  |
| Show changes with surrounding lines. Expand hidden lines as needed. View All Changes always collapses unchanged lines. | Hiển thị thay đổi kèm các dòng xung quanh. Mở rộng dòng ẩn khi cần. Xem tất cả thay đổi luôn thu gọn các dòng không đổi. / Hiện thay đổi kèm các dòng xung quanh. Mở rộng dòng ẩn khi cần. Xem tất cả thay đổi luôn thu gọn các dòng không đổi. | Hiện thay đổi kèm các dòng xung quanh. Mở rộng dòng ẩn khi cần. Xem tất cả thay đổi luôn thu gọn các dòng không đổi. | 1 | nhận |  |
| Show spelling errors and suggestions in the rich editor. | Hiển thị lỗi chính tả và gợi ý trong trình soạn thảo định dạng. / Hiện lỗi chính tả và gợi ý trong trình soạn thảo định dạng. | Hiện lỗi chính tả và gợi ý trong trình soạn thảo định dạng. | 1 | nhận |  |
| Show the minimap overview when editing a file. | Hiển thị minimap tổng quan khi chỉnh sửa tệp. / Hiện minimap tổng quan khi chỉnh sửa tệp. | Hiện minimap tổng quan khi chỉnh sửa tệp. | 1 | nhận |  |
| Shown | Hiện / Đang hiện | Đang hiện | 1 | nhận |  |
| Source control group order | Thứ tự nhóm trong Quản lý mã nguồn / Thứ tự nhóm trong quản lý mã nguồn | Thứ tự nhóm trong quản lý mã nguồn | 1 | nhận |  |
| Sparse checkout presets | Mẫu sparse checkout / Preset sparse checkout | Mẫu sparse checkout | 1 | nhận |  |
| Split | Chia ô / Song song | Chia ô / Song song | 0 | giữ khác nhau | Khóa diffSplit chỉ cách xem diff song song, còn khóa BrowserLinkPlacement chỉ mở liên kết trong ô chia. |
| Stale | Lâu không cập nhật / Đã cũ | Đã cũ | 1 | nhận |  |
| Star on GitHub | Gắn sao trên GitHub / Star trên GitHub | Gắn sao trên GitHub | 1 | nhận |  |
| Start voice dictation in any focused pane, then use the shortcut again to stop. | Bắt đầu nhập bằng giọng nói trong bất kỳ ô nào đang chọn, rồi dùng lại phím tắt để dừng. / Bắt đầu đọc chính tả bằng giọng nói trong ô đang chọn, rồi dùng lại phím tắt để dừng. | Bắt đầu nhập bằng giọng nói trong bất kỳ ô nào đang chọn, rồi dùng lại phím tắt để dừng. | 1 | nhận |  |
| Steer | Chen ngay / Gửi ngay | Chen ngay / Gửi ngay | 0 | giữ khác nhau | Khóa composer chỉ chen vào lượt đang chạy, còn khóa queuedMessages là gửi ngay tin đang chờ. |
| Stop after silence | Dừng sau khi im lặng / Dừng sau khoảng lặng | Dừng sau khoảng lặng | 1 | nhận |  |
| Suspended | Tạm ngưng / Đã tạm dừng | Đã tạm dừng | 1 | nhận |  |
| Switch accounts automatically | Tự động chuyển tài khoản / Tự động đổi tài khoản | Tự động chuyển tài khoản | 1 | nhận |  |
| Target | Mục tiêu / Ngày mục tiêu | Mục tiêu / Ngày mục tiêu | 0 | giữ khác nhau | Khóa TaskPage là trường ngày mục tiêu, còn khóa Linear là mục tiêu dự án nói chung. |
| The background task wasn't stopped. | Công việc chạy nền chưa được dừng. / Công việc nền chưa được dừng. | Công việc chạy nền chưa được dừng. | 1 | nhận |  |
| The background tasks weren't stopped. | Các công việc chạy nền chưa được dừng. / Các công việc nền chưa được dừng. | Các công việc chạy nền chưa được dừng. | 1 | nhận |  |
| Thinking | Suy luận / Đang suy nghĩ | Suy luận / Đang suy nghĩ | 0 | giữ khác nhau | Khóa composer là nhãn chế độ suy luận, còn khóa status là trạng thái đang suy nghĩ. |
| This quick command will be removed from your saved list. | Lệnh nhanh này sẽ bị gỡ khỏi danh sách đã lưu. / Lệnh nhanh này sẽ bị xóa khỏi danh sách đã lưu. | Lệnh nhanh này sẽ bị gỡ khỏi danh sách đã lưu. | 1 | sửa khác đề xuất | thống nhất thêm |
| Time | Giờ / Thời gian | Giờ / Thời gian | 0 | giữ khác nhau | Khóa AutomationSchedulePicker chọn thời gian chạy, còn khóa snooze chọn giờ hoãn. |
| Title is required | Cần có tiêu đề / Cần nhập tiêu đề | Cần nhập tiêu đề | 1 | nhận |  |
| To follow terminal colors, choose Match Terminal for the light or dark theme. | Để theo màu terminal, chọn Khớp terminal cho chủ đề sáng hoặc tối. / Để theo màu terminal, chọn Theo terminal cho chủ đề sáng hoặc tối. | Để theo màu terminal, chọn Theo terminal cho chủ đề sáng hoặc tối. | 1 | sửa khác đề xuất | nhãn tùy chọn là "Theo terminal", không phải "Khớp terminal" |
| Top | Trên / Trên cùng | Trên cùng | 1 | nhận |  |
| Track your DeepSeek API prepaid balance in the status bar and on mobile. | Theo dõi số dư trả trước của DeepSeek API trên thanh trạng thái và trên di động. / Theo dõi số dư trả trước của DeepSeek API trên thanh trạng thái và trên thiết bị di động. | Theo dõi số dư trả trước của DeepSeek API trên thanh trạng thái và trên thiết bị di động. | 1 | nhận |  |
| Try it — example prompts | Dùng thử — prompt mẫu / Thử ngay — prompt mẫu | Thử ngay — prompt mẫu | 1 | nhận |  |
| Unable to reply without a repository path. | Không thể trả lời khi không có đường dẫn repo. / Không thể trả lời khi thiếu đường dẫn repo. | Không thể trả lời khi thiếu đường dẫn repo. | 1 | nhận |  |
| Underline | Gạch chân / Gạch dưới | Gạch chân | 1 | nhận |  |
| Unrequest reviewer {{value0}} | Hủy yêu cầu review của {{value0}} / Hủy yêu cầu {{value0}} review | Hủy yêu cầu {{value0}} review | 1 | nhận |  |
| Unsupported | Không hỗ trợ / Không được hỗ trợ | Không được hỗ trợ | 1 | nhận |  |
| Update skills | Cập nhật các skill / Cập nhật skill | Cập nhật các skill | 1 | nhận |  |
| Use existing machines over SSH for files, terminals, Git, and workspaces. | Dùng các máy có sẵn qua SSH cho tệp, terminal, Git và workspace. / Dùng máy có sẵn qua SSH cho tệp, terminal, Git và workspace. | Dùng các máy có sẵn qua SSH cho tệp, terminal, Git và workspace. | 1 | nhận |  |
| Use your Orca account to upload artifacts and manage their public links. | Dùng tài khoản Orca để tải lên artifact và quản lý các liên kết công khai của chúng. / Dùng tài khoản Orca để tải lên artifact và quản lý liên kết công khai của chúng. | Dùng tài khoản Orca để tải lên artifact và quản lý các liên kết công khai của chúng. | 1 | nhận |  |
| Uses the Linux selection clipboard or a private buffer elsewhere. On by default on Linux and macOS. | Dùng clipboard vùng chọn của Linux hoặc bộ đệm riêng trên các hệ điều hành khác. Bật mặc định trên Linux và macOS. / Dùng clipboard vùng chọn của Linux hoặc bộ đệm riêng trên hệ điều hành khác. Mặc định bật trên Linux và macOS. | Dùng clipboard vùng chọn của Linux hoặc bộ đệm riêng trên các hệ điều hành khác. Mặc định bật trên Linux và macOS. | 2 | nhận |  |
| Vertical padding | Khoảng đệm dọc / Lề dọc | Khoảng đệm dọc | 1 | nhận |  |
| Visibility | Phạm vi hiển thị / Theo dõi | Phạm vi hiển thị / Theo dõi | 0 | bỏ | "Visibility" là phạm vi hiển thị hoặc trạng thái theo dõi tùy màn hình |
| WSL distro | Bản phân phối WSL / Distro WSL | Bản phân phối WSL | 1 | nhận |  |
| WSL is not available on this machine. | WSL không có sẵn trên máy này. / WSL không khả dụng trên máy này. | WSL không có sẵn trên máy này. | 1 | nhận |  |
| When an issue is opened | Khi có issue được mở / Khi một issue được mở | Khi có issue được mở | 1 | nhận |  |
| When to run setup | Thời điểm chạy setup / Thời điểm chạy thiết lập | Thời điểm chạy setup | 1 | nhận |  |
| Width of the line between panes. | Độ dày đường kẻ giữa các ô. / Độ dày đường phân cách giữa các ô. | Độ dày đường phân cách giữa các ô. | 1 | nhận |  |
| Windows-drive projects opened through {{distro}} are offline. Open them at their Windows drive path, or remove them from Orca. | Các dự án trên ổ Windows được mở qua {{distro}} đang ngoại tuyến. Mở chúng tại đường dẫn ổ Windows, hoặc gỡ chúng khỏi Orca. / Các dự án trên ổ đĩa Windows được mở qua {{distro}} đang ngoại tuyến. Mở chúng bằng đường dẫn ổ đĩa Windows hoặc gỡ chúng khỏi Orca. | Các dự án trên ổ đĩa Windows được mở qua {{distro}} đang ngoại tuyến. Mở chúng tại đường dẫn ổ đĩa Windows, hoặc gỡ chúng khỏi Orca. | 2 | nhận |  |
| Workflows | Quy trình / Quy trình làm việc | Quy trình làm việc | 1 | nhận |  |
| Workspace window closed | Cửa sổ workspace đã đóng / Đã đóng cửa sổ workspace | Cửa sổ workspace đã đóng | 1 | nhận |  |
| Worktree shared paths | Đường dẫn dùng chung cho worktree / Đường dẫn dùng chung của worktree | Đường dẫn dùng chung của worktree | 1 | nhận |  |
| ai credits | credit ai / tín dụng ai | credit ai / tín dụng ai | 0 | bỏ | từ khóa tìm kiếm credit được có "tín dụng" (bảng thuật ngữ §4b) |
| another computer | máy tính khác / một máy tính khác | máy tính khác | 1 | nhận |  |
| authoritative | có thẩm quyền / nguồn chính | nguồn chính | 1 | nhận |  |
| cards | các thẻ / thẻ (cards) | thẻ (cards) | 1 | nhận |  |
| client | máy khách / máy khách (client) | máy khách (client) | 1 | nhận |  |
| computer use | điều khiển máy tính / điều khiển máy tính (computer use) | điều khiển máy tính (computer use) | 1 | nhận |  |
| conflicts | có xung đột / xung đột | có xung đột / xung đột | 0 | giữ khác nhau | Một khóa là nhãn trạng thái trên bản đồ PR, khóa kia là từ khóa tìm kiếm danh từ. |
| delay | trì hoãn / độ trễ | độ trễ | 1 | nhận |  |
| display | hiển thị / màn hình | hiển thị | 1 | nhận |  |
| enabled | bật / đã bật | đã bật | 1 | nhận |  |
| focus | tiêu điểm / tiêu điểm (focus) | tiêu điểm (focus) | 1 | nhận |  |
| hooks | hook / hooks | hook | 1 | nhận |  |
| inline | cùng dòng / nội tuyến | nội dòng | 2 | nhận |  |
| interface | giao diện / giao diện mạng | giao diện / giao diện mạng | 0 | bỏ | từ khóa "interface": giao diện mạng khác giao diện |
| interrupted | bị gián đoạn / bị ngắt | bị gián đoạn | 1 | nhận |  |
| ios simulator | iOS simulator / ios simulator | iOS simulator | 1 | nhận |  |
| ipad | iPad / ipad | iPad | 1 | nhận |  |
| isolate | tách biệt / tách riêng | tách riêng | 1 | nhận |  |
| leading | giãn dòng / đầu dòng | giãn dòng / đầu dòng | 0 | giữ khác nhau | Leading ở clipboard là đầu dòng, còn trong line height là giãn dòng. |
| ligature | chữ ghép / ligature | chữ ghép | 1 | nhận |  |
| macOS privacy access for terminal-launched developer tools. | Quyền truy cập riêng tư của macOS cho công cụ lập trình chạy từ terminal. / Quyền truy cập riêng tư của macOS cho công cụ phát triển chạy từ terminal. | Quyền truy cập riêng tư trên macOS cho công cụ phát triển chạy từ terminal. | 2 | nhận |  |
| margin | căn lề / lề | lề | 1 | nhận |  |
| microphone | micro / micrô | micrô | 1 | nhận |  |
| n/a | Không có / không có | không có | 1 | nhận |  |
| overlay | lớp phủ / lớp phủ (overlay) | lớp phủ (overlay) | 1 | nhận |  |
| permissions | các quyền / quyền | quyền | 1 | nhận |  |
| placeholder | biến giữ chỗ / chỗ giữ chỗ | chỗ giữ chỗ | 1 | nhận |  |
| publish | xuất bản / đăng | xuất bản | 1 | nhận |  |
| question | câu hỏi / câu hỏi (question) | câu hỏi (question) | 1 | nhận |  |
| relay | chuyển tiếp / relay | relay | 1 | nhận |  |
| repository | kho mã / repo | repo | 1 | nhận |  |
| reset | làm mới / đặt lại | đặt lại | 1 | nhận |  |
| routing | điều hướng / định tuyến | điều hướng / định tuyến | 0 | giữ khác nhau | Khóa linkRoutingModifier nói điều hướng liên kết, còn sshWorkspaceRouting nói định tuyến kết nối SSH. |
| scale | tỉ lệ / tỷ lệ | tỉ lệ | 1 | nhận |  |
| screenshot | chụp màn hình / ảnh chụp màn hình | ảnh chụp màn hình | 1 | nhận |  |
| scrollback | lịch sử cuộn / lịch sử cuộn (scrollback) | lịch sử cuộn (scrollback) | 1 | nhận |  |
| setup | thiết lập / thiết lập (setup) | thiết lập (setup) | 1 | nhận |  |
| simulator | simulator / trình giả lập (simulator) | trình giả lập (simulator) | 1 | sửa khác đề xuất | thống nhất thêm |
| spacing | giãn dòng / khoảng cách | giãn dòng / khoảng cách | 0 | giữ khác nhau | Khóa editorTypography chỉ giãn dòng, còn khóa terminal là khoảng cách nói chung. |
| split | chia ô / chia đôi | chia ô | 1 | nhận |  |
| symlink | liên kết tượng trưng / liên kết tượng trưng (symlink) | liên kết tượng trưng (symlink) | 1 | nhận |  |
| test | kiểm tra / thử | kiểm tra / thử | 0 | giữ khác nhau | Khóa notifications chỉ gửi thử thông báo, còn khóa ssh chỉ kiểm tra kết nối. |
| transparency | trong suốt / độ trong suốt | độ trong suốt | 1 | nhận |  |
| typeface | kiểu chữ / kiểu phông | kiểu chữ | 1 | nhận |  |
| underline | gạch chân / gạch dưới | gạch chân | 1 | nhận |  |
| updates | bản cập nhật / cập nhật | cập nhật | 1 | nhận |  |
| vm | máy ảo / vm | máy ảo | 1 | nhận |  |
| windows host | máy Windows / máy windows | máy Windows | 1 | nhận |  |
| wrapper | trình bao bọc (wrapper) / wrapper | trình bao bọc (wrapper) / wrapper | 0 | giữ khác nhau | Khóa trong ô terminal giữ thuật ngữ wrapper, còn khóa tìm kiếm dùng nghĩa tiếng Việt trình bao bọc theo chuẩn từ khóa không kèm tiếng Anh trong ngoặc; khóa tìm kiếm giữ dạng «tiếng Việt (tiếng Anh)» theo bảng thuật ngữ của gói. |
| {{count}} check pending | {{count}} check đang chờ / {{count}} kiểm tra đang chờ | {{count}} check đang chờ | 1 | sửa khác đề xuất | thống nhất theo bảng thuật ngữ / cách dịch đa số |
| {{count}} cookies couldn't be decrypted. Make sure the browser is fully closed. | Không thể giải mã {{count}} cookie. Đảm bảo trình duyệt đã đóng hoàn toàn. / Không thể giải mã {{count}} cookie. Đảm bảo trình duyệt đã được đóng hoàn toàn. | Không thể giải mã {{count}} cookie. Đảm bảo trình duyệt đã đóng hoàn toàn. | 1 | nhận |  |
| {{count}} cookies had unreadable site partitions and were skipped. | {{count}} cookie có phân vùng trang không đọc được nên đã bị bỏ qua. / Đã bỏ qua {{count}} cookie có phân vùng trang web không đọc được. | Đã bỏ qua {{count}} cookie có phân vùng trang web không đọc được. | 1 | nhận |  |
| {{count}} cookies had unreadable site partitions. | {{count}} cookie có phân vùng trang không đọc được. / {{count}} cookie có phân vùng trang web không đọc được. | {{count}} cookie có phân vùng trang web không đọc được. | 1 | nhận |  |
| {{count}} cookies use app-bound encryption and couldn't be decrypted. | {{count}} cookie dùng mã hóa gắn với ứng dụng (app-bound) nên không thể giải mã. / {{count}} cookie dùng mã hóa gắn với ứng dụng nên không thể giải mã. | {{count}} cookie dùng mã hóa gắn với ứng dụng (app-bound) nên không thể giải mã. | 1 | nhận |  |
| {{count}} saved passwords couldn't be decrypted. Export a CSV from {{browser}} to import them. | Không thể giải mã {{count}} mật khẩu đã lưu. Xuất tệp CSV từ {{browser}} để nhập các mật khẩu này. / Không thể giải mã {{count}} mật khẩu đã lưu. Xuất tệp CSV từ {{browser}} để nhập. | Không thể giải mã {{count}} mật khẩu đã lưu. Xuất tệp CSV từ {{browser}} để nhập các mật khẩu này. | 1 | nhận |  |
| {{hostName}} disconnected | Mất kết nối {{hostName}} / {{hostName}} đã mất kết nối | {{hostName}} đã mất kết nối | 1 | nhận |  |
| {{machine}} can’t reach this WSL host right now. If it’s stopped, start it in Orca on {{machine}}, then try again. | {{machine}} hiện không kết nối được tới máy chủ WSL này. Nếu máy chủ đang dừng, khởi động nó trong Orca trên {{machine}} rồi thử lại. / {{machine}} hiện không thể kết nối tới máy chủ WSL này. Nếu máy chủ đã dừng, khởi động nó trong Orca trên {{machine}} rồi thử lại. | {{machine}} hiện không kết nối được tới máy chủ WSL này. Nếu máy chủ đang dừng, khởi động nó trong Orca trên {{machine}} rồi thử lại. | 1 | nhận |  |
| {{names}} +{{count}} more | {{names}} và {{count}} biến khác / {{names}} và {{count}} hồ sơ khác | {{names}} và {{count}} biến khác / {{names}} và {{count}} hồ sơ khác | 0 | bỏ | đối tượng đếm khác nhau: hồ sơ, biến |
| {{upstream}} has another version of your commit. Pull to merge both, or Force Push to keep yours. | {{upstream}} có một phiên bản khác của commit của bạn. Pull để merge cả hai, hoặc Force Push để giữ bản của bạn. / {{upstream}} có một phiên bản khác của commit này. Pull để merge cả hai, hoặc Force Push để giữ bản của bạn. | {{upstream}} có một phiên bản khác của commit của bạn. Pull để merge cả hai, hoặc Force Push để giữ bản của bạn. | 1 | nhận |  |
| {{value0}} active | {{value0}} đang dùng / {{value0}} đang áp dụng | {{value0}} đang dùng / {{value0}} đang áp dụng | 0 | giữ khác nhau | Khóa danh bạ tài khoản đếm tài khoản đang dùng còn khóa bảng chọn worktree đếm bộ lọc đang áp dụng. |
| {{value0}} and {{value1}} | {{value0}} và {{value1}} / {{value0}} · {{value1}} | {{value0}} và {{value1}} / {{value0}} · {{value1}} | 0 | bỏ | khóa nối mệnh đề phải dùng "·" (luật kiểm của gói) |
| {{value0}} failing | {{value0}} không đạt / {{value0}} lỗi | {{value0}} không đạt | 1 | nhận |  |
| {{value0}} more | Còn {{value0}} mục khác / {{value0}} mục khác | Còn {{value0}} mục khác | 1 | nhận |  |
