# Soát bảng của Muse (22/12/2026)

Nguồn: `soat-goi-tieng-viet-orca-2026-12-22.xlsx`, so với `reference/en.json` (Orca 1.4.316, trùng từng khóa với tag `v1.4.316` của stablyai/orca).

Dòng lỗi (trang «Lỗi đọc kỹ» 395 + «Lỗi máy quét» 17): **412**, nhận **254**, bỏ **158**. «Dịch nhiều kiểu» (576) chưa làm, chờ bảng thống nhất.

## Độ tin của Muse (mẫu 40 dòng VỪA/NHẸ, chọn ngẫu nhiên, hạt giống 20261222)

Đúng = chỗ Muse nêu là lỗi thật (đối chiếu câu tiếng Anh và bảng thuật ngữ), không tính chuyện khóa có được Orca hiện hay không. Người chấm là Claude, chưa có bên kiểm mù.

**Đúng 29/40 = 72%**; sai hoặc chỉ là sở thích: 11/40.

## Phát hiện cần biết

- `bots.access.titleMixed` (mức NẶNG) đã sửa trong gói, nhưng đây là khóa Orca bảo vệ: người dùng vẫn thấy câu tiếng Anh, không thấy bản của gói.
- «6 lỗi biến» không đúng với 1.4.316: `bots.slack.setup.tryIt` ở bản này không có `@{{name}}`; 5 khóa `_one` dùng `{{count}}` đúng quy tắc §1.8 của bảng thuật ngữ. Không sửa cái nào.
- 172 khóa «thiếu» đều không có trong 1.4.316 (bản mới hơn); 76 khóa «thừa» đều có trong 1.4.316. So với 1.4.316 gói thiếu 0, thừa 0.
- Sửa thêm ngoài bảng (cùng loại lỗi): 1 câu «Duyệt giúp tôi», 2 câu «giới hạn truy vấn» của GitHub.

## Từng dòng

