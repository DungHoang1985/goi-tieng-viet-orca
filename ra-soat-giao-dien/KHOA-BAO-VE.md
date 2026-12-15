# Khóa Orca bảo vệ còn tiếng Anh trong gói (15/12/2026)

Viết 15/12/2026. Phiên sau: chạy lại phần cuối `ra-soat-giao-dien/sua_doi_chieu.py` hoặc đếm lại bằng `cong-cu/bao_ve.py` trước khi dùng số này.

Orca v1.4.310 bảo vệ 2913 khóa trong bản Anh (`reference/protected-copy-keys.json` + nhánh `auto.components.settings.plugin*`). 69 khóa trong số đó đang giống hệt tiếng Anh trong `locales/vi-VN.json` (phiếu ghi 63 theo bản đếm cũ; đếm lại bằng `bao_ve.bi_bao_ve` ra 69).

## Kết luận: gói không được phép dịch khóa nào trong nhóm này

- `src/shared/plugins/artifacts/plugin-language-pack-artifact.ts` (`isProtectedPluginTranslationPath`, dòng 108) coi mọi khóa trong danh sách bảo vệ và mọi khóa `auto.components.settings.plugin*` (trừ phần "chrome" được miễn) là "security copy that no language pack may replace".
- Khi nạp thật, `plugin-language-pack-registry.ts:108` gọi `parsePluginLanguagePackArtifact(…, 'tolerant')`: khóa bảo vệ bị bỏ qua lặng lẽ. Kiểm tra lúc soạn gói (`checkPluginLanguagePackForAuthoring`, dòng 171–181) dùng `protectedCopy: 'ignore'`; chế độ strict thì từ chối cả gói. Bản dịch của gói cho các khóa này không bao giờ hiện lên; người dùng thấy tiếng Anh gốc.
- Vì vậy không sửa khóa nào ở đây (sửa cũng không có tác dụng). `kiem_chuoi.LUAT_NHAT_QUAN` và luật giữ tiếng Anh cũng bỏ qua khóa bảo vệ.
- Muốn người dùng Việt thấy tiếng Việt ở hộp xác nhận/xin quyền/trang Plugin thì phải đề xuất với Orca: xem `de-xuat-orca/02-chuoi-tieng-anh-chua-dich-duoc.md`.

## Phân loại 69 khóa

- tên riêng/thuật ngữ giữ nguyên: 36
- chữ thường (sẽ dịch nếu Orca cho phép): 18
- URL/đường dẫn/mẫu nhập: 7
- chỉ biến: 4
- nút hệ thống: 4