| # | Mức | Khóa | Tiếng Anh (1.4.316) | Trước | Sau | Quyết định | Lý do bỏ / ghi chú |
|---|---|---|---|---|---|---|---|
| 0 | VỪA | `bots.slack.setup.tryIt` | Try it in any channel or DM | Dùng thử trong bất kỳ kênh hoặc tin nhắn riêng nào |  | bỏ | chữ tiếng Anh Muse soát khác bản 1.4.316 (bản mới hơn): để lịch dịch bổ sung làm |
| 1 | NHẸ | `accounts.antigravity.apiKeyLabel` | Gemini API key | Khóa API Gemini | API key Gemini | nhận |  |
| 2 | NHẸ | `auto.components.feature.wall.WorkbenchAnimatedVisual.99f5224f1e` | Edit | Edit | Sửa | nhận |  |
| 3 | NHẸ | `auto.components.github.github.rate.limit.display.c377a4f06a` | Search | Search | Tìm kiếm | nhận |  |
| 4 | NHẸ | `auto.components.jira.connect.dialog.730d973bae` | Personal access token | Personal access token |  | bỏ | thuật ngữ token giữ nguyên, "Personal access token/Access token" đang giữ tiếng Anh nhất quán |
| 5 | NHẸ | `auto.components.settings.LinearAgentSkillPane.manageConnectionHint` | Review connected Linear workspaces and API keys in | Xem lại các workspace Linear đã kết nối và khóa API trong | Xem lại các workspace Linear đã kết nối và API key trong | nhận |  |
| 6 | NHẸ | `auto.components.settings.VoicePane.506df81ba6` | OpenAI API key saved | Đã lưu khóa API OpenAI | Đã lưu API key OpenAI | nhận |  |
| 7 | NHẸ | `auto.components.settings.accounts.search.3a9b6d2c4e` | api key | khóa API (api key) |  | bỏ | từ khóa tìm kiếm theo §4b "tiếng Việt (tiếng Anh)", bản hiện tại đúng quy ước |
| 8 | NHẸ | `auto.components.settings.bitbucket.credentials.dialog.accessToken` | Access token | Access token |  | bỏ | thuật ngữ token giữ nguyên, "Personal access token/Access token" đang giữ tiếng Anh nhất quán |
| 9 | NHẸ | `auto.components.settings.bitbucket.credentials.dialog.modeToken` | Access token | Access token |  | bỏ | thuật ngữ token giữ nguyên, "Personal access token/Access token" đang giữ tiếng Anh nhất quán |
| 10 | NHẸ | `auto.components.settings.bitbucket.integration.card.authModeToken` | Access token | Access token |  | bỏ | thuật ngữ token giữ nguyên, "Personal access token/Access token" đang giữ tiếng Anh nhất quán |
| 11 | NHẸ | `auto.components.settings.tasks.search.apiKey` | api key | khóa API (api key) |  | bỏ | từ khóa tìm kiếm theo §4b "tiếng Việt (tiếng Anh)", bản hiện tại đúng quy ước |
| 12 | NHẸ | `components.settings.workspaceCleanup.activity.chatsDeletedCount_one` | 1 chat deleted | Đã xóa {{count}} cuộc trò chuyện |  | bỏ | giữ quy tắc bảng thuật ngữ §1.8: khóa _one dịch đúng với mọi số đếm, nên {{count}} là đúng |
| 13 | NHẸ | `components.settings.workspaceCleanup.activity.chatsDeleted_one` | Deleted 1 chat from a deleted workspace | Đã xóa {{count}} cuộc trò chuyện của workspace đã xóa |  | bỏ | giữ quy tắc bảng thuật ngữ §1.8: khóa _one dịch đúng với mọi số đếm, nên {{count}} là đúng |
| 14 | NHẸ | `components.settings.workspaceCleanup.activity.chatsFailed_one` | 1 chat couldn't be deleted | Không thể xóa {{count}} cuộc trò chuyện |  | bỏ | giữ quy tắc bảng thuật ngữ §1.8: khóa _one dịch đúng với mọi số đếm, nên {{count}} là đúng |
| 15 | NHẸ | `components.settings.workspaceCleanup.activity.notListed_one` | 1 more kept workspace is not listed. | Còn {{count}} workspace được giữ lại không hiển thị trong danh sách. |  | bỏ | giữ quy tắc bảng thuật ngữ §1.8: khóa _one dịch đúng với mọi số đếm, nên {{count}} là đúng |
| 16 | NHẸ | `components.settings.workspaceCleanup.enable.description_one` | 1 workspace matches right now. It'll be deleted a few seconds after you turn this on. | Hiện có {{count}} workspace khớp. Workspace này sẽ bị xóa vài giây sau khi bật. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 17 | NẶNG | `bots.access.titleMixed` | Give access to {{name}}? | Cấp quyền truy cập {{name}}? | Cấp quyền truy cập cho {{name}}? | nhận, sửa khác đề xuất | khóa bảo vệ nên Orca không hiện bản này |
| 18 | VỪA | `accounts.managedData.remove` | Remove | Xóa |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 19 | VỪA | `auto.components.contextual.tours.contextual.tour.step.copy.browser.logins.body` | Bring your existing logins into Orca to stay signed in immediately. | Đưa các thông tin đăng nhập hiện có vào Orca để đăng nhập ngay. | Đưa các thông tin đăng nhập hiện có vào Orca để luôn đăng nhập sẵn. | nhận, sửa khác đề xuất |  |
| 20 | VỪA | `auto.components.jira.connect.dialog.1d947a07ab` | Use a self-hosted Jira base URL, username, and password to browse issues. | Dùng URL gốc của Jira tự lưu trữ, tên người dùng và mật khẩu để duyệt issue. |  | bỏ | "tự lưu trữ" là cách nói thông dụng cho self-hosted |
| 21 | VỪA | `auto.components.mobile.MobileHero.f9cbf4bb53` | Revoke device | Thu hồi thiết bị |  | bỏ | chữ tiếng Anh Muse soát khác bản 1.4.316 (bản mới hơn): để lịch dịch bổ sung làm |
| 22 | VỪA | `auto.components.settings.AccountsPane.0d47394635` | Remove Codex Account? | Xóa tài khoản Codex? |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 23 | VỪA | `auto.components.settings.AccountsPane.63843e37e2` | Remove Claude Account? | Xóa tài khoản Claude? |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 24 ★ | VỪA | `auto.components.settings.AccountsPane.fd62f37c24` | The Codex login on {{value0}} is out of date. | Đăng nhập Codex trên {{value0}} đã hết hạn. | Đăng nhập Codex trên {{value0}} đã cũ. | nhận |  |
| 25 | VỪA | `auto.components.settings.ComputerUsePane.f189f448a3` | Reset Computer Use access | Đã đặt lại quyền truy cập Computer Use |  | bỏ | là thông báo sau khi đã làm (toast trong mã), thì quá khứ đúng |
| 26 | VỪA | `auto.components.settings.CursorAccountsSection.usageDescription` | Cursor bills two pools that reset with your billing cycle, plus on-demand spend once they run out. | Cursor tính phí hai hạn mức được đặt lại theo chu kỳ thanh toán, cộng thêm chi tiêu theo nhu cầu khi đã dùng hết. | Cursor tính phí theo hai nhóm hạn mức được đặt lại theo chu kỳ thanh toán, cộng thêm chi tiêu theo nhu cầu khi đã dùng hết. | nhận |  |
| 27 | VỪA | `auto.components.settings.NotificationsPane.115437bc35` | If no macOS banner appeared, enable Allow notifications for Orca. | Nếu không thấy banner macOS, bật Cho phép thông báo cho Orca. | Nếu không thấy banner macOS, bật Allow notifications cho Orca. | nhận |  |
| 28 | VỪA | `auto.components.settings.PluginVmRecipeConsentPreview.destroy` | Destroy | Hủy bỏ |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 29 | VỪA | `auto.components.settings.Settings.17bdee4ff1` | Discard unsaved AI settings? | Hủy cài đặt AI chưa lưu? | Hủy bỏ thay đổi cài đặt AI chưa lưu? | nhận |  |
| 30 | VỪA | `auto.components.settings.SettingsFormControls.a4ff6143f8` | Clear font selection | Xóa phông chữ đã chọn | Bỏ chọn phông chữ | nhận |  |
| 31 | VỪA | `auto.components.settings.SshTargetDestructiveActions.3bb0cf0ee4` | This will remove the target and end any active remote terminals. | Thao tác này sẽ gỡ đích kết nối và đóng mọi terminal từ xa đang hoạt động. | Thao tác này sẽ gỡ đích kết nối và kết thúc mọi terminal từ xa đang hoạt động. | nhận |  |
| 32 | VỪA | `auto.components.settings.SshTargetForm.allowRemoteCliControlHelp` | Lets agents on this host use browser tabs in its workspaces. No access to files, clipboard, or cookies. | Cho phép agent trên máy chủ này dùng tab trình duyệt trong các workspace của nó. Không truy cập tệp, bộ nhớ tạm hay cookie. | Cho phép agent trên máy chủ này dùng tab trình duyệt trong các workspace của nó. Không có quyền truy cập tệp, bộ nhớ tạm hay cookie. | nhận |  |
| 33 | VỪA | `auto.components.settings.bitbucket.credentials.dialog.scopesWriteNote` | For read-only use, omit the write scope. Write does not include read; select each scope separately. | Nếu chỉ cần đọc, bỏ qua scope ghi. Quyền ghi không bao gồm quyền đọc; chọn riêng từng scope. | Nếu chỉ cần đọc, không chọn scope ghi. Quyền ghi không bao gồm quyền đọc; chọn riêng từng scope. | nhận |  |
| 34 | VỪA | `auto.components.settings.bitbucket.integration.card.disconnectFailed` | Could not remove the saved Bitbucket credential. | Không thể gỡ thông tin xác thực Bitbucket đã lưu. |  | bỏ | giữ phân biệt remove = gỡ (bảng thuật ngữ, yêu cầu giao việc) |
| 35 | VỪA | `auto.components.settings.computerUseSummary.unavailableDescription` | Computer Use permissions are unavailable because {{value0}}. | Không có quyền Computer Use vì {{value0}}. | Không lấy được thông tin quyền Computer Use vì {{value0}}. | nhận |  |
| 36 | VỪA | `auto.components.settings.managedServers.outcome.rollbackStopIncomplete` | Not done: Orca couldn’t confirm the current server exited, so it did not roll back. Check orcad.log in the server’s install folder under ~/.orca-remote on the host before trying again. | Không thực hiện được: Orca không thể xác nhận server hiện tại đã thoát nên chưa khôi phục phiên bản cũ. Kiểm tra orcad.log trong thư mục cài đặt của server trong ~/.orca-remote trên máy chủ trước khi thử lại. | Chưa xong: Orca không thể xác nhận server hiện tại đã thoát nên đã không khôi phục phiên bản cũ. Kiểm tra orcad.log trong thư mục cài đặt của server trong ~/.orca-remote trên máy chủ trước khi thử lại. | nhận |  |
| 37 | VỪA | `auto.components.settings.recoverServer.confirm` | Clear lock & restart | Xóa khóa và khởi động lại |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 38 | VỪA | `auto.components.settings.recoverServer.manualDeleteCommand` | Delete the lock on the host by hand: | Xóa khóa thủ công trên máy chủ: |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 39 | VỪA | `auto.components.settings.recoverServer.reclaimedNotStarted` | The lock was cleared, but Orca’s server did not start. | Đã xóa khóa nhưng server Orca không khởi động được. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 40 | VỪA | `auto.components.settings.shareSkills.linkDescription` | Bundles are unlisted. Anyone with the link has access, so share it only with people you trust. | Gói không được công khai. Ai có liên kết đều truy cập được, nên chỉ chia sẻ với người bạn tin tưởng. | Gói không hiện trong danh sách công khai. Ai có liên kết đều truy cập được, nên chỉ chia sẻ với người bạn tin tưởng. | nhận |  |
| 41 | VỪA | `auto.components.shared.MacFolderAccessFixDialog.stepAllowDenied` | Orca is already allowed, but macOS isn’t applying it to the terminal service. Reset asks macOS for the permission again. Click Allow when it prompts. | Orca đã được cho phép, nhưng macOS không áp dụng quyền này cho dịch vụ terminal. Đặt lại sẽ khiến macOS hỏi lại quyền. Nhấn Cho phép khi được hỏi. | Orca đã được cho phép, nhưng macOS không áp dụng quyền này cho dịch vụ terminal. Đặt lại sẽ khiến macOS hỏi lại quyền. Nhấn Allow khi được hỏi. | nhận |  |
| 42 | VỪA | `auto.components.sidebar.AutoNameFailed.usageLimitAgent` | {{agent}} hit its usage limit | {{agent}} đã hết hạn mức dùng | {{agent}} đã chạm hạn mức dùng | nhận |  |
| 43 | VỪA | `auto.components.sidebar.DeleteWorktreeDialog.removeBatchMixed_one` | Remove <target>{{count}} workspace</target> from Orca. Git worktrees will also be removed from git and disk; folder workspaces will only remove the Orca workspace entry. | Gỡ <target>{{count}} workspace</target> khỏi Orca. Các worktree Git cũng sẽ bị gỡ khỏi git và đĩa; với workspace thư mục, chỉ mục workspace trong Orca bị gỡ. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 44 | VỪA | `auto.components.sidebar.DeleteWorktreeDialog.removeBatchMixed_other` | Remove <target>{{count}} workspaces</target> from Orca. Git worktrees will also be removed from git and disk; folder workspaces will only remove the Orca workspace entry. | Gỡ <target>{{count}} workspace</target> khỏi Orca. Các worktree Git cũng sẽ bị gỡ khỏi git và đĩa; với workspace thư mục, chỉ mục workspace trong Orca bị gỡ. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 45 | VỪA | `auto.components.sidebar.OrcaYamlTrustDialog.archiveChangedBody` | <code>orca.yaml</code> changed since you last approved. Re-review before it runs when this workspace is removed. | <code>orca.yaml</code> đã thay đổi kể từ lần duyệt trước. Xem xét lại trước khi nó chạy lúc xóa workspace này. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 46 | VỪA | `auto.components.sidebar.OrcaYamlTrustDialog.archiveRunBody` | This repository's <code>orca.yaml</code> runs on your machine when this workspace is removed. Only run if you trust <repo/>. | <code>orca.yaml</code> của repo này chạy trên máy của bạn khi xóa workspace này. Chỉ chạy nếu bạn tin tưởng <repo/>. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 47 ★ | VỪA | `auto.components.sidebar.OrcaYamlTrustDialog.archiveRunOnHostBody` | This repository's <code>orca.yaml</code> runs on <host/> when this workspace is removed. Only run if you trust <repo/>. | Tệp <code>orca.yaml</code> của repo này chạy trên <host/> khi workspace này bị xóa. Chỉ chạy nếu bạn tin tưởng <repo/>. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 48 ★ | VỪA | `auto.components.sidebar.WorktreeOpenInMenu.0bed8727db` | It may have been moved or deleted. Refresh workspaces or remove it from Orca. | Có thể thư mục đã bị di chuyển hoặc xóa. Làm mới workspace hoặc gỡ nó khỏi Orca. |  | bỏ | "thư mục" đúng ngữ cảnh moved/deleted |
| 49 ★ | VỪA | `auto.components.skills.install.authorizing` | Authorizing package access… | Đang cấp quyền truy cập gói… |  | bỏ | không sai nghĩa: đang cấp quyền truy cập gói là đúng việc đang diễn ra |
| 50 | VỪA | `auto.components.stats.GrokUsagePane.f6b7c8d9e0` | Billing period reset | Đặt lại kỳ thanh toán | Thời điểm đặt lại kỳ thanh toán | nhận |  |
| 51 ★ | VỪA | `auto.components.status.bar.StatusBar.confirmHostReset` | This uses one Codex rate-limit reset credit for {{account}} on {{host}} and resets its current usage limit immediately. | Thao tác này dùng một lượt đặt lại hạn mức Codex cho {{account}} trên {{host}} và đặt lại ngay hạn mức dùng hiện tại của tài khoản đó. | Thao tác này dùng một credit đặt lại hạn mức Codex cho {{account}} trên {{host}} và đặt lại ngay hạn mức dùng hiện tại của tài khoản đó. | nhận, sửa khác đề xuất |  |
| 52 | VỪA | `auto.components.status.bar.WorkspaceSpaceManagerPanel.removedFromSpace_one` | {{count}} workspace removed from Space. | Đã gỡ {{count}} workspace khỏi danh sách dung lượng. |  | bỏ | "Space" đang dịch thống nhất là "dung lượng" trong gói |
| 53 | VỪA | `auto.components.status.bar.WorkspaceSpaceManagerPanel.removedFromSpace_other` | {{count}} workspaces removed from Space. | Đã gỡ {{count}} workspace khỏi danh sách dung lượng. |  | bỏ | "Space" đang dịch thống nhất là "dung lượng" trong gói |
| 54 | VỪA | `auto.components.status.bar.tooltip.3d3c9c0c1f` | Claude usage will refresh after the live Claude terminal rotates its credentials. | Mức dùng Claude sẽ được làm mới sau khi terminal Claude đang chạy làm mới thông tin xác thực. | Mức dùng Claude sẽ được làm mới sau khi terminal Claude đang chạy đổi sang thông tin xác thực mới. | nhận |  |
| 55 | VỪA | `auto.components.workspace.cleanup.backgroundRemoval.timedOut` | Removing {{value0}} is taking longer than expected. It will keep running in the background. | Việc xóa {{value0}} đang lâu hơn dự kiến. Quá trình này sẽ tiếp tục chạy nền. | Việc gỡ {{value0}} đang lâu hơn dự kiến. Quá trình này sẽ tiếp tục chạy nền. | nhận |  |
| 56 | VỪA | `auto.hooks.useMacTccAttributionSeveredNotice.title` | macOS permissions may not reach Orca terminals | Quyền macOS có thể không áp dụng cho terminal Orca | Quyền macOS có thể không được cấp tới terminal Orca | nhận |  |
| 57 | VỪA | `auto.hooks.useMacosTccPromptNotice.subtitle` | Full Disk Access stops these prompts. | Full Disk Access sẽ chặn các hộp hỏi này. | Cấp Full Disk Access thì các hộp hỏi này sẽ không hiện nữa. | nhận |  |
| 58 | VỪA | `auto.lib.rateLimits.errors.claudeKeychainUnavailable` | Claude Keychain credentials unavailable | Không có thông tin xác thực Claude trong Keychain | Thông tin xác thực Claude trong Keychain không dùng được | nhận |  |
| 59 | VỪA | `auto.store.slices.repos.pendingRemovalRefused` | The server kept a project you removed while it was offline | Server vẫn giữ một dự án bạn đã xóa khi server ngoại tuyến | Server vẫn giữ một dự án bạn đã gỡ khi server ngoại tuyến | nhận |  |
| 60 | VỪA | `auto.store.slices.repos.removeProjectFailed` | Failed to remove project | Không thể xóa dự án | Không thể gỡ dự án | nhận |  |
| 61 ★ | VỪA | `auto.store.slices.repos.removeProjectHostUnreachable` | Its server can’t be reached. Remove it from this desktop now, and Orca removes it from the server when it reconnects. | Không thể kết nối tới server của dự án. Xóa khỏi máy này ngay, Orca sẽ xóa khỏi server khi kết nối lại. | Không thể kết nối tới server của dự án. Gỡ dự án khỏi máy này ngay, Orca sẽ gỡ dự án khỏi server khi kết nối lại. | nhận |  |
| 62 | VỪA | `auto.store.slices.repos.removeProjectLocallyNow` | Remove from this desktop now | Xóa khỏi máy này ngay | Gỡ khỏi máy này ngay | nhận |  |
| 63 | VỪA | `bots.access.actsAsYou` | They act as you on {{computer}}. | Họ hành động thay bạn trên {{computer}}. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 64 | VỪA | `bots.access.confirmApproveOnlyInvited` | Only you and invited people can approve its prompts | Chỉ bạn và những người được mời có thể duyệt các hộp hỏi quyền của bot |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 65 | VỪA | `bots.access.confirmGitHub` | Comment and push on GitHub as you | Bình luận và push lên GitHub thay bạn |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 66 | VỪA | `bots.access.confirmWarning` | They’ll act as you on {{computer}}. | Họ sẽ hành động thay bạn trên {{computer}}. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 67 | VỪA | `bots.access.controlBriefOnHost` | They can act as you on {{computer}}. | Họ có thể hành động thay bạn trên {{computer}}. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 68 | VỪA | `bots.access.controlMany` | They can use {{name}} to work on {{computer}} as you: run commands, open and change files, and use your connected accounts. | Họ có thể dùng {{name}} để làm việc trên {{computer}} thay bạn: chạy lệnh, mở và thay đổi tệp, dùng các tài khoản bạn đã kết nối. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 69 | VỪA | `bots.access.controlNone` | Anyone you add can use {{name}} to work on {{computer}} as you: run commands, open and change files, and use your connected accounts. | Bất kỳ ai bạn thêm đều có thể dùng {{name}} để làm việc trên {{computer}} thay bạn: chạy lệnh, mở và thay đổi tệp, dùng các tài khoản bạn đã kết nối. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 70 | VỪA | `bots.access.fixAskDetail` | {{name}} asks before more of its work. Whoever asked can still approve. Conversations already open keep their permission. | {{name}} sẽ hỏi trước với nhiều việc hơn. Người đã gửi yêu cầu vẫn có thể duyệt. Các cuộc trò chuyện đang mở giữ nguyên quyền của chúng. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 71 | VỪA | `bots.access.reachGitHub` | Comment, review and push on GitHub as you | Bình luận, review và push lên GitHub thay bạn |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 72 | VỪA | `bots.discord.connection.removeLastNote` | People in {{server}} can no longer ask {{name}}, and its Discord people and roles here are cleared. Orca disconnects {{server}} from your account and stays in Discord if another Orca account still uses it. | Mọi người trong {{server}} sẽ không thể hỏi {{name}} nữa, và những người cùng vai trò Discord của bot này ở đây sẽ bị xóa. Orca sẽ ngắt kết nối {{server}} khỏi tài khoản của bạn và vẫn ở lại Discord nếu một tài khoản Orca khác còn dùng nó. | Mọi người trong {{server}} sẽ không thể hỏi {{name}} nữa, và người cùng vai trò Discord của bot này ở đây sẽ bị gỡ. Orca sẽ ngắt kết nối {{server}} khỏi tài khoản của bạn và vẫn ở lại Discord nếu một tài khoản Orca khác còn dùng nó. | nhận |  |
| 73 | VỪA | `bots.github.setup.pushesAsYou` | {{name}} pushes code from this computer with your own git login. | {{name}} push mã từ máy tính này bằng thông tin đăng nhập git của chính bạn. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 74 | VỪA | `bots.google.callback.refusedOrgInternal` | This Google app is limited to its own company. Sign in with an account from that company. | Ứng dụng Google này chỉ dành cho công ty sở hữu nó. Đăng nhập bằng tài khoản của công ty đó. | Ứng dụng Google này chỉ dùng trong nội bộ công ty của nó. Đăng nhập bằng tài khoản thuộc công ty đó. | nhận |  |
| 75 | VỪA | `bots.google.row.notAllowed` | {{service}} not allowed | {{service}} chưa được cấp quyền |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 76 | VỪA | `bots.google.row.signedOut` | Signed out by Google | Google đã đăng xuất |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 77 | VỪA | `bots.share.removeSecret` | Remove the secret to publish | Gỡ bí mật để xuất bản | Gỡ secret để xuất bản | nhận |  |
| 78 ★ | VỪA | `bots.slack.problem.otherUserNext` | Someone signed in to another Slack account approved the Slack link, so {{bot}} can’t act as you. Get a new link and approve it while signed in to your own Slack account. | Ai đó đang đăng nhập tài khoản Slack khác đã duyệt liên kết Slack, nên {{bot}} không thể hành động thay bạn. Lấy liên kết mới và duyệt khi đang đăng nhập tài khoản Slack của chính bạn. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 79 | VỪA | `bots.slack.setup.waitingAdmin` | If your workspace needs an admin to approve new apps, {{name}} joins once they do. If they decline, Install again reuses the same app. | Nếu workspace cần quản trị viên duyệt ứng dụng mới, {{name}} sẽ tham gia khi họ duyệt. Nếu họ từ chối, Cài đặt lại sẽ dùng lại ứng dụng cũ. |  | bỏ | chữ tiếng Anh Muse soát khác bản 1.4.316 (bản mới hơn): để lịch dịch bổ sung làm |
| 80 | VỪA | `bots.slack.setup.waitingDetail` | Finish in Slack. If your workspace needs an admin to approve new apps, {{name}} joins once they do. If they decline, Install again reuses the same app. | Hoàn tất trong Slack. Nếu workspace cần quản trị viên duyệt ứng dụng mới, {{name}} sẽ tham gia khi họ duyệt. Nếu họ từ chối, Cài đặt lại sẽ dùng lại ứng dụng cũ. |  | bỏ | chữ tiếng Anh Muse soát khác bản 1.4.316 (bản mới hơn): để lịch dịch bổ sung làm |
| 81 ★ | VỪA | `bots.templates.workspace-cleanup.line` | Finds finished or abandoned workspaces and offers to remove them. | Tìm các workspace đã xong hoặc bị bỏ dở và đề nghị xóa. | Tìm các workspace đã xong hoặc bị bỏ dở và đề nghị gỡ chúng. | nhận |  |
| 82 | VỪA | `browser.notices.permission.hid` | access to a connected human interface device | quyền truy cập thiết bị giao tiếp người dùng (HID) đã kết nối |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 83 | VỪA | `components.agentSessionContinuation.onlySourceFamilyDetected` | Only Agents sharing the usage limit with {{agent}} are available on this workspace host. Enable or install a different Agent. | Trên máy chủ của workspace này chỉ có các agent dùng chung hạn mức với {{agent}}. Bật hoặc cài đặt một agent khác. | Trên máy chủ của workspace này, chỉ các agent dùng chung hạn mức với {{agent}} mới dùng được. Bật hoặc cài đặt một agent khác. | nhận |  |
| 84 ★ | VỪA | `components.native-chat.antigravityAuth.askApiKeySaved` | Use the Gemini API key saved in Orca instead? | Dùng Gemini API key đã lưu trong Orca? | Thay vào đó, dùng Gemini API key đã lưu trong Orca? | nhận, sửa khác đề xuất |  |
| 85 ★ | VỪA | `components.native-chat.approval.cancelWordsLabel` | Cancel note | Hủy ghi chú |  | bỏ | nút này xóa/hủy phần ghi chú đang nhập (onClick=clear), "Hủy ghi chú" đúng |
| 86 | VỪA | `components.native-chat.automationResult.cleared` | Arrived before the chat was cleared. It won't go to {{name}}. | Đến trước khi cuộc trò chuyện bị xóa. Nội dung này sẽ không được gửi tới {{name}}. | Đến trước khi nội dung cuộc trò chuyện bị xóa. Nội dung này sẽ không được gửi tới {{name}}. | nhận |  |
| 87 | VỪA | `components.native-chat.failureWords.autoPermissionUnavailable` | {{agent}} doesn't offer Approve for me on this computer or account. Choose another permission, then retry your message. | {{agent}} không hỗ trợ Duyệt thay tôi trên máy hoặc tài khoản này. Chọn quyền khác, rồi thử lại tin nhắn. | {{agent}} không hỗ trợ Duyệt thay tôi trên máy hoặc tài khoản này. Chọn chế độ quyền khác, rồi thử lại tin nhắn. | nhận |  |
| 88 | VỪA | `components.native-chat.failureWords.permissionCheckUnavailable` | {{agent}} couldn't check tool permissions. Some actions did not run. You can continue in this chat. | {{agent}} không thể kiểm tra quyền dùng công cụ. Một số thao tác chưa được chạy. Có thể tiếp tục trong cuộc trò chuyện này. | {{agent}} không thể kiểm tra quyền dùng công cụ. Một số thao tác đã không chạy. Có thể tiếp tục trong cuộc trò chuyện này. | nhận |  |
| 89 | VỪA | `components.native-chat.slashCommandDescriptions.clearConversation` | Clear the conversation | Xóa cuộc trò chuyện | Xóa nội dung cuộc trò chuyện | nhận |  |
| 90 ★ | VỪA | `components.native-chat.subagents.beforeClear` | This subagent ran before the chat was cleared | Subagent này đã chạy trước khi cuộc trò chuyện bị xóa | Subagent này đã chạy trước khi nội dung cuộc trò chuyện bị xóa | nhận |  |
| 91 | VỪA | `components.native-chat.taskList.removed` | Removed {{task}} | Đã xóa {{task}} | Đã gỡ {{task}} | nhận |  |
| 92 | VỪA | `components.native-chat.usage.confirmReset` | This uses one Codex rate-limit reset credit for {{account}} and resets its current usage limit immediately. | Thao tác này dùng một lượt đặt lại hạn mức Codex của {{account}} và đặt lại ngay hạn mức dùng hiện tại. | Thao tác này dùng một credit đặt lại hạn mức Codex của {{account}} và đặt lại ngay hạn mức dùng hiện tại. | nhận, sửa khác đề xuất |  |
| 93 | VỪA | `components.native-chat.workerDock.clearAllLabel_one` | Clear failed worker | Xóa worker bị lỗi | Gỡ worker bị lỗi | nhận |  |
| 94 | VỪA | `components.native-chat.workerDock.clearFailedWorkers` | Clear failed workers | Xóa worker bị lỗi | Gỡ worker bị lỗi | nhận, sửa khác đề xuất |  |
| 95 | VỪA | `components.native-chat.writeNotice.conversationCleared` | This conversation has been cleared. | Cuộc trò chuyện này đã bị xóa. | Nội dung cuộc trò chuyện này đã bị xóa. | nhận |  |
| 96 | VỪA | `components.onboarding.yoloPermissions.overridePrecedence` | Individual agent permissions can override this switch. | Quyền riêng của từng agent có thể ghi đè công tắc này. |  | bỏ | "ghi đè" là cách dịch override chuẩn |
| 97 | VỪA | `components.settings.agents.deleteHistoryWithWorkspace.cliConfirmDescription` | Orca will delete Claude Code and Codex chats from workspaces that no longer exist, including ones deleted before today. Chats from workspaces you still have are kept. Deleted chats can't be recovered. | Orca sẽ xóa các cuộc trò chuyện Claude Code và Codex từ những workspace không còn tồn tại, gồm cả các workspace đã xóa trước hôm nay. Cuộc trò chuyện từ workspace bạn vẫn còn giữ sẽ được giữ lại. Không thể khôi phục cuộc trò chuyện đã xóa. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 98 ★ | VỪA | `components.settings.agents.deleteHistoryWithWorkspace.legacyTitle` | Delete agent chats with workspaces | Xóa cuộc trò chuyện của agent cùng workspace |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 99 | VỪA | `components.settings.recoverServer.titleGeneric` | Clear the old lock? | Xóa khóa cũ? |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 100 | VỪA | `components.settings.recoverServer.titleOnHost` | Clear the old lock on {{host}}? | Xóa khóa cũ trên {{host}}? |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 101 | VỪA | `components.settings.workspaceCleanup.description` | Orca rechecks for unsaved work before removing workspaces. | Orca kiểm tra lại công việc chưa lưu trước khi gỡ workspace. |  | bỏ | giữ phân biệt remove = gỡ (bảng thuật ngữ, yêu cầu giao việc) |
| 102 | VỪA | `components.settings.workspaceCleanup.disableIgnoredFiles.description` | For projects using these cleanup rules, ignored files will no longer prevent automatic cleanup. Files such as .env and local config may be deleted and cannot be recovered. | Với các dự án dùng những quy tắc dọn dẹp này, tệp bị bỏ qua sẽ không còn ngăn việc dọn dẹp tự động. Các tệp như .env và cấu hình cục bộ có thể bị xóa và không khôi phục được. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 103 | VỪA | `components.settings.workspaceCleanup.enable.description_one` | 1 workspace matches right now. It'll be deleted a few seconds after you turn this on. | Hiện có {{count}} workspace khớp. Workspace này sẽ bị xóa vài giây sau khi bật. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 104 | VỪA | `components.settings.workspaceCleanup.rules.deleteDescription` | Delete removes the workspace and its folder. | Xóa sẽ gỡ workspace và thư mục của nó. | Xóa sẽ xóa workspace và thư mục của nó. | nhận |  |
| 105 | VỪA | `components.settings.workspaceCleanup.rules.orchestrationWorkers` | Delete released worker workspaces | Xóa workspace của worker đã được giải phóng |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 106 | VỪA | `ephemeralVm.errors.destroyExited` | Destroy exited with code {{exitCode}}. | Hủy VM đã thoát với mã {{exitCode}}. | Lệnh hủy VM đã kết thúc với mã {{exitCode}}. | nhận |  |
| 107 | VỪA | `ephemeralVm.errors.destroyExitedWithoutCode` | Destroy exited with code unknown. | Hủy VM đã thoát với mã không xác định. | Lệnh destroy đã thoát với mã không xác định. | nhận |  |
| 108 | VỪA | `ephemeralVm.errors.provisionInterrupted` | Orca stopped while this VM was being created. Destroy it to release any provider resources. | Orca đã dừng khi VM này đang được tạo. Hủy VM để giải phóng tài nguyên của nhà cung cấp. |  | bỏ | destroy = "Hủy VM" nhất quán trong gói |
| 109 | VỪA | `jira.board.queryTooLong` | The Jira query is too long. Shorten the query or clear filters. | Truy vấn Jira quá dài. Rút gọn truy vấn hoặc bỏ bớt bộ lọc. | Truy vấn Jira quá dài. Rút gọn truy vấn hoặc bỏ lọc. | nhận, sửa khác đề xuất |  |
| 110 | VỪA | `jira.statusFilters.manualQuery` | Status filters apply to preset views. Clear the search to use them. | Bộ lọc trạng thái chỉ áp dụng cho các chế độ xem có sẵn. Xóa nội dung tìm kiếm để dùng bộ lọc. | Bộ lọc trạng thái áp dụng cho các chế độ xem có sẵn. Xóa nội dung tìm kiếm để dùng bộ lọc. | nhận |  |
| 111 ★ | VỪA | `projectViews.error.rateLimitNearlyExhausted` | GitHub rate limit nearly exhausted ({{remaining}}/{{limit}} left). Resets in ~{{minutes}}m. | Hạn mức GitHub sắp hết (còn lại {{remaining}}/{{limit}}). Làm mới sau ~{{minutes}} phút. | Sắp chạm giới hạn tần suất GitHub (còn lại {{remaining}}/{{limit}}). Làm mới sau ~{{minutes}} phút. | nhận, sửa khác đề xuất |  |
| 112 | VỪA | `runtime.remoteServerPairingErrors.alreadyPairedManagedDeployment` | This server is already paired as "{{name}}". Orca runs this server on an SSH host for you; its pairing cannot be replaced or removed here. To decommission it, run `orca environment stop --environment <name> --yes` or use Settings > Orca on your SSH hosts; for a host that is gone, run `orca environment forget --environment <name> --yes`. | Server này đã được ghép nối với tên "{{name}}". Orca tự chạy server này trên một máy chủ SSH; không thể thay thế hoặc gỡ ghép nối của nó tại đây. Để ngừng sử dụng, chạy `orca environment stop --environment <name> --yes` hoặc dùng Cài đặt > Orca trên máy chủ SSH; với máy chủ không còn tồn tại, chạy `orca environment forget --environment <name> --yes`. |  | bỏ | "ngừng sử dụng" đúng nghĩa decommission |
| 113 | VỪA | `settings.bots.tools.details.commandWarning` | The command runs in this bot’s home folder on this computer. Adding or saving can start it during the native check. Only add software you trust. | Lệnh chạy trong thư mục home của bot này trên máy tính này. Khi thêm hoặc lưu, lệnh có thể được khởi động trong bước kiểm tra gốc. Chỉ thêm phần mềm bạn tin cậy. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 114 | VỪA | `settings.browser.extensions.removeDescription` | It is removed from every Orca browser profile, with its saved data. | Tiện ích sẽ bị gỡ khỏi mọi hồ sơ trình duyệt Orca, cùng dữ liệu đã lưu. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 115 | VỪA | `settings.browser.extensions.removeUnpackedDescription` | It is removed from every Orca browser profile, with its saved data. The folder on disk stays where it is. | Tiện ích sẽ bị gỡ khỏi mọi hồ sơ trình duyệt Orca, cùng dữ liệu đã lưu. Thư mục trên ổ đĩa vẫn được giữ nguyên. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 116 | VỪA | `settings.browser.passwords.deleteAllConfirmDescription` | All saved passwords, notes, and never-save sites in the {{profile}} profile will be permanently deleted. This can’t be undone. | Mọi mật khẩu, ghi chú và trang không bao giờ lưu trong hồ sơ {{profile}} sẽ bị xóa vĩnh viễn. Không thể hoàn tác. | Mọi mật khẩu, ghi chú và danh sách trang không bao giờ lưu mật khẩu trong hồ sơ {{profile}} sẽ bị xóa vĩnh viễn. Không thể hoàn tác. | nhận |  |
| 117 | VỪA | `settings.browser.passwords.noReauth` | This computer can’t confirm it’s you with Touch ID, so passwords show and fill without a check. | Máy tính này không thể xác nhận danh tính bằng Touch ID, nên mật khẩu được hiện và điền mà không cần kiểm tra. | Máy tính này không thể xác nhận danh tính bằng Touch ID, nên mật khẩu được hiện và điền mà không xác minh. | nhận, sửa khác đề xuất |  |
| 118 ★ | VỪA | `settings.recoverServer.errors.clearedButDidNotStartDetail` | The lock was cleared, but this host’s Orca server did not start: {{detail}} | Đã xóa khóa, nhưng server Orca của máy chủ này không khởi động được: {{detail}} | Đã gỡ khóa chặn, nhưng server Orca của máy chủ này không khởi động được: {{detail}} | nhận, sửa khác đề xuất |  |
| 119 ★ | VỪA | `settings.recoverServer.errors.clearedButDidNotStartOutcome` | The lock was cleared, but this host’s Orca server did not start ({{outcome}}); reconnect to start it. | Đã xóa khóa, nhưng server Orca của máy chủ này không khởi động được ({{outcome}}); kết nối lại để khởi động. | Đã gỡ khóa chặn, nhưng server Orca của máy chủ này không khởi động được ({{outcome}}); kết nối lại để khởi động. | nhận, sửa khác đề xuất |  |
| 120 | VỪA | `settings.ssh.errors.permissionDeniedPublickey` | Permission denied (publickey) | Không có quyền truy cập (publickey) | Quyền truy cập bị từ chối (publickey) | nhận |  |
| 121 | VỪA | `settings.terminal.limit.environment` | This Orca instance has a terminal limit set by its environment. Remove the override on this host to edit it here. | Phiên bản Orca này có giới hạn terminal do môi trường đặt. Gỡ giá trị ghi đè trên máy này để chỉnh sửa tại đây. | Instance Orca này có giới hạn terminal do môi trường đặt. Gỡ giá trị ghi đè trên máy này để chỉnh sửa tại đây. | nhận |  |
| 122 | VỪA | `sourceControl.branchPicker.dirty_other` | Commit or discard {{count}} changed files before switching branches. | Commit hoặc hủy bỏ {{count}} tệp đã thay đổi trước khi chuyển nhánh. | Commit hoặc bỏ các thay đổi trong {{count}} tệp trước khi chuyển nhánh. | nhận |  |
| 123 | VỪA | `sourceControl.discard.discardAll` | Discard all | Hủy tất cả |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 124 | VỪA | `terminal.claudeOldTerminalBanner.title` | This terminal was opened before Orca's Claude account update, so claude here uses System default's login. | Terminal này được mở trước bản cập nhật tài khoản Claude của Orca, nên claude ở đây dùng thông tin đăng nhập của System default. | Terminal này được mở trước bản cập nhật tài khoản Claude của Orca, nên claude ở đây dùng phiên đăng nhập của System default. | nhận |  |
| 125 | VỪA | `terminal.sessionSaveFailure.capacity` | The device saving this terminal reported full storage or an exceeded storage quota. Free space on that device, then try again. | Thiết bị lưu terminal này báo bộ nhớ đã đầy hoặc vượt hạn mức lưu trữ. Giải phóng dung lượng trên thiết bị đó rồi thử lại. | Thiết bị lưu terminal này báo dung lượng lưu trữ đã đầy hoặc vượt hạn mức lưu trữ. Giải phóng dung lượng trên thiết bị đó rồi thử lại. | nhận |  |
| 126 | VỪA | `workspaceCleanup.removal.toast.reason.hostOwnerUnclear` | Host owner unclear | Không rõ máy chủ sở hữu | Không rõ chủ sở hữu của máy chủ | nhận |  |
| 127 | VỪA | `workspaceDeletion.detachedCommitsNotSavedTitle` | Workspace deleted, but its commits weren't saved | Đã xóa workspace nhưng không lưu được các commit |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 128 | VỪA | `worktree.delete.taskBatchDescription` | Removes these workspaces from Orca and deletes their Git worktrees, including ignored files. Original repositories and linked folders are kept. | Gỡ các workspace này khỏi Orca và xóa các worktree Git của chúng, kể cả các tệp bị bỏ qua. Các repo gốc và thư mục liên kết được giữ lại. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 129 | VỪA | `worktree.delete.taskUnavailable` | Orca couldn’t check every repository. Restore missing checkouts to their original paths and try again. | Orca không thể kiểm tra mọi repo. Khôi phục các bản checkout bị thiếu về đường dẫn ban đầu rồi thử lại. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 130 | VỪA | `worktree.setupTrust.alwaysTrustScope` | Always trust runs future <code>orca.yaml</code> changes in <repo/> without asking. | Luôn tin cậy sẽ chạy các thay đổi <code>orca.yaml</code> sau này trong <repo/> mà không hỏi lại. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 131 | VỪA | `wslDriveProject.blocker.wslWorktrees` | WSL Git created these workspaces, and Git for Windows cannot read them: {{paths}}. Choose Repair to point them at Windows paths (git in WSL terminals then can’t use them, as with workspaces Git for Windows creates), remove them, or keep this project on WSL Git. | Các workspace này do Git trong WSL tạo và Git for Windows không đọc được: {{paths}}. Chọn Sửa chữa để trỏ chúng sang đường dẫn Windows (khi đó git trong terminal WSL sẽ không dùng được chúng, giống như các workspace do Git for Windows tạo), xóa chúng, hoặc giữ dự án này dùng Git trong WSL. | Các workspace này do Git trong WSL tạo và Git for Windows không đọc được: {{paths}}. Chọn Sửa chữa để trỏ chúng sang đường dẫn Windows (khi đó git trong terminal WSL sẽ không dùng được chúng, giống như các workspace do Git for Windows tạo), gỡ chúng, hoặc giữ dự án này dùng Git trong WSL. | nhận |  |
| 132 | VỪA | `wslDriveUnc.blocker.wslWorktrees` | WSL Git created these workspaces, and Git for Windows cannot read them: {{paths}}. Remove them, or keep opening this project through WSL. | Các workspace này do Git trong WSL tạo nên Git for Windows không đọc được: {{paths}}. Xóa chúng, hoặc tiếp tục mở dự án này qua WSL. | Các workspace này do Git trong WSL tạo nên Git for Windows không đọc được: {{paths}}. Gỡ chúng, hoặc tiếp tục mở dự án này qua WSL. | nhận |  |
| 133 | VỪA | `wslDriveUnc.offline.projectSplit` | This project also holds a repository that isn’t on a Windows drive, so Orca can’t open it at {{drivePath}}. You can remove it from Orca. Your files stay where they are. | Dự án này còn chứa một repo không nằm trên ổ đĩa Windows nên Orca không thể mở dự án tại {{drivePath}}. Có thể gỡ dự án khỏi Orca. Các tệp vẫn giữ nguyên chỗ cũ. |  | bỏ | chữ tiếng Anh Muse soát khác bản 1.4.316 (bản mới hơn): để lịch dịch bổ sung làm |
| 134 | NHẸ | `accounts.antigravity.apiKey` | Gemini API key | Khóa API Gemini | API key Gemini | nhận |  |
| 135 | NHẸ | `accounts.antigravity.apiKeyGet` | Get API key | Lấy khóa API | Lấy API key | nhận |  |
| 136 | NHẸ | `accounts.antigravity.apiKeyPlaceholder` | Paste your API key | Dán khóa API của bạn | Dán API key của bạn | nhận |  |
| 137 | NHẸ | `accounts.managedData.description` | Run this command on the Orca host. Your choice applies to new explicit launches there. Direct SSH relay and Windows-hosted WSL launches use their own credentials. | Chạy lệnh này trên máy chủ Orca. Lựa chọn của bạn áp dụng cho các lần khởi chạy chỉ định rõ mới trên máy đó. Relay SSH trực tiếp và các lần khởi chạy WSL trên máy chủ Windows dùng thông tin xác thực riêng. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 138 ★ | NHẸ | `accounts.managedData.removeDescription` | Stop agents using this profile first. Removal deletes its saved credentials and conversation data. Your system login stays unchanged. | Dừng các agent đang dùng hồ sơ này trước. Thao tác xóa sẽ xóa thông tin đăng nhập đã lưu và dữ liệu cuộc trò chuyện của hồ sơ. Thông tin đăng nhập hệ thống của bạn không thay đổi. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 139 | NHẸ | `accounts.managedData.removeTitle` | Remove managed account? | Xóa tài khoản được quản lý? |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 140 | NHẸ | `auto.components.ManagedSignInGate.signInAction` | Sign in with your organization | Đăng nhập bằng tổ chức của bạn |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 141 | NHẸ | `auto.components.NewWorkspaceComposerCard.destroyConfigured` | destroy configured | đã cấu hình destroy | đã cấu hình lệnh hủy | nhận, sửa khác đề xuất |  |
| 142 | NHẸ | `auto.components.agent-workspace-trust-decision.trust-repository` | Trust project | Tin tưởng dự án |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 143 | NHẸ | `auto.components.automations.AutomationsPage.moveOriginalKept` | Created on {host}, but the original could not be deleted. Remove it on the old host. | Đã tạo trên {host}, nhưng không thể xóa bản gốc. Xóa bản gốc trên máy chủ cũ. | Đã tạo trên {host}, nhưng không thể xóa bản gốc. Gỡ bản gốc khỏi máy chủ cũ. | nhận |  |
| 144 | NHẸ | `auto.components.automations.runWorkspaceDisplay.namedRemoved` | {{name}} was removed | {{name}} đã bị xóa | {{name}} đã bị gỡ | nhận |  |
| 145 | NHẸ | `auto.components.automations.runWorkspaceDisplay.removed` | Removed | Đã xóa | Đã gỡ | nhận |  |
| 146 | NHẸ | `auto.components.browser.pane.annotate.use.browser.page.grab.annotations.limitReached` | Limit of {{limit}} annotations reached. Send, delete or clear some to add more. | Đã đạt giới hạn {{limit}} chú thích. Gửi, xóa bớt hoặc xóa hết để thêm mới. |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 147 | NHẸ | `auto.components.jira.connect.dialog.730d973bae` | Personal access token | Personal access token |  | bỏ | thuật ngữ token giữ nguyên, "Personal access token/Access token" đang giữ tiếng Anh nhất quán |
| 148 | NHẸ | `auto.components.linear.api.key.dialog.d56d3629f4` | Prefer full access when Orca should show every team the account can access in that workspace. Restricted keys only expose permitted teams, and private teams require the key owner to have access. | Nên chọn quyền truy cập đầy đủ nếu muốn Orca hiện mọi team mà tài khoản truy cập được trong workspace đó. Key bị giới hạn chỉ hiện các team được cấp quyền, còn team riêng tư yêu cầu chủ sở hữu key có quyền truy cập. | Nên chọn quyền truy cập đầy đủ nếu muốn Orca hiện mọi team mà tài khoản truy cập được trong workspace đó. Key giới hạn quyền chỉ hiện các team được cấp quyền, còn team riêng tư yêu cầu chủ sở hữu key có quyền truy cập. | nhận |  |
| 149 | NHẸ | `auto.components.right.sidebar.source.control.branch.line.total.chip.52c366d88d` | {{value0}} lines deleted | Xóa {{value0}} dòng | Đã xóa {{value0}} dòng | nhận, sửa khác đề xuất |  |
| 150 | NHẸ | `auto.components.right.sidebar.source.control.branch.line.total.chip.7f3e1a9c24` | {{value0}} — generated: {{value1}} lines added, {{value2}} lines deleted | {{value0}} — mã sinh tự động: thêm {{value1}} dòng, xóa {{value2}} dòng |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 151 | NHẸ | `auto.components.right.sidebar.source.control.commit.area.0904be2505` | Clear the message to regenerate. | Xóa thông điệp để tạo lại. | Xóa nội dung để tạo lại. | nhận |  |
| 152 | NHẸ | `auto.components.right.sidebar.source.control.discard.dialog.15efa778e3` | Discard | Hủy bỏ |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 153 | NHẸ | `auto.components.settings.AccountsPane.0335bd31d5` | Paste the full opencode.ai Cookie header, including __Host-console_session, for rate limit fetching. | Dán toàn bộ header Cookie của opencode.ai, gồm cả __Host-console_session, để lấy hạn mức. |  | bỏ | "rate limit fetching" → "lấy hạn mức" đủ nghĩa |
| 154 | NHẸ | `auto.components.settings.AccountsPane.973741a871` | Keep existing Gemini CLI sessions available. Gemini credentials do not sign you into Antigravity. | Giữ các phiên Gemini CLI hiện có. Thông tin xác thực Gemini không đăng nhập vào Antigravity. | Giữ các phiên Gemini CLI hiện có khả dụng. Thông tin xác thực Gemini không giúp bạn đăng nhập vào Antigravity. | nhận |  |
| 155 | NHẸ | `auto.components.settings.AgentSkillSetupPanel.setupCommandFailed` | The setup command exited with code {{value0}}. This error will clear after a successful retry. | Lệnh thiết lập đã thoát với mã {{value0}}. Lỗi này sẽ được xóa sau khi thử lại thành công. | Lệnh thiết lập đã thoát với mã {{value0}}. Lỗi này sẽ tự biến mất sau khi thử lại thành công. | nhận |  |
| 156 | NHẸ | `auto.components.settings.AutoRenameBranchFromWorkSetting.commandTemplateDescription` | Include the <promptLink>built-in prompt</promptLink> with <basePrompt>{basePrompt}</basePrompt>. Use <firstPrompt>{firstPrompt}</firstPrompt> and <assistantMessage>{assistantMessage}</assistantMessage> for context. Orca adds your prefix to the generated name (e.g. <example>fix-login-flow</example>). | Đưa <promptLink>prompt tích hợp sẵn</promptLink> vào bằng <basePrompt>{basePrompt}</basePrompt>. Dùng <firstPrompt>{firstPrompt}</firstPrompt> và <assistantMessage>{assistantMessage}</assistantMessage> làm ngữ cảnh. Orca thêm tiền tố của bạn vào tên được tạo (ví dụ: <example>fix-login-flow</example>). | Đưa <promptLink>prompt tích hợp sẵn</promptLink> kèm <basePrompt>{basePrompt}</basePrompt>. Dùng <firstPrompt>{firstPrompt}</firstPrompt> và <assistantMessage>{assistantMessage}</assistantMessage> làm ngữ cảnh. Orca thêm tiền tố của bạn vào tên được tạo (ví dụ: <example>fix-login-flow</example>). | nhận |  |
| 157 | NHẸ | `auto.components.settings.BrowserUseComputerUseNotice.79209b37b9` | Computer Use can control local apps and use existing browser sessions. Install the Orca Computer Use skill and grant privacy permissions on macOS. | Computer Use có thể điều khiển ứng dụng cục bộ và dùng các phiên trình duyệt hiện có. Cài skill Orca Computer Use và cấp quyền quyền riêng tư trên macOS. | Computer Use có thể điều khiển ứng dụng cục bộ và dùng các phiên trình duyệt hiện có. Cài skill Orca Computer Use và cấp quyền riêng tư trên macOS. | nhận |  |
| 158 | NHẸ | `auto.components.settings.DeepSeekAccountsSection.keyDescription` | Paste an API key from platform.deepseek.com. Stored locally, encrypted when the OS supports it, and sent only to api.deepseek.com for balance checks. | Dán khóa API từ platform.deepseek.com. Lưu cục bộ, được mã hóa khi hệ điều hành hỗ trợ, và chỉ gửi tới api.deepseek.com để kiểm tra số dư. | Dán API key từ platform.deepseek.com. Lưu cục bộ, được mã hóa khi hệ điều hành hỗ trợ, và chỉ gửi tới api.deepseek.com để kiểm tra số dư. | nhận |  |
| 159 | NHẸ | `auto.components.settings.DeepSeekAccountsSection.keyOnHostDescription` | Paste an API key from platform.deepseek.com. Stored on {{host}} and sent from there only to api.deepseek.com for balance checks. | Dán khóa API từ platform.deepseek.com. Lưu trên {{host}} và chỉ gửi từ đó tới api.deepseek.com để kiểm tra số dư. | Dán API key từ platform.deepseek.com. Lưu trên {{host}} và chỉ gửi từ đó tới api.deepseek.com để kiểm tra số dư. | nhận |  |
| 160 | NHẸ | `auto.components.settings.DeepSeekAccountsSection.keyOnHostDescriptionNoName` | Paste an API key from platform.deepseek.com. Stored on the remote server and sent from there only to api.deepseek.com for balance checks. | Dán khóa API từ platform.deepseek.com. Lưu trên server từ xa và chỉ gửi từ đó tới api.deepseek.com để kiểm tra số dư. | Dán API key từ platform.deepseek.com. Lưu trên server từ xa và chỉ gửi từ đó tới api.deepseek.com để kiểm tra số dư. | nhận |  |
| 161 | NHẸ | `auto.components.settings.MobilePane.3939fd062c` | Revoking a device disconnects it immediately. | Thu hồi thiết bị sẽ ngắt kết nối thiết bị đó ngay lập tức. |  | bỏ | chữ tiếng Anh Muse soát khác bản 1.4.316 (bản mới hơn): để lịch dịch bổ sung làm |
| 162 | NHẸ | `auto.components.settings.OpenAiTranscriptionKeyDialog.2f797018f0` | API key configured | Đã cấu hình khóa API | Đã cấu hình API key | nhận |  |
| 163 | NHẸ | `auto.components.settings.OpenAiTranscriptionKeyDialog.be6c3f2eba` | Clear key | Xóa khóa | Xóa API key | nhận |  |
| 164 ★ | NHẸ | `auto.components.settings.OpenAiTranscriptionKeyDialog.c3dfb3840e` | API key | Khóa API | API key | nhận |  |
| 165 | NHẸ | `auto.components.settings.PluginRemoveDialog.description` | Its data is removed too. | Dữ liệu của plugin cũng bị xóa. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 166 | NHẸ | `auto.components.settings.PrivacyDiagnosticBundleControls.fd7b3891af` | You opened the review file ({{value0}}). Send that file to support, or discard it. | Bạn đã mở tệp để xem xét ({{value0}}). Gửi tệp đó cho bộ phận hỗ trợ hoặc hủy bỏ. | Bạn đã mở tệp để xem xét ({{value0}}). Gửi tệp đó cho bộ phận hỗ trợ hoặc bỏ tệp đó. | nhận |  |
| 167 | NHẸ | `auto.components.settings.QuickCommandsPane.3d9dc558e8` | This quick command will be removed from your saved list. | Lệnh nhanh này sẽ bị xóa khỏi danh sách đã lưu. | Lệnh nhanh này sẽ bị gỡ khỏi danh sách đã lưu. | nhận |  |
| 168 | NHẸ | `auto.components.settings.RepositoryGitHubAccountSection.ambient` | Default (ambient gh login) | Mặc định (đăng nhập gh của môi trường) | Mặc định (đăng nhập gh sẵn có trong môi trường) | nhận |  |
| 169 | NHẸ | `auto.components.settings.Settings.9b83cc62c2` | macOS privacy access for terminal-launched developer tools. | Quyền riêng tư macOS cho công cụ lập trình chạy từ terminal. | Quyền truy cập riêng tư của macOS cho công cụ lập trình chạy từ terminal. | nhận, sửa khác đề xuất |  |
| 170 | NHẸ | `auto.components.settings.ShortcutRemoveButton.2a9588b1c2` | Remove this binding | Xóa phím tắt này | Gỡ phím tắt này | nhận, sửa khác đề xuất |  |
| 171 | NHẸ | `auto.components.settings.SshPaneToolbar.clearFilter` | Clear filter | Xóa bộ lọc | Bỏ lọc | nhận, sửa khác đề xuất |  |
| 172 | NHẸ | `auto.components.settings.VoiceMicrophoneSetting.accessHint` | Allow microphone access to list input devices. | Cấp quyền truy cập micro để liệt kê các thiết bị đầu vào. | Cho phép truy cập micro để liệt kê các thiết bị đầu vào. | nhận |  |
| 173 | NHẸ | `auto.components.settings.VoicePane.1eac933202` | Opened macOS Privacy & Security. Enable dictation again after granting access. | Đã mở Quyền riêng tư & Bảo mật của macOS. Bật lại nhập bằng giọng nói sau khi cấp quyền. | Đã mở Privacy & Security của macOS. Bật lại nhập bằng giọng nói sau khi cấp quyền. | nhận |  |
| 174 | NHẸ | `auto.components.settings.VoicePane.37aba8bb63` | OpenAI API key cleared | Đã xóa khóa API OpenAI | Đã xóa API key OpenAI | nhận |  |
| 175 ★ | NHẸ | `auto.components.settings.VoicePane.62d2a84d31` | Failed to clear OpenAI API key | Không thể xóa khóa API OpenAI | Không thể xóa API key OpenAI | nhận |  |
| 176 | NHẸ | `auto.components.settings.VoicePane.8572bbb537` | Failed to save OpenAI API key | Không thể lưu khóa API OpenAI | Không thể lưu API key OpenAI | nhận |  |
| 177 | NHẸ | `auto.components.settings.ZcodeCliSetupSection.description` | Sign in to ZCode to use GLM. The quota key only tracks usage. | Đăng nhập ZCode để dùng GLM. Key hạn mức chỉ dùng để theo dõi mức dùng. |  | bỏ | "Key hạn mức" theo đúng quota = hạn mức |
| 178 | NHẸ | `auto.components.settings.ZcodePlanAccountsSection.hostOnly` | Change the plan site and API key in the desktop app on the computer running Orca. | Thay đổi trang của gói và API key trong ứng dụng máy tính trên máy đang chạy Orca. | Thay đổi trang web của gói và API key trong ứng dụng máy tính trên máy đang chạy Orca. | nhận |  |
| 179 | NHẸ | `auto.components.settings.ZcodePlanAccountsSection.usageDescription` | Live quota windows for the linked Coding Plan, refreshed with the status bar usage cycle. | Các khung hạn mức trực tiếp của Coding Plan đã liên kết, được làm mới theo chu kỳ mức dùng của thanh trạng thái. | Các khung thời gian hạn mức trực tiếp của Coding Plan đã liên kết, được làm mới theo chu kỳ mức dùng của thanh trạng thái. | nhận, sửa khác đề xuất |  |
| 180 | NHẸ | `auto.components.settings.ZcodePlanAccountsSection.usingCliHelp` | Orca reads the selected Coding Plan from the ZCode CLI credential store on this computer. Save an API key below to link the plan here instead. | Orca đọc Coding Plan đã chọn từ kho thông tin xác thực của ZCode CLI trên máy tính này. Thay vào đó, lưu khóa API bên dưới để liên kết gói tại đây. | Orca đọc Coding Plan đã chọn từ kho thông tin xác thực của ZCode CLI trên máy tính này. Thay vào đó, lưu API key bên dưới để liên kết gói tại đây. | nhận |  |
| 181 | NHẸ | `auto.components.settings.ZcodePlanAccountsSection.usingCliOnHostHelp` | Orca reads the selected Coding Plan from the ZCode CLI credential store on {{host}}. Save an API key below to link the plan there instead. | Orca đọc Coding Plan đã chọn từ kho thông tin xác thực của ZCode CLI trên {{host}}. Thay vào đó, lưu khóa API bên dưới để liên kết gói tại đó. | Orca đọc Coding Plan đã chọn từ kho thông tin xác thực của ZCode CLI trên {{host}}. Thay vào đó, lưu API key bên dưới để liên kết gói tại đó. | nhận |  |
| 182 | NHẸ | `auto.components.settings.accounts.search.bada4a3218` | Sign in to Google with OAuth credentials from your local Gemini CLI. | Đăng nhập Google bằng thông tin OAuth từ Gemini CLI cục bộ. | Đăng nhập Google bằng thông tin xác thực OAuth từ Gemini CLI cục bộ. | nhận |  |
| 183 | NHẸ | `auto.components.settings.accounts.search.copilot.description` | AI credits read from your Copilot CLI sign-in on this computer. | Tín dụng AI được đọc từ phiên đăng nhập Copilot CLI trên máy này. | AI credit được đọc từ phiên đăng nhập Copilot CLI trên máy này. | nhận |  |
| 184 | NHẸ | `auto.components.settings.accounts.search.copilot.kw.credits` | ai credits | tín dụng ai |  | bỏ | từ khóa tìm kiếm theo §4b "tiếng Việt (tiếng Anh)", bản hiện tại đúng quy ước |
| 185 | NHẸ | `auto.components.settings.accounts.search.cursor.kw.rateLimit` | rate limit | hạn mức tốc độ |  | bỏ | từ khóa tìm kiếm theo §4b "tiếng Việt (tiếng Anh)", bản hiện tại đúng quy ước |
| 186 | NHẸ | `auto.components.settings.accounts.search.e949b08ffb` | rate limit | hạn mức |  | bỏ | từ khóa tìm kiếm theo §4b "tiếng Việt (tiếng Anh)", bản hiện tại đúng quy ước |
| 187 | NHẸ | `auto.components.settings.appearance.search.zcodeUsageDescription` | Show ZCode Coding Plan quota usage in the status bar. | Hiện mức dùng hạn mức gói ZCode Coding Plan trên thanh trạng thái. | Hiện hạn mức đã dùng của gói ZCode Coding Plan trên thanh trạng thái. | nhận |  |
| 188 | NHẸ | `auto.components.settings.integrations.search.faa0b5a0d9` | api key | khóa api | khóa API (api key) | nhận, sửa khác đề xuất |  |
| 189 | NHẸ | `auto.components.settings.recoverServer.none` | There is no lock to clear any more. Reconnect to start this host’s Orca server. | Không còn khóa nào để xóa. Kết nối lại để khởi động server Orca của máy chủ này. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 190 | NHẸ | `auto.components.settings.sshManagedHostRemove.descriptionServerHost` | Orca runs on {{label}}. In Remote Orca Servers, open the ⋯ menu on {{label}} and choose Stop… to remove Orca from the host, or Forget… if the host is gone. Then you can remove this SSH host. | Orca đang chạy trên {{label}}. Trong Server Orca từ xa, mở menu ⋯ trên {{label}} và chọn Dừng… để gỡ Orca khỏi máy chủ, hoặc Quên… nếu máy chủ không còn. Sau đó có thể xóa máy chủ SSH này. | Orca đang chạy trên {{label}}. Trong Server Orca từ xa, mở menu ⋯ trên {{label}} và chọn Dừng… để gỡ Orca khỏi máy chủ, hoặc Quên… nếu máy chủ không còn. Sau đó có thể gỡ máy chủ SSH này. | nhận |  |
| 191 | NHẸ | `auto.components.settings.usageCredentialHost.cookieNeedsDesktop` | {{host}} has no Orca desktop app to send a session cookie from. Save an API key instead. | {{host}} không có ứng dụng Orca cho máy tính để gửi cookie phiên. Thay vào đó, lưu khóa API. | {{host}} không có ứng dụng Orca cho máy tính để gửi cookie phiên. Thay vào đó, lưu API key. | nhận |  |
| 192 | NHẸ | `auto.components.settings.voice.pane.search.2d206de105` | api key | khóa API | khóa API (api key) | nhận, sửa khác đề xuất |  |
| 193 | NHẸ | `auto.components.settings.voice.pane.search.dcc7846641` | Configure the OpenAI API key used for cloud speech-to-text models. | Cấu hình khóa API OpenAI dùng cho các model chuyển giọng nói thành văn bản trên đám mây. | Cấu hình API key OpenAI dùng cho các model chuyển giọng nói thành văn bản trên đám mây. | nhận |  |
| 194 | NHẸ | `auto.components.sidebar.HostRemoveDialog.hostKeepsWorkspaces_one` | Removes {{host}} and its credentials from this computer. Its {{count}} workspace stays in Orca — remote files are not touched. | Gỡ {{host}} và thông tin đăng nhập của nó khỏi máy tính này. {{count}} workspace của máy chủ vẫn được giữ trong Orca — tệp từ xa không bị ảnh hưởng. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 195 | NHẸ | `auto.components.sidebar.HostRemoveDialog.hostKeepsWorkspaces_other` | Removes {{host}} and its credentials from this computer. Its {{count}} workspaces stay in Orca — remote files are not touched. | Gỡ {{host}} và thông tin đăng nhập của nó khỏi máy tính này. {{count}} workspace của máy chủ vẫn được giữ trong Orca — tệp từ xa không bị ảnh hưởng. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 196 | NHẸ | `auto.components.sidebar.OrcaYamlTrustDialog.archiveSharedFolderChangedBody` | <code>orca.yaml</code> changed since you last approved. Every workspace in this project shares the folder <folder/>, and the archive script runs there when this workspace is removed. | <code>orca.yaml</code> đã thay đổi kể từ lần duyệt trước. Mọi workspace trong dự án này dùng chung thư mục <folder/>, và script lưu trữ chạy tại đó khi xóa workspace này. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 197 ★ | NHẸ | `auto.components.sidebar.OrcaYamlTrustDialog.archiveSharedFolderRunBody` | Every workspace in this project shares the folder <folder/>. This project's <code>orca.yaml</code> archive script runs there when this workspace is removed. Only run if you trust <repo/>. | Mọi workspace trong dự án này dùng chung thư mục <folder/>. Script lưu trữ trong <code>orca.yaml</code> của dự án này chạy tại đó khi xóa workspace này. Chỉ chạy nếu bạn tin tưởng <repo/>. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 198 | NHẸ | `auto.components.sidebar.WorktreeContextMenu.deleteWithDescendants` | Delete with Descendants… | Xóa kèm con cháu… | Xóa cả các workspace con… | nhận, sửa khác đề xuất |  |
| 199 | NHẸ | `auto.components.sidebar.delete.worktree.toast.0899ebdb28` | Git already forgot this workspace, but its directory is still on disk. Use Force Delete to remove the orphaned directory. | Git đã bỏ theo dõi workspace này, nhưng thư mục của nó vẫn còn trên đĩa. Dùng Buộc xóa để xóa thư mục mồ côi. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 200 | NHẸ | `auto.components.sidebar.delete.worktree.toast.unstoppedPtyLive` | This workspace still has running terminals, so Orca stopped before deleting any files. Force Delete will kill them and discard any uncommitted work they hold. | Workspace này vẫn còn terminal đang chạy nên Orca đã dừng trước khi xóa tệp nào. Buộc xóa sẽ kết thúc các terminal đó và bỏ mọi thay đổi chưa commit trong đó. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 201 | NHẸ | `auto.components.skills.SkillDelete.reasonPlugin` | Installed by a plugin — remove the plugin instead | Được cài bởi một plugin — gỡ plugin đó | Được cài bởi một plugin — thay vào đó, gỡ plugin đó | nhận, sửa khác đề xuất |  |
| 202 | NHẸ | `auto.components.skills.installResult.removed` | Removed. | Đã xóa. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 203 | NHẸ | `auto.components.skills.managedRemoval.removedPreserved_one` | {{removed}} removed · {{count}} modified skill preserved. | Đã xóa {{removed}} · Giữ lại {{count}} skill đã sửa đổi. | Đã gỡ {{removed}} · Giữ lại {{count}} skill đã sửa đổi. | nhận |  |
| 204 | NHẸ | `auto.components.skills.managedRemoval.removedPreserved_other` | {{removed}} removed · {{count}} modified skills preserved. | Đã xóa {{removed}} · Giữ lại {{count}} skill đã sửa đổi. | Đã gỡ {{removed}} · Giữ lại {{count}} skill đã sửa đổi. | nhận |  |
| 205 | NHẸ | `auto.components.stats.stats.search.d6e9f0a1b2` | credits | tín dụng |  | bỏ | từ khóa tìm kiếm theo §4b "tiếng Việt (tiếng Anh)", bản hiện tại đúng quy ước |
| 206 | NHẸ | `auto.components.status.bar.StatusBar.6d1042aa6f` | This uses one Codex rate-limit reset credit for the active account and resets its current usage limit immediately. | Thao tác này dùng một lượt đặt lại hạn mức Codex cho tài khoản đang dùng và đặt lại ngay hạn mức dùng hiện tại của tài khoản đó. | Thao tác này dùng một credit đặt lại hạn mức Codex cho tài khoản đang dùng và đặt lại ngay hạn mức dùng hiện tại của tài khoản đó. | nhận, sửa khác đề xuất |  |
| 207 | NHẸ | `auto.components.terminal.pane.TerminalPane.ac112e9036` | Remove title | Xóa tiêu đề | Gỡ tiêu đề | nhận |  |
| 208 | NHẸ | `auto.components.workspace.cleanup.backgroundRemoval.skippedAncestor` | Skipped because a nested workspace could not be removed. | Đã bỏ qua vì không thể xóa một workspace lồng bên trong. | Đã bỏ qua vì không thể gỡ một workspace lồng bên trong. | nhận |  |
| 209 | NHẸ | `auto.components.workspace.cleanup.backgroundRemoval.skippedPendingAncestor` | Skipped because a nested workspace has not finished removing. | Đã bỏ qua vì một workspace lồng bên trong chưa xóa xong. | Đã bỏ qua vì một workspace lồng bên trong chưa gỡ xong. | nhận |  |
| 210 | NHẸ | `auto.hooks.useSettingsNavigationMetadata.65ec7d1968` | macOS privacy access for terminal-launched developer tools. | Quyền riêng tư macOS cho công cụ phát triển chạy từ terminal. | Quyền truy cập riêng tư của macOS cho công cụ phát triển chạy từ terminal. | nhận, sửa khác đề xuất |  |
| 211 | NHẸ | `auto.lib.agentSkillCliPrerequisite.registrationToastDescription` | Approve the system prompt so skill setup can use the Orca CLI command. | Phê duyệt hộp hỏi của hệ thống để phần thiết lập skill có thể dùng lệnh Orca CLI. | Phê duyệt trong hộp hỏi của hệ thống để phần thiết lập skill có thể dùng lệnh Orca CLI. | nhận, sửa khác đề xuất |  |
| 212 | NHẸ | `auto.lib.dropSkipReason.permissionDenied` | Permission denied. | Không có quyền truy cập. | Bị từ chối quyền. | nhận |  |
| 213 | NHẸ | `auto.lib.ephemeralVmWorktreeCreation.sparseCheckoutUnsupported` | Provisioned-root recipes do not support sparse checkout. | Công thức provisioned-root không hỗ trợ sparse checkout. |  | bỏ | "Công thức" là cách dịch recipe đa số trong gói; thống nhất recipe thuộc mục 4 (Muse đang lập bảng) |
| 214 | NHẸ | `auto.lib.rateLimits.errors.antigravityNotEntitled` | Antigravity usage is not available. This account is signed in but not entitled to Antigravity quota. | Không xem được mức dùng Antigravity. Tài khoản này đã đăng nhập nhưng không được cấp hạn mức Antigravity. | Không xem được mức dùng Antigravity. Tài khoản này đã đăng nhập nhưng không có quyền dùng hạn mức Antigravity. | nhận |  |
| 215 | NHẸ | `auto.lib.rateLimits.errors.museApiKeySignIn` | Muse usage is unavailable. Muse is signed in with an API key, not a subscription. | Không có dữ liệu mức dùng Muse. Muse đang đăng nhập bằng API key, không phải gói đăng ký. | Không xem được mức dùng Muse. Muse đang đăng nhập bằng API key, không phải gói đăng ký. | nhận |  |
| 216 | NHẸ | `auto.lib.rateLimits.errors.noSubscriptionApiKeyBilling` | No subscription plan — API key billing | Không có gói đăng ký — tính phí theo khóa API | Không có gói đăng ký — tính phí theo API key | nhận |  |
| 217 | NHẸ | `auto.lib.rateLimits.errors.opencodeCredentialDatabaseUnreadable` | Could not read OpenCode's credential database, so OPENCODE_API_KEY was not used; it may be a Zen key. Add your OpenCode Go key in Settings, or retry. | Không thể đọc cơ sở dữ liệu thông tin xác thực của OpenCode nên chưa dùng OPENCODE_API_KEY; đây có thể là key Zen. Thêm key OpenCode Go trong Cài đặt, hoặc thử lại. | Không thể đọc cơ sở dữ liệu thông tin xác thực của OpenCode nên OPENCODE_API_KEY không được dùng; đây có thể là key Zen. Thêm key OpenCode Go trong Cài đặt, hoặc thử lại. | nhận, sửa khác đề xuất |  |
| 218 | NHẸ | `auto.runtime.bitbucket.credentialsNeedNewerServer` | Update the remote Orca server to save Bitbucket credentials there. | Cập nhật server Orca từ xa để lưu thông tin đăng nhập Bitbucket trên đó. | Cập nhật server Orca từ xa để lưu thông tin xác thực Bitbucket trên đó. | nhận |  |
| 219 | NHẸ | `auto.runtime.runtimeGitWorkingTreeClient.discardStagedNeedsNewerHost` | Safe staged discard needs a newer Orca on this host. Update Orca, or use Unstage and review the changes before discarding. | Hủy thay đổi đã stage an toàn cần Orca mới hơn trên máy chủ này. Cập nhật Orca, hoặc dùng Bỏ stage và xem xét thay đổi trước khi hủy. | Việc hủy an toàn các thay đổi đã stage cần Orca mới hơn trên máy chủ này. Cập nhật Orca, hoặc dùng Bỏ stage và xem xét thay đổi trước khi hủy. | nhận |  |
| 220 ★ | NHẸ | `auto.store.slices.repos.removeProjectHostDisconnected` | Its server is disconnected. Remove it from this desktop now, and Orca removes it from the server when you reconnect. | Server của dự án đang mất kết nối. Xóa khỏi máy này ngay, Orca sẽ xóa khỏi server khi bạn kết nối lại. | Server của dự án đang mất kết nối. Gỡ khỏi máy này ngay, Orca sẽ gỡ khỏi server khi bạn kết nối lại. | nhận |  |
| 221 | NHẸ | `auto.store.slices.workspace.cleanup.agentStartedSinceConfirmation` | An agent is running in this workspace. Delete it again to review stopping the agent. | Một agent đang chạy trong workspace này. Xóa lại để xem xét việc dừng agent. | Một agent đang chạy trong workspace này. Bấm xóa lại để xem lại việc dừng agent. | nhận |  |
| 222 | NHẸ | `auto.store.slices.workspace.cleanup.changedSinceConfirmation` | Workspace changed after confirmation. Refresh to review it before removing. | Workspace đã thay đổi sau khi xác nhận. Làm mới để xem xét lại trước khi xóa. | Workspace đã thay đổi sau khi xác nhận. Làm mới để xem xét lại trước khi gỡ. | nhận |  |
| 223 | NHẸ | `automations.runFailures.hooksReviewBlocked` | The agent is waiting for someone to review new or changed hooks ("Hooks need review"). Open this run and trust them, or remove them. Scheduled runs keep going and succeed once nothing needs review. | Agent đang chờ người xem xét các hook mới hoặc đã thay đổi ("Hook cần xem xét"). Mở lần chạy này và tin cậy chúng, hoặc xóa chúng. Các lần chạy theo lịch vẫn tiếp tục và sẽ thành công khi không còn gì cần xem xét. | Agent đang chờ người xem xét các hook mới hoặc đã thay đổi ("Hook cần xem xét"). Mở lần chạy này và tin cậy chúng, hoặc gỡ chúng. Các lần chạy theo lịch vẫn tiếp tục và sẽ thành công khi không còn gì cần xem xét. | nhận |  |
| 224 | NHẸ | `bots.access.confirmGroupScopeOne` | Everyone in {{groups}} can ask by @mentioning {{name}} in that group, not in DMs. | Mọi người trong {{groups}} có thể hỏi bằng cách @nhắc đến {{name}} trong nhóm đó, không qua tin nhắn riêng. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 225 | NHẸ | `bots.access.fixAsk` | Start new conversations in Ask for approval | Bắt đầu cuộc trò chuyện mới ở chế độ Hỏi để phê duyệt |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 226 | NHẸ | `bots.access.fixAskDone` | New conversations start in Ask for approval. | Cuộc trò chuyện mới bắt đầu ở chế độ Hỏi để phê duyệt. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 227 | NHẸ | `bots.access.reachPermissionUnknown` | New conversations start from Settings → Agents | Cuộc trò chuyện mới bắt đầu theo Cài đặt → Agent |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 228 | NHẸ | `bots.apps.composio.newKeyNeeds` | The new key needs <permission/>. | Khóa mới cần <permission/>. | API key mới cần <permission/>. | nhận |  |
| 229 | NHẸ | `bots.composio.apiKeyLine` | {{line}} · signs in with your API key | {{line}} · đăng nhập bằng khóa API của bạn | {{line}} · đăng nhập bằng API key của bạn | nhận |  |
| 230 | NHẸ | `bots.composio.card.connectKeyNote` | Opens Composio to enter your {{app}} API key. Composio keeps it, not Orca. | Mở Composio để nhập khóa API {{app}}. Composio giữ khóa này, không phải Orca. | Mở Composio để nhập API key {{app}}. Composio giữ API key này, không phải Orca. | nhận |  |
| 231 | NHẸ | `bots.composio.key.label` | Composio API key | Khóa API Composio | API key Composio | nhận |  |
| 232 | NHẸ | `bots.composio.signInAgain` | Needs you to sign in again | Cần đăng nhập lại | Cần bạn đăng nhập lại | nhận |  |
| 233 | NHẸ | `bots.composio.signInOnComposio` | Sign in to {{app}} on Composio’s page. | Đăng nhập {{app}} trên trang của Composio. | Đăng nhập vào {{app}} trên trang của Composio. | nhận |  |
| 234 | NHẸ | `bots.failures.composioKeyCantCreateSessions` | This Composio key can’t create sessions. It needs {{permission}}. | Khóa Composio này không thể tạo phiên. Khóa cần quyền {{permission}}. | API key Composio này không thể tạo phiên. API key cần quyền {{permission}}. | nhận |  |
| 235 | NHẸ | `bots.failures.toolDestinationChanged` | The credential destination changed. Re-enter saved values or remove their rows. | Đích của thông tin xác thực đã thay đổi. Nhập lại các giá trị đã lưu hoặc xóa các dòng của chúng. | Đích của thông tin xác thực đã thay đổi. Nhập lại các giá trị đã lưu hoặc gỡ các dòng của chúng. | nhận |  |
| 236 | NHẸ | `bots.failures.toolSavedValueGone` | That saved value is no longer available. Re-enter it or remove its row. | Giá trị đã lưu đó không còn khả dụng. Nhập lại hoặc xóa dòng của nó. | Giá trị đã lưu đó không còn khả dụng. Nhập lại hoặc gỡ dòng của nó. | nhận |  |
| 237 | NHẸ | `bots.failures.toolValueMissing` | Enter a value for each row, or remove the row. | Nhập giá trị cho mỗi dòng hoặc xóa dòng đó. | Nhập giá trị cho mỗi dòng hoặc gỡ dòng đó. | nhận |  |
| 238 | NHẸ | `bots.google.state.notAllowed` | You didn’t allow it | Bạn chưa cho phép |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 239 | NHẸ | `bots.googleSetup.blocker.keyGone` | This app’s key no longer works: it was removed in Google Cloud. | Khóa của ứng dụng này không còn dùng được: nó đã bị xóa trong Google Cloud. | Khóa của ứng dụng này không còn dùng được: nó đã bị gỡ trong Google Cloud. | nhận |  |
| 240 | NHẸ | `bots.host.signIn.waitingFirstSystemBrowser` | Log in with the Orca account {{host}} should use in your browser. Check the page shows {{code}}. | Đăng nhập trong trình duyệt bằng tài khoản Orca mà {{host}} sẽ dùng. Kiểm tra trang hiển thị mã {{code}}. | Đăng nhập trong trình duyệt bằng tài khoản Orca mà {{host}} cần dùng. Kiểm tra trang hiển thị mã {{code}}. | nhận |  |
| 241 | NHẸ | `bots.imessage.diskHint` | This grants broad file access. Orca opens the Messages database read-only. | Quyền này cho phép truy cập rộng vào các tệp. Orca chỉ mở cơ sở dữ liệu của Tin nhắn ở chế độ chỉ đọc. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 242 | NHẸ | `bots.imessage.permissionHint` | {{name}} needs access to Messages on {{host}} to read and reply. | {{name}} cần quyền truy cập Tin nhắn trên {{host}} để đọc và trả lời. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 243 | NHẸ | `bots.imessage.signIn` | Sign in to Messages as {{name}} on {{host}}. | Đăng nhập Tin nhắn với tư cách {{name}} trên {{host}}. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 244 ★ | NHẸ | `bots.lark.connection.adminLinkCopied` | Admin approval link copied to clipboard | Đã sao chép liên kết phê duyệt của quản trị viên vào bộ nhớ tạm | Đã sao chép liên kết để quản trị viên phê duyệt vào bộ nhớ tạm | nhận, sửa khác đề xuất |  |
| 245 ★ | NHẸ | `bots.lark.connection.hostStartFailedDetail` | Couldn’t start {{service}} on {{host}}. Check file permissions or restart Orca. | Không thể khởi động {{service}} trên {{host}}. Kiểm tra quyền tệp hoặc khởi động lại Orca. | Không thể khởi động {{service}} trên {{host}}. Kiểm tra quyền truy cập tệp hoặc khởi động lại Orca. | nhận |  |
| 246 ★ | NHẸ | `bots.lark.whoCanAsk.groupNoteMany` | Everyone in {{groups}} can ask by @mentioning {{name}} in those groups. They can’t message it directly or approve actions. | Mọi người trong {{groups}} có thể hỏi bằng cách @nhắc đến {{name}} trong các nhóm đó. Họ không thể nhắn tin trực tiếp cho bot hoặc phê duyệt thao tác. |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 247 | NHẸ | `bots.lark.whoCanAsk.groupNoteOne` | Everyone in {{groups}} can ask by @mentioning {{name}} in that group. They can’t message it directly or approve actions. | Mọi người trong {{groups}} có thể hỏi bằng cách @nhắc đến {{name}} trong nhóm đó. Họ không thể nhắn tin trực tiếp cho bot hoặc phê duyệt thao tác. |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 248 | NHẸ | `bots.people.removeAccess` | Remove access… | Gỡ quyền truy cập… |  | bỏ | giữ remove = gỡ; "Thu hồi" dành cho revoke |
| 249 | NHẸ | `bots.templateSkills.lines.workspace-hygiene` | When a workspace is done or abandoned, and what to check before removing it. | Khi nào workspace đã xong hoặc bị bỏ dở, và cần kiểm tra gì trước khi xóa. | Khi nào workspace đã xong hoặc bị bỏ dở, và cần kiểm tra gì trước khi gỡ. | nhận |  |
| 250 | NHẸ | `bots.templates.briefing.example2` | Needs a decision: ORC-902, push permission copy. | Cần quyết định: ORC-902, nội dung chữ về quyền push. |  | bỏ | "push" ở đây không rõ là thông báo đẩy |
| 251 | NHẸ | `bots.templates.ci-failures.needsSetup` | GitHub can’t filter failures by branch yet, so the bot looks at every failure in the repo and skips the ones that don’t matter. Each one costs a turn. | GitHub chưa thể lọc lỗi theo nhánh, nên bot xem mọi lỗi trong repo và bỏ qua những lỗi không liên quan. Mỗi lỗi tốn một lượt. | GitHub chưa thể lọc lỗi theo nhánh, nên bot xem mọi lỗi trong repo và bỏ qua những lỗi không quan trọng. Mỗi lỗi tốn một lượt. | nhận |  |
| 252 | NHẸ | `bots.templates.workspace-cleanup.schedules.weekly-list.what` | Workspaces ready to remove | Workspace sẵn sàng để xóa | Workspace sẵn sàng để gỡ | nhận |  |
| 253 ★ | NHẸ | `bots.toolOauth.callback.denied` | Access wasn’t allowed. You can close this tab. | Quyền truy cập không được cấp. Có thể đóng tab này. |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 254 | NHẸ | `bots.tools.paste.badUrl` | Use an HTTP or HTTPS URL without embedded credentials. | Dùng URL HTTP hoặc HTTPS không chứa thông tin đăng nhập. | Dùng URL HTTP hoặc HTTPS không chứa thông tin xác thực nhúng trong URL. | nhận |  |
| 255 | NHẸ | `bots.usageLimit.hitTip` | {{agent}} hit its usage limit · resets {{time}} | {{agent}} đã hết hạn mức dùng · làm mới lúc {{time}} | {{agent}} đã chạm hạn mức dùng · làm mới lúc {{time}} | nhận |  |
| 256 | NHẸ | `browser.cookieImport.errors.notAuthorized` | Not authorized | Không được cấp quyền | Không có quyền truy cập | nhận |  |
| 257 | NHẸ | `browser.cookieImport.errors.safariFullDiskAccess` | macOS denied access to Safari cookies. Grant Full Disk Access to Orca in System Settings → Privacy & Security → Full Disk Access. | macOS đã từ chối truy cập cookie của Safari. Cấp quyền Full Disk Access cho Orca trong System Settings → Privacy & Security → Full Disk Access. |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 258 | NHẸ | `browser.notices.permission.fileSystem` | access to your files or folders | quyền truy cập tệp hoặc thư mục |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 259 | NHẸ | `browser.passwords.vault.encryptionUnavailable` | OS-backed encryption is unavailable. | Không có mã hóa do hệ điều hành cung cấp. | Mã hóa do hệ điều hành cung cấp hiện không dùng được. | nhận |  |
| 260 | NHẸ | `codeHost.errors.github.rateLimited` | GitHub rate limit hit. Try again in a few minutes. | Đã chạm giới hạn tần suất GitHub. Thử lại sau vài phút. |  | bỏ | đã là "giới hạn tần suất", đúng cách dịch đa số |
| 261 | NHẸ | `components.managed-runtime.removing` | Removing… | Đang xóa… | Đang gỡ… | nhận |  |
| 262 | NHẸ | `components.native-chat.antigravityAuth.askGcloud` | Use your gcloud login (project {{project}}) instead? | Dùng đăng nhập gcloud của bạn (dự án {{project}})? | Thay vào đó, dùng đăng nhập gcloud của bạn (dự án {{project}})? | nhận, sửa khác đề xuất |  |
| 263 | NHẸ | `components.native-chat.antigravityAuth.usageLimit` | This sign-in reached its usage limit. | Lần đăng nhập này đã chạm hạn mức dùng. | Phiên đăng nhập này đã chạm hạn mức dùng. | nhận, sửa khác đề xuất |  |
| 264 | NHẸ | `components.native-chat.approval.declineWords` | Or tell {{agent}} what to do instead… | Hoặc bảo {{agent}} làm việc khác… |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 265 ★ | NHẸ | `components.native-chat.approval.yes` | Yes | Có |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 266 | NHẸ | `components.native-chat.composer.permissionAsk` | Ask for approval | Hỏi để phê duyệt |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 267 ★ | NHẸ | `components.native-chat.composer.permissionAskSharedDescription` | Asks before edits or commands it isn't already allowed to make | Hỏi trước các chỉnh sửa hoặc lệnh chưa được cho phép |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 268 | NHẸ | `components.native-chat.composer.permissionFullAccess` | Full access | Toàn quyền |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 269 | NHẸ | `components.native-chat.failureWords.antigravityApiKeyMissing` | No Gemini API key is saved for Antigravity, and GEMINI_API_KEY isn't set. Add a key under Settings → Accounts → Antigravity. | Chưa lưu khóa API Gemini nào cho Antigravity và GEMINI_API_KEY chưa được đặt. Thêm khóa tại Cài đặt → Tài khoản → Antigravity. | Chưa lưu API key Gemini nào cho Antigravity và GEMINI_API_KEY chưa được đặt. Thêm API key tại Cài đặt → Tài khoản → Antigravity. | nhận |  |
| 270 | NHẸ | `components.native-chat.failureWords.antigravityApiKeyUnreadable` | The Gemini API key saved for Antigravity can't be read on this computer. Save it again under Settings → Accounts → Antigravity. | Không đọc được khóa API Gemini đã lưu cho Antigravity trên máy này. Lưu lại tại Cài đặt → Tài khoản → Antigravity. | Không đọc được API key Gemini đã lưu cho Antigravity trên máy này. Lưu lại tại Cài đặt → Tài khoản → Antigravity. | nhận |  |
| 271 | NHẸ | `components.native-chat.failureWords.fullAccessAsRoot` | {{agent}} won't use Full access while it runs as root. Choose another permission for {{agent}} in Settings → Agents for the computer running this chat, then start a new chat. | {{agent}} sẽ không dùng Toàn quyền khi chạy dưới root. Chọn quyền khác cho {{agent}} tại Cài đặt → Agent cho máy đang chạy cuộc trò chuyện này, rồi bắt đầu cuộc trò chuyện mới. |  | bỏ | "Agent" là tên mục Agents trong gói |
| 272 | NHẸ | `components.native-chat.memoryUpdated.summaryRemoved_one` | {{count}} removed | đã xóa {{count}} | đã gỡ {{count}} | nhận |  |
| 273 | NHẸ | `components.native-chat.queuedMessages.editGone` | This message was already sent or removed. Your edit is in the chat box. | Tin nhắn này đã được gửi hoặc bị xóa. Nội dung bạn sửa đang ở ô trò chuyện. | Tin nhắn này đã được gửi hoặc đã bị gỡ. Nội dung bạn sửa đang ở ô trò chuyện. | nhận |  |
| 274 | NHẸ | `components.native-chat.signIn.title` | Sign in to {{agent}} to start chatting | Đăng nhập {{agent}} để bắt đầu trò chuyện | Đăng nhập vào {{agent}} để bắt đầu trò chuyện | nhận |  |
| 275 | NHẸ | `components.native-chat.slashCommandDescriptions.clearTerminal` | Clear the terminal and start a new chat | Xóa terminal và bắt đầu cuộc trò chuyện mới | Xóa nội dung terminal và bắt đầu cuộc trò chuyện mới | nhận |  |
| 276 | NHẸ | `components.native-chat.usage.outcome.alreadyRedeemed` | That reset credit was already used. | Lượt đặt lại đó đã được dùng. | Credit đặt lại đó đã được dùng. | nhận, sửa khác đề xuất |  |
| 277 | NHẸ | `components.native-chat.usageLimitActions.statusAccountOutOfQuota` | {{account}} is out of quota until {{time}}. | {{account}} đã hết hạn mức đến {{time}}. | {{account}} đã hết hạn mức, đến {{time}} mới dùng lại được. | nhận, sửa khác đề xuất |  |
| 278 | NHẸ | `components.native-chat.workerDock.clearFailed` | Clear failed | Xóa mục thất bại |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 279 | NHẸ | `components.settings.RepositoryHooksSection.folderArchiveDescription` | Local and shared scripts that run before a workspace is removed. | Script cục bộ và dùng chung chạy trước khi xóa workspace. | Script cục bộ và dùng chung chạy trước khi gỡ workspace. | nhận |  |
| 280 ★ | NHẸ | `components.settings.RepositoryHooksSection.folderArchiveFieldDescription` | Runs before a workspace is removed. | Chạy trước khi xóa workspace. | Chạy trước khi gỡ workspace. | nhận |  |
| 281 | NHẸ | `components.settings.TerminalPredictiveEcho.modeAlwaysDescription` | Predict typing once the prompt confirms echo. Skip passwords and screens with hidden cursors. | Dự đoán ký tự gõ khi prompt đã xác nhận echo. Bỏ qua mật khẩu và màn hình ẩn con trỏ. | Dự đoán ký tự gõ khi dấu nhắc lệnh đã xác nhận echo. Bỏ qua mật khẩu và màn hình ẩn con trỏ. | nhận |  |
| 282 | NHẸ | `components.settings.agents.deleteHistoryWithWorkspace.cliTitle` | Delete Claude Code and Codex chats with workspaces | Xóa cuộc trò chuyện Claude Code và Codex cùng workspace |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 283 | NHẸ | `components.settings.voice.openAiCompatible.apiKey` | API Key | Khóa API | API key | nhận |  |
| 284 | NHẸ | `components.settings.workspaceCleanup.activity.chatsDeleted_one` | Deleted 1 chat from a deleted workspace | Đã xóa {{count}} cuộc trò chuyện của workspace đã xóa |  | bỏ | giữ quy tắc bảng thuật ngữ §1.8: khóa _one dịch đúng với mọi số đếm, nên {{count}} là đúng |
| 285 | NHẸ | `components.settings.workspaceCleanup.rules.botWorkspacesDescription` | Delete after the bot’s work lands or after 7 idle days. Keep workspaces with uncommitted changes and retain unmerged branches. | Xóa sau khi việc của bot được đưa vào hoặc sau 7 ngày rảnh. Giữ workspace có thay đổi chưa commit và giữ các nhánh chưa merge. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 286 | NHẸ | `components.settings.workspaceCleanup.status.lastRunFreed_one` | Last run {{when}} removed 1 workspace and freed {{size}}. | Lần chạy gần nhất {{when}} đã xóa 1 workspace và giải phóng {{size}}. | Lần chạy gần nhất {{when}} đã gỡ 1 workspace và giải phóng {{size}}. | nhận |  |
| 287 | NHẸ | `components.settings.wslHosts.account.mobileGroupHeader` | Sign in WSL hosts for direct phone access. | Đăng nhập các máy chủ WSL để truy cập trực tiếp từ điện thoại. | Đăng nhập cho các máy chủ WSL để truy cập trực tiếp từ điện thoại. | nhận |  |
| 288 | NHẸ | `components.workspace.delete.localOnlyFiles.listLabel` | Local-only files that will be deleted | Tệp chỉ có cục bộ sẽ bị xóa |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 289 | NHẸ | `components.workspace.delete.localOnlyFiles.shortPlus` | {{count}}+ local-only | {{count}}+ chỉ có cục bộ |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 290 | NHẸ | `components.workspace.delete.localOnlyFiles.unchecked` | Local-only files could not be fully checked | Không thể kiểm tra đầy đủ tệp chỉ có cục bộ |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 291 | NHẸ | `editor.fileLoad.hostUnresolved` | The host couldn't find this file's workspace. It may have been removed, or the host may not know about it yet. Retry, or close this tab from the tab strip. | Máy chủ không tìm thấy workspace của tệp này. Workspace có thể đã bị xóa, hoặc máy chủ chưa biết đến nó. Thử lại, hoặc đóng tab này trên thanh tab. | Máy chủ không tìm thấy workspace của tệp này. Workspace có thể đã bị gỡ, hoặc máy chủ chưa biết đến nó. Thử lại, hoặc đóng tab này trên thanh tab. | nhận |  |
| 292 | NHẸ | `ephemeralVm.errors.destroyDisabled` | Destroy is disabled for this recipe. | Hủy VM đã bị tắt cho recipe này. | Tính năng hủy VM đã bị tắt cho recipe này. | nhận |  |
| 293 | NHẸ | `jira.favourites.siteMismatch` | Choose a project from the favourite’s Jira site, or clear the project filter. | Chọn một dự án thuộc site Jira của bộ lọc yêu thích, hoặc bỏ lọc dự án. | Chọn một dự án thuộc site Jira của mục yêu thích, hoặc bỏ lọc dự án. | nhận |  |
| 294 | NHẸ | `keybindings.title.terminalClear` | Clear active pane | Xóa nội dung ô đang mở | Xóa nội dung ô đang dùng | nhận |  |
| 295 | NHẸ | `nativeChat.hiddenCharacters.removedMany` | {{count}} hidden characters removed ({{kinds}}). Hidden characters can carry instructions you can't see. | Đã xóa {{count}} ký tự ẩn ({{kinds}}). Ký tự ẩn có thể chứa chỉ dẫn mà bạn không nhìn thấy. | Đã gỡ {{count}} ký tự ẩn ({{kinds}}). Ký tự ẩn có thể chứa chỉ dẫn mà bạn không nhìn thấy. | nhận |  |
| 296 | NHẸ | `perfNotices.orcaChatHistory.nothingChanged` | Nothing was deleted and the setting wasn't changed. | Chưa có gì bị xóa và cài đặt không thay đổi. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 297 | NHẸ | `perfNotices.orcaChatHistory.settingUnknown` | Nothing was deleted. | Chưa có gì bị xóa. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 298 | NHẸ | `projectViews.authHelp.envTokenKeyringFallback` | Your keyring already has a `gh` login that will take over once the env var is gone. | Keyring của bạn đã có một phiên đăng nhập `gh` và sẽ được dùng khi biến môi trường bị gỡ. | Keyring của bạn đã có một phiên đăng nhập `gh` và sẽ tiếp quản khi biến môi trường không còn. | nhận |  |
| 299 | NHẸ | `projectViews.authHelp.envTokenRemoveWindows` | Find where `{{varName}}` is set (System or User environment variables, or your PowerShell profile), remove it, then restart Orca so the new environment is picked up. | Tìm nơi đặt `{{varName}}` (biến môi trường System hoặc User, hoặc hồ sơ PowerShell), xóa nó, rồi khởi động lại Orca để nhận môi trường mới. | Tìm nơi đặt `{{varName}}` (biến môi trường System hoặc User, hoặc hồ sơ PowerShell), gỡ nó, rồi khởi động lại Orca để nhận môi trường mới. | nhận |  |
| 300 | NHẸ | `projectViews.authHelp.missingScopesDetail` | Run the refresh command in a terminal. It will open a browser to authorize the new scopes, then come back here and reload. | Chạy lệnh làm mới trong terminal. Lệnh sẽ mở trình duyệt để cấp quyền cho các scope mới, sau đó quay lại đây và tải lại. |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 301 | NHẸ | `projectViews.error.rateLimited` | GitHub rate limit hit. Try again in a few minutes. | Đã chạm hạn mức GitHub. Thử lại sau vài phút. | Đã chạm giới hạn tần suất GitHub. Thử lại sau vài phút. | nhận, sửa khác đề xuất |  |
| 302 | NHẸ | `resourceManager.cleanup.workspacesSub` | Remove merged or stale worktrees | Xóa các worktree đã merge hoặc cũ | Gỡ các worktree đã merge hoặc không còn dùng | nhận, sửa khác đề xuất |  |
| 303 | NHẸ | `runtime.remoteServerPairingErrors.managedDeployment` | Orca runs this server on an SSH host for you; its pairing cannot be replaced or removed here. To decommission it, run `orca environment stop --environment <name> --yes` or use Settings > Orca on your SSH hosts; for a host that is gone, run `orca environment forget --environment <name> --yes`. | Orca tự chạy server này trên một máy chủ SSH; không thể thay thế hoặc gỡ ghép nối của nó tại đây. Để ngừng sử dụng, chạy `orca environment stop --environment <name> --yes` hoặc dùng Cài đặt > Orca trên máy chủ SSH; với máy chủ không còn tồn tại, chạy `orca environment forget --environment <name> --yes`. |  | bỏ | "ngừng sử dụng" đúng nghĩa decommission |
| 304 | NHẸ | `settings.agents.autoUnsupported` | Approve for me needs a newer Orca on this host. | Duyệt giúp tôi cần phiên bản Orca mới hơn trên máy chủ này. | Duyệt thay tôi cần phiên bản Orca mới hơn trên máy chủ này. | nhận |  |
| 305 | NHẸ | `settings.agents.permissionWithoutAuto` | Agents without Approve for me | Agent không hỗ trợ Duyệt giúp tôi | Agent không hỗ trợ Duyệt thay tôi | nhận |  |
| 306 | NHẸ | `settings.bots.askRemoveAccess` | Ask before removing access | Hỏi trước khi gỡ quyền truy cập |  | bỏ | giữ remove = gỡ; "Thu hồi" dành cho revoke |
| 307 | NHẸ | `settings.bots.askRemoveAccessDescription` | Confirm before someone you shared a bot with loses access. | Xác nhận trước khi người được chia sẻ bot mất quyền truy cập. | Xác nhận trước khi người bạn đã chia sẻ bot cùng mất quyền truy cập. | nhận |  |
| 308 | NHẸ | `settings.bots.tools.details.authHint` | If the server needs browser sign-in, Sign in appears after its native check. | Nếu server cần đăng nhập qua trình duyệt, nút Đăng nhập sẽ xuất hiện sau bước kiểm tra gốc. | Nếu server cần đăng nhập qua trình duyệt, nút Đăng nhập sẽ xuất hiện sau bước kiểm tra tích hợp sẵn. | nhận |  |
| 309 | NHẸ | `settings.bots.tools.details.commandWarningOnHost` | The command runs in this bot’s home folder on {{host}}. Adding or saving can start it during the native check. Only add software you trust. | Lệnh chạy trong thư mục home của bot này trên {{host}}. Khi thêm hoặc lưu, lệnh có thể được khởi động trong bước kiểm tra gốc. Chỉ thêm phần mềm bạn tin cậy. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 310 | NHẸ | `settings.browser.passwords.form.duplicate` | A password for this username is already saved for this site. | Đã lưu mật khẩu cho tên người dùng này trên trang này. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 311 ★ | NHẸ | `settings.browser.passwords.lastUsed` | Used {{when}} | Dùng {{when}} | Đã dùng {{when}} | nhận |  |
| 312 | NHẸ | `settings.browser.passwords.offerToSave` | Offer to save passwords | Đề nghị lưu mật khẩu | Hỏi có lưu mật khẩu không | nhận |  |
| 313 | NHẸ | `settings.browser.passwords.unavailableTitle` | Saved passwords are off on this computer | Mật khẩu đã lưu bị tắt trên máy tính này | Tính năng lưu mật khẩu đang tắt trên máy tính này | nhận |  |
| 314 | NHẸ | `settings.chat.names.clearCliArguments` | Clear CLI arguments to use each chat’s agent. | Xóa tham số CLI để dùng agent của từng cuộc trò chuyện. |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 315 ★ | NHẸ | `settings.deleteAccount.dialogTitle` | Delete your Orca account? | Xóa tài khoản Orca? |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 316 | NHẸ | `settings.deleteAccount.teamBlockedDescription` | Self-serve deletion is for accounts that aren’t in a team. | Chỉ có thể tự xóa tài khoản không thuộc nhóm nào. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 317 | NHẸ | `settings.mcpServers.move.line` | Add or reuse this host’s server entry. Orca tries to remove eligible copies from the settings for {{agents}}. It backs up each file before editing it. | Thêm hoặc dùng lại mục server của máy chủ này. Orca sẽ thử gỡ các bản sao đủ điều kiện khỏi cài đặt của {{agents}}. Orca sao lưu từng tệp trước khi chỉnh sửa. | Thêm hoặc dùng lại mục server của máy chủ này. Orca thử gỡ các bản sao đủ điều kiện khỏi cài đặt của {{agents}}. Orca sao lưu từng tệp trước khi chỉnh sửa. | nhận |  |
| 318 | NHẸ | `settings.project.env.remove` | Remove environment variable | Xóa biến môi trường | Gỡ biến môi trường | nhận |  |
| 319 | NHẸ | `settings.project.env.removedToast` | Removed {{key}} | Đã xóa {{key}} | Đã gỡ {{key}} | nhận |  |
| 320 | NHẸ | `settings.recoverServer.errors.serverTooOld` | This host’s Orca server is too old for Orca to clear the lock from here. | Server Orca của máy chủ này quá cũ để Orca có thể xóa khóa từ đây. | Server Orca của máy chủ này quá cũ để Orca có thể gỡ khóa chặn từ đây. | nhận, sửa khác đề xuất |  |
| 321 | NHẸ | `settings.ssh.errors.permissionDenied` | Permission denied | Không có quyền truy cập | Quyền truy cập bị từ chối | nhận |  |
| 322 | NHẸ | `settings.terminal.windows.administratorSearchDescription` | See Orca’s Windows permissions or restart with administrator approval. | Xem quyền Windows của Orca hoặc khởi động lại với phê duyệt quản trị viên. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 323 | NHẸ | `sidebar.wslHosts.statusDetails.removalUnrecorded` | Orca couldn’t record what this Remove left running: {{detail}} | Orca không thể ghi lại những gì lần gỡ này còn để chạy: {{detail}} | Orca không thể ghi lại những gì vẫn đang chạy sau lần gỡ này: {{detail}} | nhận |  |
| 324 | NHẸ | `sparsePreset.updateServerToRemove` | Update Orca on this project’s server to remove its presets. | Cập nhật Orca trên server của dự án này để xóa các preset của nó. | Cập nhật Orca trên server của dự án này để gỡ các preset của nó. | nhận |  |
| 325 | NHẸ | `taskProviders.linear.apiKeyHint` | Paste a Personal API key for the Linear workspace you want Orca to use. If that workspace is already connected, Orca replaces its stored key. | Dán Personal API key của workspace Linear mà Orca sẽ dùng. Nếu workspace đó đã được kết nối, Orca sẽ thay khóa đã lưu. | Dán Personal API key của workspace Linear mà Orca sẽ dùng. Nếu workspace đó đã được kết nối, Orca sẽ thay API key đã lưu. | nhận |  |
| 326 | NHẸ | `taskProviders.linear.workspaceApiKeyHint` | Paste a Personal API key for {{workspace}}. If this workspace is already connected, Orca replaces its stored key. | Dán Personal API key của {{workspace}}. Nếu workspace này đã được kết nối, Orca sẽ thay khóa đã lưu. | Dán Personal API key của {{workspace}}. Nếu workspace này đã được kết nối, Orca sẽ thay API key đã lưu. | nhận |  |
| 327 | NHẸ | `terminal.claudeOldTerminalBanner.dialogCause` | Terminals opened before this update don't, so claude here signs in with System default's login. Open a new terminal to use the selected account. | Các terminal mở trước bản cập nhật này thì không, nên claude ở đây đăng nhập bằng thông tin của System default. Mở terminal mới để dùng tài khoản đã chọn. | Các terminal mở trước bản cập nhật này thì không, nên claude ở đây đăng nhập bằng thông tin đăng nhập của System default. Mở terminal mới để dùng tài khoản đã chọn. | nhận |  |
| 328 | NHẸ | `updates.failure.rateLimitedInMinute` | GitHub rate limit reached. Try again in about a minute. | Đã chạm giới hạn truy vấn của GitHub. Thử lại sau khoảng một phút. | Đã chạm giới hạn tần suất của GitHub. Thử lại sau khoảng một phút. | nhận, sửa khác đề xuất |  |
| 329 | NHẸ | `updates.failure.rateLimitedInMinutesSignedOut_one` | GitHub rate limit reached. Try again in about {{count}} minute, or run `gh auth login` so Orca can use your account's higher limit. | Đã chạm giới hạn truy vấn của GitHub. Thử lại sau khoảng {{count}} phút, hoặc chạy `gh auth login` để Orca dùng giới hạn cao hơn của tài khoản bạn. | Đã chạm giới hạn tần suất của GitHub. Thử lại sau khoảng {{count}} phút, hoặc chạy `gh auth login` để Orca dùng giới hạn cao hơn của tài khoản bạn. | nhận, sửa khác đề xuất |  |
| 330 ★ | NHẸ | `updates.failure.rateLimitedInMinutesSignedOut_other` | GitHub rate limit reached. Try again in about {{count}} minutes, or run `gh auth login` so Orca can use your account's higher limit. | Đã chạm giới hạn truy vấn của GitHub. Thử lại sau khoảng {{count}} phút, hoặc chạy `gh auth login` để Orca dùng giới hạn cao hơn của tài khoản bạn. | Đã chạm giới hạn tần suất của GitHub. Thử lại sau khoảng {{count}} phút, hoặc chạy `gh auth login` để Orca dùng giới hạn cao hơn của tài khoản bạn. | nhận, sửa khác đề xuất |  |
| 331 | NHẸ | `updates.failure.rateLimitedInMinutes_one` | GitHub rate limit reached. Try again in about {{count}} minute. | Đã chạm giới hạn truy vấn của GitHub. Thử lại sau khoảng {{count}} phút. | Đã chạm giới hạn tần suất của GitHub. Thử lại sau khoảng {{count}} phút. | nhận, sửa khác đề xuất |  |
| 332 ★ | NHẸ | `updates.failure.rateLimitedInMinutes_other` | GitHub rate limit reached. Try again in about {{count}} minutes. | Đã chạm giới hạn truy vấn của GitHub. Thử lại sau khoảng {{count}} phút. | Đã chạm giới hạn tần suất của GitHub. Thử lại sau khoảng {{count}} phút. | nhận, sửa khác đề xuất |  |
| 333 | NHẸ | `updates.failure.rateLimitedSoon` | GitHub rate limit reached. Try again in a few minutes. | Đã chạm giới hạn truy vấn của GitHub. Thử lại sau vài phút. | Đã chạm giới hạn tần suất của GitHub. Thử lại sau vài phút. | nhận, sửa khác đề xuất |  |
| 334 | NHẸ | `workspaceCleanup.removal.toast.failedCount_one` | Couldn't remove {{count}} workspace | Không thể xóa {{count}} workspace | Không thể gỡ {{count}} workspace | nhận |  |
| 335 | NHẸ | `workspaceCleanup.removal.toast.failedSingle` | Couldn't remove "{{name}}" | Không thể xóa "{{name}}" | Không thể gỡ "{{name}}" | nhận |  |
| 336 ★ | NHẸ | `workspaceCleanup.removal.toast.reason.nestedWorkspaceFailed` | Nested workspace couldn't be removed | Không thể xóa workspace lồng bên trong | Không thể gỡ workspace lồng bên trong | nhận |  |
| 337 ★ | NHẸ | `worktree.archiveWarning.checkoutMissing` | Archive script didn't run: the worktree checkout was already missing. | Script lưu trữ chưa chạy: bản checkout của worktree đã không còn. | Script lưu trữ đã không chạy: bản checkout của worktree đã không còn. | nhận |  |
| 338 | NHẸ | `worktree.archiveWarning.notAttempted` | Archive script didn't run: it wasn't attempted during deletion. | Script lưu trữ chưa chạy: không được thử chạy trong lúc xóa. | Script lưu trữ không chạy: trong lúc xóa, hệ thống không thử chạy script này. | nhận |  |
| 339 | NHẸ | `worktree.archiveWarning.trustCheckFailed` | Archive script didn't run: Orca couldn't verify orca.yaml trust before deletion. | Script lưu trữ chưa chạy: Orca không thể xác minh độ tin cậy của orca.yaml trước khi xóa. | Script lưu trữ đã không chạy: Orca không thể xác minh độ tin cậy của orca.yaml trước khi xóa. | nhận |  |
| 340 ★ | NHẸ | `worktree.archiveWarning.undecided` | Archive script didn't run: hook approval wasn't finished before deletion. | Script lưu trữ chưa chạy: việc phê duyệt hook chưa xong trước khi xóa. | Script lưu trữ đã không chạy: việc phê duyệt hook chưa xong trước khi xóa. | nhận |  |
| 341 | NHẸ | `worktree.delete.changesIncomplete` | Some changes couldn’t be fully checked. | Không thể kiểm tra đầy đủ một số thay đổi. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 342 | NHẸ | `worktree.delete.taskDescription` | Deletes all worktrees in this workspace from disk, including ignored files. Original repositories and linked folders are kept. | Xóa mọi worktree trong workspace này khỏi ổ đĩa, kể cả các tệp bị bỏ qua. Các repo gốc và thư mục liên kết được giữ lại. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 343 | NHẸ | `worktree.setupTrust.createdBranchSkipped` | Setup didn't run: this workspace's branch has different orca.yaml setup commands than the ones you approved. | Chưa chạy thiết lập: nhánh của workspace này có lệnh thiết lập orca.yaml khác với lệnh bạn đã duyệt. | Thiết lập đã không chạy: nhánh của workspace này có lệnh thiết lập orca.yaml khác với lệnh bạn đã duyệt. | nhận |  |
| 344 | NHẸ | `wslDriveProject.convertedWslWorktrees` | Git for Windows can’t read these workspaces, which WSL Git linked: {{paths}}. Choose Repair to point them at Windows paths: ones on the same drive as the project keep working with git in WSL terminals, and ones on another drive then work only with Git for Windows. WSL Git’s own worktree cleanup may prune them afterwards. Or remove one with git worktree remove in a WSL terminal. | Git for Windows không đọc được các workspace này do WSL Git liên kết: {{paths}}. Chọn Sửa chữa để trỏ chúng sang đường dẫn Windows: các workspace cùng ổ đĩa với dự án vẫn dùng được với git trong terminal WSL, còn các workspace ở ổ đĩa khác khi đó chỉ dùng được với Git for Windows. Sau đó, cơ chế dọn worktree của chính WSL Git có thể prune chúng. Hoặc gỡ từng workspace bằng git worktree remove trong một terminal WSL. | Git for Windows không đọc được các workspace này do WSL Git liên kết: {{paths}}. Chọn Sửa chữa để trỏ chúng sang đường dẫn Windows: các workspace cùng ổ đĩa với dự án vẫn dùng được với git trong terminal WSL, còn các workspace ở ổ đĩa khác khi đó chỉ dùng được với Git for Windows. Sau đó, cơ chế dọn worktree của chính WSL Git có thể prune chúng. Hoặc gỡ một workspace bằng git worktree remove trong một terminal WSL. | nhận |  |
| 345 | NHẸ | `wslDriveRuntimeAsk.project.why` | {{name}} is on a Windows drive but runs in {{distro}}. Orca is ending support for that, so run it on Windows instead (recommended). Agents may need you to sign in again on Windows. | {{name}} nằm trên ổ đĩa Windows nhưng chạy trong {{distro}}. Orca sắp ngừng hỗ trợ cách này, vì vậy nên chạy dự án trên Windows (khuyến nghị). Có thể bạn sẽ cần đăng nhập lại agent trên Windows. | {{name}} nằm trên ổ đĩa Windows nhưng chạy trong {{distro}}. Orca sắp ngừng hỗ trợ cách này, vì vậy nên chạy dự án trên Windows (khuyến nghị). Agent có thể cần bạn đăng nhập lại trên Windows. | nhận |  |
| 346 | NHẸ | `wslMove.result.browserLoginsConflict` | Browser logins were not copied, because the host’s browser profile is already in use. Sign in again in the host’s browser tabs. | Chưa sao chép thông tin đăng nhập trình duyệt vì hồ sơ trình duyệt của máy chủ đang được dùng. Đăng nhập lại trong các tab trình duyệt của máy chủ. | Thông tin đăng nhập trình duyệt không được sao chép vì hồ sơ trình duyệt của máy chủ đang được dùng. Đăng nhập lại trong các tab trình duyệt của máy chủ. | nhận |  |
| 347 | NHẸ | `wslMove.result.browserLoginsHostUnknown` | Browser logins were not copied, because Orca could not identify the host’s browser profile. Sign in again in the host’s browser tabs. | Chưa sao chép thông tin đăng nhập trình duyệt vì Orca không xác định được hồ sơ trình duyệt của máy chủ. Đăng nhập lại trong các tab trình duyệt của máy chủ. | Thông tin đăng nhập trình duyệt không được sao chép vì Orca không xác định được hồ sơ trình duyệt của máy chủ. Đăng nhập lại trong các tab trình duyệt của máy chủ. | nhận |  |
| 348 | NHẸ | `wslMove.result.browserLoginsNotCopied` | Browser logins were not copied to the host. Sign in again in the host’s browser tabs. | Chưa sao chép thông tin đăng nhập trình duyệt sang máy chủ. Đăng nhập lại trong các tab trình duyệt của máy chủ. | Thông tin đăng nhập trình duyệt đã không được sao chép sang máy chủ. Đăng nhập lại trong các tab trình duyệt của máy chủ. | nhận |  |
| 349 | VỪA | `accounts.directory.more` | More providers | Thêm nhà cung cấp khác | Xem thêm nhà cung cấp | nhận |  |
| 350 | VỪA | `auto.components.NewWorkspaceComposerCard.moreOptions` | More options | Thêm tùy chọn | Các tùy chọn khác | nhận |  |
| 351 | VỪA | `auto.components.github.pr.merge.state.c606463dc2` | Changes requested | Được yêu cầu thay đổi | Đã yêu cầu thay đổi | nhận |  |
| 352 | VỪA | `auto.components.new.workspace.SetProjectLocationDialog.cloneFromUrlHelp` | Clone this repository onto {{host}}. | Clone repo này về {{host}}. |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 353 | VỪA | `auto.components.right.sidebar.SourceControlAgentActionDialogForm.bff4795a6d` | Change the agent, arguments, or prompt template to update the saved recipe. | Thay đổi agent, tham số hoặc mẫu prompt để cập nhật cấu hình đã lưu. | Thay đổi agent, tham số hoặc mẫu prompt để cập nhật công thức đã lưu. | nhận, sửa khác đề xuất |  |
| 354 | VỪA | `auto.components.settings.TerminalPane.c3810b2b42` | Retained desktop terminal rows. | Số dòng terminal được giữ lại trên máy tính. |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 355 | VỪA | `auto.components.settings.voice.pane.search.microphoneDescription` | Choose which input device voice dictation uses. | Chọn thiết bị đầu vào dùng cho đọc chính tả bằng giọng nói. | Chọn thiết bị đầu vào dùng cho nhập văn bản bằng giọng nói. | nhận |  |
| 356 | VỪA | `bots.composio.key.changeKey` | Change key | Đổi khóa | Đổi key | nhận |  |
| 357 | VỪA | `bots.groups.suggestThree` | {{a}}, {{b}} & {{c}} | {{a}}, {{b}} & {{c}} | {{a}}, {{b}} và {{c}} | nhận, sửa khác đề xuất |  |
| 358 ★ | VỪA | `bots.webhooks.rotate.title` | Rotate the key for “{{automation}}”? | Đổi khóa cho “{{automation}}”? |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 359 | VỪA | `components.native-chat.automationResult.read` | {{name}} read this with your next message. | {{name}} đã đọc nội dung này cùng tin nhắn tiếp theo của bạn. |  | bỏ | dòng ghi chú chỉ hiện khi đã đọc (readWith), "đã đọc" đúng |
| 360 | VỪA | `menu.reportCrash` | Report Crash... | Báo cáo sự cố... |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 361 | VỪA | `profileState.startupFailure.authorityAmbiguous` | Orca cannot safely choose a profile-state authority: {{detail}} | Orca không thể chọn an toàn nguồn trạng thái hồ sơ chính: {{detail}} |  | bỏ | "authority" ở đây là nguồn trạng thái chính; đề xuất không rõ hơn |
| 362 | VỪA | `settings.mcpServers.toast.staleTerminalsRestartIdleBusy_other` | {{restartable}} idle can be resumed here. {{count}} are still working. | {{restartable}} phiên rảnh có thể tiếp tục tại đây. {{count}} phiên vẫn đang làm việc. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 363 | NHẸ | `accounts.antigravity.settingsIncomplete` | Choose an Antigravity account type and enter its Google Cloud project and location. | Chọn loại tài khoản Antigravity và nhập dự án Google Cloud cùng vị trí của nó. | Chọn loại tài khoản Antigravity và nhập dự án Google Cloud cùng vị trí của dự án đó. | nhận |  |
| 364 | NHẸ | `auto.components.GitHubItemDialog.4b390bd50d` | Auto-merge disabled | Đã tắt auto-merge |  | bỏ | là thông báo sau khi đã làm (toast trong mã), thì quá khứ đúng |
| 365 | NHẸ | `auto.components.PullRequestPage.0f5821b035` | Auto-merge disabled | Đã tắt auto-merge |  | bỏ | là thông báo sau khi đã làm (toast trong mã), thì quá khứ đúng |
| 366 | NHẸ | `auto.components.TaskPage.startWorkspaceFromMr` | Start workspace from MR {{number}} | Bắt đầu workspace từ MR {{number}} | Tạo workspace từ MR {{number}} | nhận |  |
| 367 | NHẸ | `auto.components.activity.ActivityPrototypePage.threadListOptionsActiveFilters_one` | Thread list options ({{count}} filter active) | Tùy chọn danh sách luồng ({{count}} bộ lọc đang bật) |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 368 | NHẸ | `auto.components.artifacts.previewUnavailable` | Preview unavailable | Không thể xem trước | Không có bản xem trước | nhận |  |
| 369 | NHẸ | `auto.components.editor.HtmlDocPreview.previewUnavailableTitle` | Preview unavailable | Không thể xem trước | Không có bản xem trước | nhận |  |
| 370 | NHẸ | `auto.components.github.project.ProjectViewWrapper.c5bc7ec007` | View filter: {{value0}} | Bộ lọc chế độ xem: {{value0}} |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 371 | NHẸ | `auto.components.mobile.MobileHero.noRelayCode` | No pairing code available | Không có mã ghép nối | Hiện không có mã ghép nối | nhận |  |
| 372 | NHẸ | `auto.components.right.sidebar.AiVaultPanelControls.lastUpdated` | Last updated | Cập nhật gần nhất | Lần cập nhật gần nhất | nhận |  |
| 373 | NHẸ | `auto.components.right.sidebar.SourceControl.createPrIntentGenerateDetailsFailed` | Could not generate review details. Retry Create PR. | Không thể tạo thông tin review. Thử lại Tạo PR. | Không thể tạo thông tin review. Thử tạo PR lại. | nhận |  |
| 374 | NHẸ | `auto.components.settings.CliSection.installDescription.win32` | Register `orca` in your user PATH. | Đăng ký `orca` trong PATH người dùng của bạn. | Đăng ký `orca` trong PATH người dùng. | nhận |  |
| 375 | NHẸ | `auto.components.settings.EphemeralVmRuntimesSection.stopCleanupFailed` | Couldn’t stop Cloud VM cleanup. | Không thể dừng dọn dẹp Cloud VM. | Không thể dừng quá trình dọn dẹp Cloud VM. | nhận |  |
| 376 ★ | NHẸ | `auto.components.settings.GitPane.074f7aa0d6` | Default comparison base | Gốc so sánh mặc định | Mốc so sánh mặc định | nhận |  |
| 377 | NHẸ | `auto.components.settings.LinearAgentSkillGuide.noteKeysTitle` | Keys follow the runtime | Key đi theo runtime | Key gắn theo runtime | nhận |  |
| 378 | NHẸ | `auto.components.settings.PluginDetailPage.showNewer` | Show newer | Xem bản mới hơn |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 379 | NHẸ | `auto.components.settings.TerminalAppearanceSection.dimUnfocusedPanes` | Dim unfocused panes. | Làm mờ các ô không được focus. | Làm mờ các ô không đang được chọn. | nhận |  |
| 380 | NHẸ | `auto.components.settings.managedServers.row.forgetDescription` | Unlink without contacting the host. The server may still be running there. | Hủy liên kết mà không liên hệ máy chủ. Server có thể vẫn đang chạy ở đó. | Bỏ liên kết mà không kết nối tới máy chủ. Server có thể vẫn đang chạy ở đó. | nhận |  |
| 381 | NHẸ | `auto.components.settings.settingOwnership.hostOverride` | Host override | Ghi đè theo máy chủ | Ghi đè ở cấp máy chủ | nhận |  |
| 382 | NHẸ | `auto.components.settings.sshHostServer.hostNewer` | Runs a newer version of Orca’s server than this app; it keeps that version. | Đang chạy server Orca phiên bản mới hơn ứng dụng này; server sẽ giữ phiên bản đó. | Đang chạy server Orca phiên bản mới hơn bản trong ứng dụng này; server sẽ giữ phiên bản đó. | nhận |  |
| 383 ★ | NHẸ | `auto.components.settings.voice.pane.search.silenceStopTitle` | Stop after silence | Dừng sau khi im lặng |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 384 | NHẸ | `auto.components.sidebar.WorktreeCardMeta.openAutomationRun` | Open run | Mở lần chạy |  | bỏ | thuật ngữ lượt/lần chạy thuộc mục 4 (dịch nhiều kiểu) |
| 385 | NHẸ | `auto.components.sidebar.WorktreeOpenInMenu.remotePathInvalid` | Path is not valid for the SSH host. | Đường dẫn không hợp lệ trên máy chủ SSH. |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 386 | NHẸ | `auto.components.status.bar.StatusBar.59c6e7b4e0` | Visible sessions restart now. Others restart when their worktree becomes active. | Các phiên đang hiển thị sẽ khởi động lại ngay. Các phiên khác khởi động lại khi worktree của chúng được kích hoạt. | Các phiên đang hiển thị sẽ khởi động lại ngay. Các phiên khác khởi động lại khi worktree của chúng thành worktree đang hoạt động. | nhận |  |
| 387 ★ | NHẸ | `auto.lib.feedback.image.attachments.compressed` | {{fileName}} was compressed from {{originalSize}} to {{size}} to fit the attachment limit. | Đã nén {{fileName}} từ {{originalSize}} xuống {{size}} để vừa giới hạn đính kèm. |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 388 | NHẸ | `auto.lib.rateLimits.errors.kimiUsageFailedHttp` | Kimi usage request failed (HTTP {{status}}) | Yêu cầu mức dùng Kimi thất bại (HTTP {{status}}) | Không lấy được mức dùng Kimi (HTTP {{status}}) | nhận |  |
| 389 | NHẸ | `auto.lib.workspacePortScan.hostMismatch` | The server scanned a different host than this workspace runs on. | Server đã quét một máy chủ khác với máy chủ workspace này đang chạy. | Server đã quét một máy chủ khác với máy chủ mà workspace này đang chạy trên đó. | nhận |  |
| 390 | NHẸ | `auto.lib.worktreePaletteEvidence.createdByAutomation` | Created by automation | Được tạo bởi tự động hóa |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 391 | NHẸ | `bots.folders.useColor` | Use {{color}} folder color | Dùng màu thư mục {{color}} | Dùng màu {{color}} cho thư mục | nhận |  |
| 392 | NHẸ | `bots.imessage.prefix` | Replies start with <code>[{{name}}]</code>. | Trả lời bắt đầu bằng <code>[{{name}}]</code>. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 393 | NHẸ | `bots.items.ask.otherToBox` | Shift+Enter answers in the comment box, to attach files | Shift+Enter để trả lời trong ô bình luận, giúp đính kèm tệp | Shift+Enter để trả lời trong ô bình luận và đính kèm tệp | nhận |  |
| 394 | NHẸ | `bots.linear.setup.noInstallYet` | Orca isn’t installed there yet. | Orca chưa được cài ở đó. |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 395 | NHẸ | `bots.webhooks.howToCallText` | Any tool or script can POST to a hook’s URL. Each hook starts one automation, and its results go wherever that automation sends them. To add one, tell {{bot}} <code>Set up a webhook that…</code> | Mọi công cụ hoặc script đều có thể POST tới URL của một hook. Mỗi hook khởi chạy một tự động hóa, và kết quả được gửi tới nơi mà tự động hóa đó chỉ định. Để thêm hook, nhắn {{bot}} <code>Set up a webhook that…</code> | Mọi công cụ hoặc script đều có thể POST tới URL của một hook. Mỗi hook khởi chạy một tự động hóa, và kết quả được gửi tới nơi mà tự động hóa đó chỉ định. Để thêm hook, nhắn cho {{bot}}: <code>Set up a webhook that…</code> | nhận |  |
| 396 | NHẸ | `components.contextualTours.projectsCollapseAll.intro.body` | Press {sidebar.projects.toggleCollapse}, click this button, or {{modifier}}-click any project header. | Nhấn {sidebar.projects.toggleCollapse}, nhấn nút này, hoặc {{modifier}}-nhấp vào tiêu đề bất kỳ dự án nào. | Nhấn {sidebar.projects.toggleCollapse}, nhấp nút này, hoặc {{modifier}}-nhấp vào tiêu đề của bất kỳ dự án nào. | nhận |  |
| 397 ★ | NHẸ | `components.native-chat.connectorOffer.connectedIn` | Connected in {{places}} | Đã kết nối trong {{places}} | Đã kết nối ở {{places}} | nhận |  |
| 398 | NHẸ | `components.native-chat.notes.closeEditingQueued` | Finish the queued edit first. | Hoàn tất chỉnh sửa đang chờ trước. | Hoàn tất bản chỉnh sửa trong hàng đợi trước. | nhận |  |
| 399 | NHẸ | `editor.jsonSchemaProblems` | JSON problems | Lỗi JSON | Vấn đề JSON | nhận |  |
| 400 | NHẸ | `featureTips.chatUiHere.openSettings` | Open Settings | Mở Cài đặt | Mở cài đặt | nhận |  |
| 401 | NHẸ | `featureWall.workflows.review.lede` | Review what changed, leave focused feedback, and send it back to the agent. | Xem xét những gì đã thay đổi, để lại phản hồi đúng trọng tâm và gửi lại cho agent. | Xem xét những gì đã thay đổi, để lại phản hồi cụ thể và gửi lại cho agent. | nhận |  |
| 402 | NHẸ | `resourceManager.cleanup.orphanTitle` | Orphan terminals | Terminal mồ côi | Terminal bị bỏ lại | nhận |  |
| 403 | NHẸ | `settings.agents.chatCommandTerminalOnly` | Command only affects {{agent}} in the CLI. Chats start {{agent}} with {{command}}. | Lệnh chỉ áp dụng cho {{agent}} trong CLI. Cuộc trò chuyện khởi động {{agent}} bằng {{command}}. | Lệnh chỉ ảnh hưởng tới {{agent}} trong CLI. Các cuộc trò chuyện khởi động {{agent}} bằng {{command}}. | nhận |  |
| 404 | NHẸ | `settings.keepAwake.teamDisabled` | Keep computer awake is turned off by your team. | Tính năng giữ máy tính luôn thức đã bị nhóm của bạn tắt. | Nhóm của bạn đã tắt tính năng giữ máy tính luôn thức. | nhận |  |
| 405 | NHẸ | `settings.project.connectors.awsRegionShort` | Region | Vùng |  | bỏ | bản hiện tại đúng nghĩa; đề xuất chỉ là sở thích câu chữ |
| 406 | NHẸ | `settings.terminal.limit.description` | Limits your running terminals across projects on this host. | Giới hạn số terminal đang chạy trên mọi dự án ở máy này. | Giới hạn tổng số terminal đang chạy của mọi dự án trên máy này. | nhận |  |
| 407 | NHẸ | `settings.uninstall.loadFailed` | Orca could not check what it installed. | Orca không thể kiểm tra những gì đã cài đặt. | Orca không thể kiểm tra những gì Orca đã cài đặt. | nhận |  |
| 408 | NHẸ | `threads.unavailable` | That workspace is unavailable. Choose another workspace. | Workspace đó không khả dụng. Chọn workspace khác. | Workspace đó hiện không dùng được. Chọn workspace khác. | nhận |  |
| 409 | NHẸ | `updates.installBlock.busyTitle` | Another Orca is updating | Một Orca khác đang cập nhật |  | bỏ | khóa Orca bảo vệ: Orca bỏ qua bản dịch của gói (bảng thuật ngữ §4b) |
| 410 | NHẸ | `wslMove.blocker.dispatchRunningOne` | An agent task is in progress | Một công việc của agent đang thực hiện | Một công việc của agent đang được thực hiện | nhận |  |
| 411 ★ | NHẸ | `wslMove.orchestrator.distroReplacedMoveRunning` | A move to the {{distro}} host is already running. Try Move to host again when it finishes. | Đang có một lượt chuyển sang máy chủ {{distro}}. Thử lại Chuyển sang máy chủ khi lượt đó xong. | Một lượt chuyển sang máy chủ {{distro}} đang chạy. Thử "Chuyển sang máy chủ" lại khi lượt đó xong. | nhận, sửa khác đề xuất |  |

★ = dòng thuộc mẫu 40.

## 172 khóa thiếu (bản mới hơn 1.4.316, để lịch dịch bổ sung hằng sáng làm)

- `accounts.mistralVibe.notSignedIn`
- `accounts.mistralVibe.signInHint`
- `accounts.mistralVibe.signedIn`
- `accounts.mistralVibe.source.oidc`
- `agentHooks.failedPermission`
- `agentHooks.failedPermissionMany`
- `auto.components.mobile.DesktopPairingNotificationToast.accountPhoneBody`
- `auto.components.mobile.DesktopPairingNotificationToast.cliManageBody`
- `auto.components.mobile.DesktopPairingNotificationToast.loopbackManageBody`
- `auto.components.mobile.DesktopPairingNotificationToast.publicManageBody`
- `auto.components.mobile.phoneRemoval.description`
- `auto.components.mobile.phoneRemoval.notRemoved`
- `auto.components.mobile.phoneRemoval.pairedDescription`
- `auto.components.mobile.phoneRemoval.remove`
- `auto.components.mobile.phoneRemoval.removed`
- `auto.components.mobile.phoneRemoval.removedHere`
- `auto.components.mobile.phoneRemoval.stillSignedIn`
- `auto.components.mobile.phoneRemoval.title`
- `auto.components.settings.MobileSettingsPane.accountAccessNote`
- `auto.components.settings.MobileSettingsPane.signInOutro`
- `auto.lib.rateLimits.errors.copilotCachedGhMismatch`
- `auto.lib.rateLimits.errors.copilotCachedGhMissing`
- `auto.lib.rateLimits.errors.copilotCachedGhSignedOut`
- `auto.lib.rateLimits.errors.copilotCachedWslGhSetup`
- `bots.lark.whoCanAsk.hearAppsFeishu`
- `bots.lark.whoCanAsk.hearAppsLark`
- `components.native-chat.notices.dshSandboxKept`
- `components.sidebar.ForgetSshWorkspaceDialog.wslOfflineLine`
- `projectSetup.folderInaccessible`
- `settings.browser.passwords.importBlockedByTeam`
- `settings.general.confirmations.phone`
- `settings.uninstall.detail.daemonReplaced`
- `settings.uninstall.detail.daemonStillRunning`
- `settings.uninstall.detail.daemonStopUnconfirmed`
- `settings.uninstall.detail.daemonsUnverified`
- `settings.uninstall.detail.macServicePidUnverified`
- `settings.uninstall.detail.macServiceReleaseFailed`
- `settings.uninstall.detail.macServicesTooMany`
- `settings.uninstall.detail.retiredMacServiceStopUnconfirmed`
- `sourceControl.createReviewFailure.authRequiredAzureDevOps`
- `sourceControl.createReviewFailure.signInHintAzureDevOps`
- `wslDriveUnc.offline.projectSplitNamed`
- `wslMove.offline.driveProjectRefusal`
- `wslMove.offline.hostRefusal`
- `wslMove.offline.workspaceWhy`
- `accounts.mistralVibe.description`
- `accounts.mistralVibe.disabled`
- `accounts.mistralVibe.searchDescription`
- `accounts.mistralVibe.source.dotenv`
- `accounts.mistralVibe.source.env`
- `accounts.mistralVibe.source.keyring`
- `agentCliUpdate.defaultOnBody`
- `agentCliUpdate.turnedOffBody`
- `agentHooks.failedDiskFull`
- `agentHooks.failedNotFound`
- `agentHooks.failedRead`
- `agentHooks.failedReadMany`
- `agentHooks.failedSave`
- `agentHooks.failedVersion`
- `agentHooks.liveStatusFailedBody`
- `agentHooks.liveStatusFailedBodyMany`
- `agentHooks.liveStatusFailedTitle`
- `agentHooks.liveStatusFailedTitleCount`
- `agentHooks.noticeBody`
- `agentHooks.removeFailedTitle`
- `agentHooks.removeFailedTitleCount`
- `auto.components.settings.appearance.search.mistralVibeUsageDescription`
- `auto.components.status.bar.tooltip.mistralVibe.refresh.message`
- `auto.components.worktree.creation.WorktreeCreationPanel.queueInChat`
- `auto.lib.rateLimits.errors.copilotCachedRefreshFailed`
- `bots.avatar.generate.unsaved`
- `bots.failures.groupRemoteCompact`
- `bots.items.search.noMatches`
- `bots.options.manualSortSwitchDescription`
- `checksPanel.summaryOnly.viewOnProvider`
- `components.native-chat.groupMember.sendInRoom`
- `components.native-chat.notes.copyToRecover`
- `components.native-chat.resumeInNewChat.workerTaskOpen`
- `components.settings.voice.cleanup.defaultUnavailable`
- `components.settings.voice.cleanup.missingCommand`
- `components.workspace.cleanup.row.wslStopped`
- `forms.commentLeadingWhitespace`
- `forms.positiveInteger`
- `newWorkspace.memberOnOtherFilesystem`
- `projectSetup.folderDoesNotExist`
- `projectSetup.pathNotFolder`
- `projectSetup.sourceIdentityUnconfirmed`
- `repoBaseRefPicker.wslDistroStopped`
- `settings.appearance.statusBar.mistralVibeToggleDescription`
- `settings.experimental.bunAotRuntime.bundledCopy`
- `settings.experimental.bunAotRuntime.disabledAfterFailure`
- `settings.experimental.bunAotRuntime.killSwitched`
- `settings.integrations.azureDevOps.selfHostedBaseUrlHint`
- `settings.sidebarSections.description`
- `settings.sidebarSections.intro.body`
- `settings.sidebarSections.intro.failed`
- `settings.sidebarSections.intro.keptDescription`
- `settings.sidebarSections.intro.laterDescription`
- `settings.sidebarSections.intro.previewBody`
- `sourceControl.multiRepo.repoNotLoaded`
- `sourceControl.textGeneration.savedDraftGlobal`
- `sourceControl.textGeneration.savedDraftRepo`
- `accounts.mistralVibe.docs`
- `accounts.mistralVibe.loading`
- `accounts.mistralVibe.monthlyTitle`
- `accounts.mistralVibe.refresh`
- `accounts.mistralVibe.resets`
- `accounts.mistralVibe.searchTitle`
- `accounts.mistralVibe.title`
- `agentCliUpdate.defaultOn`
- `agentCliUpdate.gotIt`
- `agentCliUpdate.latestModel`
- `agentCliUpdate.newBadge`
- `agentCliUpdate.turnOff`
- `agentCliUpdate.turnedOff`
- `agentHooks.copyPath`
- `agentHooks.copyPaths`
- `agentHooks.gotIt`
- `agentHooks.noticeSettingsLink`
- `agentHooks.noticeTitle`
- `agentHooks.tryAgain`
- `agentHooks.turnOff`
- `auto.components.settings.appearance.search.mistral`
- `auto.components.settings.appearance.search.mistralVibeUsage`
- `auto.components.settings.appearance.search.vibe`
- `auto.components.status.bar.StatusBar.mistralVibeUsageMenu`
- `auto.components.status.bar.tooltip.copilot.cached.label`
- `auto.components.status.bar.tooltip.mistralVibe.refresh.label`
- `auto.components.worktree.creation.WorktreeCreationPanel.openInTerminal`
- `auto.components.worktree.creation.WorktreeCreationPanel.switchToChat`
- `bots.avatar.generate.checking`
- `bots.avatar.generate.discard`
- `bots.avatar.generate.readyFor`
- `bots.avatar.generate.tryAgain`
- `bots.chat.mentionUnreachable`
- `bots.items.search.label`
- `bots.items.search.placeholder`
- `components.native-chat.contextUsage.categories.autocompactBuffer`
- `components.native-chat.contextUsage.categories.compactBuffer`
- `components.native-chat.contextUsage.categories.customAgents`
- `components.native-chat.contextUsage.categories.deferredMcpTools`
- `components.native-chat.contextUsage.categories.deferredSystemTools`
- `components.native-chat.contextUsage.categories.freeSpace`
- `components.native-chat.contextUsage.categories.mcpInstructions`
- `components.native-chat.contextUsage.categories.mcpTools`
- `components.native-chat.contextUsage.categories.memoryFiles`
- `components.native-chat.contextUsage.categories.messages`
- `components.native-chat.contextUsage.categories.skills`
- `components.native-chat.contextUsage.categories.systemPrompt`
- `components.native-chat.contextUsage.categories.systemTools`
- `components.tab.bar.chatTab.newChat`
- `components.workspace.cleanup.candidateRow.wslStoppedBlocker`
- `repoBaseRefPicker.startAndRetry`
- `settings.experimental.bunAotRuntime.dialog.pausedTitle`
- `settings.experimental.bunAotRuntime.stayOnStandard`
- `settings.sidebarSections.botsUnavailable`
- `settings.sidebarSections.customize`
- `settings.sidebarSections.hide`
- `settings.sidebarSections.intro.keptTitle`
- `settings.sidebarSections.intro.laterTitle`
- `settings.sidebarSections.intro.notNow`
- `settings.sidebarSections.intro.preview`
- `settings.sidebarSections.intro.previewTitle`
- `settings.sidebarSections.intro.title`
- `settings.sidebarSections.open`
- `settings.sidebarSections.title`
- `sidebar.revealCurrent.projectsHidden`
- `sourceControl.multiRepo.selectRepo`
- `threads.finished`
- `threads.finishedUnread`
- `threads.moveToDone`
- `wslMove.offline.workspaceTitle`