| Khóa | Chữ Anh | Loại |
|---|---|---|
| `settings.terminal.windows.keywordUac` | uac | tên riêng/thuật ngữ giữ nguyên |
| `settings.browser.sitePermissions.search.camera` | camera | chữ thường (sẽ dịch nếu Orca cho phép) |
| `settings.browser.extensions.sourceWebStore` | Chrome Web Store | tên riêng/thuật ngữ giữ nguyên |
| `settings.browser.extensions.keywordChrome` | chrome | tên riêng/thuật ngữ giữ nguyên |
| `settings.browser.extensions.webStore.browse` | Chrome Web Store | tên riêng/thuật ngữ giữ nguyên |
| `settings.browser.passwords.form.sitePlaceholder` | example.com | URL/đường dẫn/mẫu nhập |
| `settings.bots.tools.details.executionContextOnHost` | {{agent}} · {{host}} | chỉ biến |
| `auto.lib.agent.catalog.e7a4ca5103` | OpenCode | tên riêng/thuật ngữ giữ nguyên |
| `auto.lib.agent.catalog.fc80296033` | Devin | tên riêng/thuật ngữ giữ nguyên |
| `auto.components.skills.SkillInstallReviewContent.66cff7a804` | https://app.orca.dev/skills/share/… | URL/đường dẫn/mẫu nhập |
| `auto.components.settings.agents.search.96ba2373b6` | agent | chữ thường (sẽ dịch nếu Orca cho phép) |
| `auto.components.settings.agents.search.0d752916f8` | hooks | chữ thường (sẽ dịch nếu Orca cho phép) |
| `auto.components.settings.agents.search.agent-trust-worktree` | worktree | chữ thường (sẽ dịch nếu Orca cho phép) |
| `auto.components.settings.agents.search.f412abbba5` | claude | tên riêng/thuật ngữ giữ nguyên |
| `auto.components.settings.agents.search.5ded38b843` | codex | tên riêng/thuật ngữ giữ nguyên |
| `auto.components.settings.agents.search.c64059f50d` | prompt | chữ thường (sẽ dịch nếu Orca cho phép) |
| `auto.components.settings.terminal.windows.search.28ff08ed35` | windows | chữ thường (sẽ dịch nếu Orca cho phép) |
| `auto.components.settings.terminal.windows.search.e7d2793b03` | terminal | chữ thường (sẽ dịch nếu Orca cho phép) |
| `auto.components.settings.terminal.windows.search.d414022016` | pwsh | tên riêng/thuật ngữ giữ nguyên |
| `auto.components.settings.terminal.windows.search.768613e483` | powershell 7 | tên riêng/thuật ngữ giữ nguyên |
| `auto.components.settings.terminal.windows.search.f9162f0b8e` | windows powershell | chữ thường (sẽ dịch nếu Orca cho phép) |
| `auto.components.settings.terminal.windows.search.2d99cd91be` | powershell | tên riêng/thuật ngữ giữ nguyên |
| `auto.components.settings.terminal.windows.search.07ec155fb6` | bash.exe | tên riêng/thuật ngữ giữ nguyên |
| `auto.components.settings.terminal.windows.search.5a2db98d23` | bash | tên riêng/thuật ngữ giữ nguyên |
| `auto.components.settings.terminal.windows.search.591912177b` | git bash | tên riêng/thuật ngữ giữ nguyên |
| `auto.components.settings.terminal.windows.search.12519edb5d` | command prompt | chữ thường (sẽ dịch nếu Orca cho phép) |
| `auto.components.settings.terminal.windows.search.6cd20b9e64` | cmd | tên riêng/thuật ngữ giữ nguyên |
| `auto.components.settings.terminal.windows.search.7c7056940a` | shell | chữ thường (sẽ dịch nếu Orca cho phép) |
| `auto.components.settings.PluginInstallDialog.gitPlaceholder` | https://github.com/acme/orca-notes | URL/đường dẫn/mẫu nhập |
| `auto.components.settings.PluginMarketplaceSourceDialog.urlPlaceholder` | https://git.example.com/team/plugins.git | URL/đường dẫn/mẫu nhập |
| `auto.components.settings.PluginsSettingsSection.alpha` | Alpha | chữ thường (sẽ dịch nếu Orca cho phép) |
| `auto.components.settings.PluginDetailSections.mcpServer` | MCP server | tên riêng/thuật ngữ giữ nguyên |
| `auto.components.settings.PluginFilterPopover.catalog` | Catalog | chữ thường (sẽ dịch nếu Orca cho phép) |
| `auto.components.editor.IpynbViewer.1833dbbc43` | Markdown | tên riêng/thuật ngữ giữ nguyên |
| `auto.components.TaskPageJiraSavedFilters.42ce360813` | JQL | tên riêng/thuật ngữ giữ nguyên |
| `components.native-chat.composer.pillAccessibleName` | {{value0}} {{value1}} | chỉ biến |
| `components.native-chat.approval.worker` | Worker · {{name}} | chữ thường (sẽ dịch nếu Orca cho phép) |
| `components.native-chat.approval.answerFailed` | {{name}}: {{detail}} | chỉ biến |
| `components.workspace.cleanup.browse.workspaceCount_one` | {{count}} workspace | tên riêng/thuật ngữ giữ nguyên |
| `components.settings.workspaceCleanup.search.pullRequest` | PR | tên riêng/thuật ngữ giữ nguyên |
| `components.settings.workspaceCleanup.search.envFile` | .env | URL/đường dẫn/mẫu nhập |
| `components.newWorkspace.directSetup.yamlSource` | orca.yaml | URL/đường dẫn/mẫu nhập |
| `worktree.delete.workspaceCount_one` | {{count}} workspace | tên riêng/thuật ngữ giữ nguyên |
| `quitAndStopAllSessions.ok` | OK | nút hệ thống |
| `profileState.writeFailure.okButton` | OK | nút hệ thống |
| `bots.slack.workspaces.reconnectFor` | Workspace {{teamId}} | tên riêng/thuật ngữ giữ nguyên |
| `bots.slack.postAs.app` | APP | nút hệ thống |
| `bots.github.setup.preview.bot` | bot | chữ thường (sẽ dịch nếu Orca cho phép) |
| `bots.github.setup.repoCount_one` | {{count}} repo | tên riêng/thuật ngữ giữ nguyên |
| `bots.access.place` | {{connector}} ({{workspace}}) | chỉ biến |
| `bots.google.title` | Google | tên riêng/thuật ngữ giữ nguyên |
| `bots.google.choice.gmail` | Gmail | tên riêng/thuật ngữ giữ nguyên |
| `bots.google.choice.calendar` | Calendar | chữ thường (sẽ dịch nếu Orca cho phép) |
| `bots.google.service.drive` | Drive | tên riêng/thuật ngữ giữ nguyên |
| `bots.google.notes.branding.external` | Audience: <b>External</b>. | chữ thường (sẽ dịch nếu Orca cho phép) |
| `bots.google.notes.branding.internal` | Audience: <b>Internal</b>. | chữ thường (sẽ dịch nếu Orca cho phép) |
| `bots.telegram.serviceName` | Telegram | tên riêng/thuật ngữ giữ nguyên |
| `bots.lark.service.feishu` | Feishu | tên riêng/thuật ngữ giữ nguyên |
| `bots.lark.service.lark` | Lark | tên riêng/thuật ngữ giữ nguyên |
| `bots.lark.manual.appId` | App ID | tên riêng/thuật ngữ giữ nguyên |
| `bots.lark.manual.appSecret` | App Secret | tên riêng/thuật ngữ giữ nguyên |
| `bots.lark.manual.appIdPlaceholder` | cli_… | URL/đường dẫn/mẫu nhập |
| `bots.lark.region.feishu` | Feishu (中国大陆) | tên riêng/thuật ngữ giữ nguyên |
| `bots.lark.region.lark` | Lark | tên riêng/thuật ngữ giữ nguyên |
| `bots.imessage.name` | iMessage | tên riêng/thuật ngữ giữ nguyên |
| `bots.imessage.address` | <code>{{address}}</code> | tên riêng/thuật ngữ giữ nguyên |
| `plugins.actionConfirmation.field.prompt` | prompt | chữ thường (sẽ dịch nếu Orca cho phép) |
| `plugins.actionConfirmation.fieldListSeparator` | ,  | tên riêng/thuật ngữ giữ nguyên |
| `orcaProfiles.reopenNotice.okButton` | OK | nút hệ thống |