## 76 khóa Muse ghi «thừa» (vẫn có trong 1.4.316, giữ nguyên; lịch dịch bổ sung tự bỏ khi lên bản mới)

- `agentCliUpdate.invite`
- `agentCliUpdate.keep`
- `auto.components.GitHubItemDialog.commentTooLarge`
- `auto.components.GitLabItemDialog.commentTooLarge`
- `auto.components.JiraIssueWorkspace.commentTooLarge`
- `auto.components.LinearItemDrawer.commentTooLarge`
- `auto.components.PullRequestPage.commentTooLarge`
- `auto.components.automations.AutomationsPage.690b94da54`
- `auto.components.automations.AutomationsPage.8a3226f172`
- `auto.components.automations.AutomationsPage.d2a01b0b6f`
- `auto.components.diff.comments.DiffCommentPopover.commentTooLarge`
- `auto.components.github.project.slug.dialog.Comments.commentTooLarge`
- `auto.components.mobile.DesktopPairingNotificationToast.cliBadge`
- `auto.components.mobile.DesktopPairingNotificationToast.localBadge`
- `auto.components.mobile.DesktopPairingNotificationToast.pairedLoopbackBody`
- `auto.components.mobile.DesktopPairingNotificationToast.pairedPublicBody`
- `auto.components.mobile.DesktopPairingNotificationToast.publicBadge`
- `auto.components.mobile.DesktopPairingNotificationToast.relayBadge`
- `auto.components.mobile.DesktopPairingNotificationToast.revokedDeviceBody`
- `auto.components.mobile.DesktopPairingNotificationToast.tailnetBadge`
- `auto.components.mobile.MobilePage.255372e6e8`
- `auto.components.mobile.MobilePage.4e1eb5d55c`
- `auto.components.settings.MobilePane.2e3dd0bc29`
- `auto.components.settings.MobilePane.870e1b5ca5`
- `bots.agentSwitch.action`
- `bots.agentSwitch.description`
- `bots.agentSwitch.kept`
- `bots.agentSwitch.notKept`
- `bots.agentSwitch.threads`
- `bots.agentSwitch.title`
- `bots.items.view.subWhere`
- `bots.page.serverReconnectingBody`
- `bots.page.serverReconnectingTitle`
- `settings.experimental.threadsView.description`
- `settings.experimental.threadsView.title`
- `sourceControl.multiRepo.allRepos`
- `sourceControl.multiRepo.batchCommit`
- `sourceControl.multiRepo.batchCommitted`
- `sourceControl.multiRepo.batchPushPr`
- `sourceControl.multiRepo.batchPushed`
- `sourceControl.multiRepo.changedDraft`
- `sourceControl.multiRepo.commit`
- `sourceControl.multiRepo.commitPlaceholder`
- `sourceControl.multiRepo.detached`
- `sourceControl.multiRepo.detachedHead`
- `sourceControl.multiRepo.emptyDiff`
- `sourceControl.multiRepo.excluded`
- `sourceControl.multiRepo.hasConflicts`
- `sourceControl.multiRepo.includeAll`
- `sourceControl.multiRepo.includeFile`
- `sourceControl.multiRepo.includeRepo`
- `sourceControl.multiRepo.includedSummary`
- `sourceControl.multiRepo.loadingDiff`
- `sourceControl.multiRepo.missingCheckout`
- `sourceControl.multiRepo.mixedBranches`
- `sourceControl.multiRepo.noPr`
- `sourceControl.multiRepo.otherReposUnreadable`
- `sourceControl.multiRepo.prCountSummary`
- `sourceControl.multiRepo.prPopoverTitle`
- `sourceControl.multiRepo.prRefreshFailed`
- `sourceControl.multiRepo.prSummaryTooltip`
- `sourceControl.multiRepo.pushPr`
- `sourceControl.multiRepo.refreshPrs`
- `sourceControl.multiRepo.retryDiff`
- `sourceControl.multiRepo.reviewed`
- `sourceControl.multiRepo.selectedCount_one`
- `sourceControl.multiRepo.selectedCount_other`
- `sourceControl.multiRepo.stagedCount`
- `sourceControl.multiRepo.stagedCount_one`
- `sourceControl.multiRepo.stagedCount_other`
- `sourceControl.multiRepo.statusReadFailed`
- `sourceControl.multiRepo.unavailableDiff`
- `sourceControl.multiRepo.unavailableWarning`
- `sourceControl.multiRepo.updateHost`
- `sourceControl.multiRepo.upgradeActions`
- `threads.markDone`
