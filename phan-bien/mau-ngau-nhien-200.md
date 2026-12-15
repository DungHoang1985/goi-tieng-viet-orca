# 200 chuỗi ngẫu nhiên (seed 20261215)

### auto.components.settings.linear.agent.skill.install.cta.copyFailed
EN: "Failed to copy command."
VI: "Không thể sao chép lệnh."
mã (src/renderer/src/components/skills/setup/WslLinearAgentSkillInstallCta.tsx:86):
```
error instanceof Error
? error.message
: t(
'auto.components.settings.linear.agent.skill.install.cta.copyFailed',
'Failed to copy command.'
)
```

### auto.components.LinearIssueMarkdownDescriptionEditor.caa88f50d0
EN: "Bold"
VI: "Đậm"
mã (src/renderer/src/components/task-page/linear/issue-workspace/LinearIssueMarkdownToolbar.tsx:182):
```
</LinearIssueMarkdownToolbarButton>
<LinearIssueMarkdownToolbarSeparator />
<LinearIssueMarkdownToolbarButton
label={t('auto.components.LinearIssueMarkdownDescriptionEditor.caa88f50d0', 'Bold')}
active={active.bold}
disabled={disabled}
```

### auto.components.editor.conflictMarkers.commonAncestor
EN: "Common ancestor"
VI: "Tổ tiên chung"
mã (src/renderer/src/components/editor/monaco/monaco-conflict-decorations.ts:202):
```
makeMarkerDecoration(
block.baseLine,
block.baseText ?? '',
translate('auto.components.editor.conflictMarkers.commonAncestor', 'Common ancestor')
)
]
```

### auto.components.settings.MobileSettingsPane.installOutro
EN: ", then pair below."
VI: ", rồi ghép đôi bên dưới."
mã (src/renderer/src/components/settings/mobile/MobileSettingsPane.tsx:72):
```
>
{t('auto.components.settings.MobileSettingsPane.androidApkLabel', 'Android APK')}
</button>
{t('auto.components.settings.MobileSettingsPane.installOutro', ', then pair below.')}
</p>
<MobileRelayBetaNotice />
```

### auto.components.jira.connect.dialog.17787d6e4b
EN: "Atlassian Cloud"
VI: "Atlassian Cloud"
mã (src/renderer/src/components/integrations/task-trackers/jira-connect-dialog.tsx:253):
```
aria-label={t('auto.components.jira.connect.dialog.b67e919bd5', 'Jira instance type')}
>
<ToggleGroupItem value="cloud" className="h-8 px-3 text-xs">
{t('auto.components.jira.connect.dialog.17787d6e4b', 'Atlassian Cloud')}
</ToggleGroupItem>
<ToggleGroupItem value="server" className="h-8 px-3 text-xs">
```

### auto.components.browserPane.javaScriptDialog.confirm
EN: "OK"
VI: "OK"
mã (src/renderer/src/components/browser-pane/page-prompts/browser-javascript-dialog-prompt.ts:25):
```
initialFocus: type === 'prompt' ? undefined : 'confirm',
// A held Enter on the page's own button must not also answer the dialog it opened.
ignoresOpeningGesture: true,
confirmLabel: translate('auto.components.browserPane.javaScriptDialog.confirm', 'OK'),
cancelLabel: translate('auto.components.browserPane.javaScriptDialog.cancel', 'Cancel'),
fields:
```

### sourceControl.discard.unstagedChangesDescription
EN: "This will revert the unstaged changes to this file. This cannot be undone."
VI: "Thao tác này sẽ hoàn nguyên các thay đổi chưa stage của tệp này. Không thể hoàn tác."
mã (src/renderer/src/components/right-sidebar/source-control/commit/discard-confirmation.ts:64):
```
{ value0: name }
),
description: t(
'sourceControl.discard.unstagedChangesDescription',
'This will revert the unstaged changes to this file. This cannot be undone.'
),
```

### auto.components.settings.privacy.search.10124159f1
EN: "privacy"
VI: "quyền riêng tư"
mã (src/renderer/src/components/settings/privacy/privacy-search.ts:20):
```
'Anonymous product usage data, diagnostics, and telemetry controls.'
),
keywords: [
...translateSearchKeyword('auto.components.settings.privacy.search.10124159f1', 'privacy'),
...translateSearchKeyword('auto.components.settings.privacy.search.77d3180def', 'telemetry'),
...translateSearchKeyword('auto.components.settings.privacy.search.4104f6f0f3', 'analytics'),
```

### auto.runtime.gitlabIpcTimeout.timedOut
EN: "Timed out talking to GitLab."
VI: "Hết thời gian kết nối với GitLab."
mã (src/renderer/src/runtime/repository-gitlab/gitlab-ipc-timeout.ts:15):
```
// Called per-request, not at module scope, so the active locale applies.
const message =
options?.message ??
translate('auto.runtime.gitlabIpcTimeout.timedOut', 'Timed out talking to GitLab.')
let timer: ReturnType<typeof setTimeout> | undefined
return Promise.race([
```

### featureTips.botsTeammate.slackReply
EN: "On it. Running 4 agents in parallel."
VI: "Đang làm. Đang chạy song song 4 agent."
mã (src/renderer/src/components/feature-tips/BotsTipSlackVisual.tsx:114):
```
<div>
<BotMessage avatar={BOT_MASCOT_URLS.A1} name={releaseBot} time="9:41 AM">
<div className="bt-sl-text">
{t('featureTips.botsTeammate.slackReply', 'On it. Running 4 agents in parallel.')}
</div>
<div className="bt-sl-card">
```

### auto.components.TaskPage.83bce6be5c
EN: "Connect Jira"
VI: "Kết nối Jira"
mã (src/renderer/src/components/task-page/jira/Content.tsx:104):
```
</p>
<div className="mt-5 flex flex-wrap items-center justify-center gap-2">
<Button onClick={() => setJiraConnectOpen(true)}>
{t('auto.components.TaskPage.83bce6be5c', 'Connect Jira')}
</Button>
<Button variant="outline" onClick={() => hideTaskSource('jira', 'Jira')}>
```

### bots.google.notes.branding.name
EN: "App name <b>Orca</b>, and your email as the support email."
VI: "Tên ứng dụng là <b>Orca</b>, email hỗ trợ là email của bạn."
mã (src/renderer/src/components/bots/google/google-copy.ts:211):
```
return [
translate('bots.google.notes.branding.start', 'Click <b>Get started</b>.'),
translate(
'bots.google.notes.branding.name',
'App name <b>Orca</b>, and your email as the support email.'
),
```

### auto.components.sidebar.HostRemoveDialog.advanced
EN: "Advanced"
VI: "Nâng cao"
mã (src/renderer/src/components/sidebar/host-lifecycle/HostRemoveDialogSurface.tsx:271):
```
aria-expanded={advancedOpen}
className="-ml-2 text-xs"
>
{t('auto.components.sidebar.HostRemoveDialog.advanced', 'Advanced')}
<ChevronDown
className={cn('size-4 transition-transform', advancedOpen && 'rotate-180')}
```

### settings.mcpServers.agents.allOn
EN: "Turn all on"
VI: "Bật tất cả"
mã (src/renderer/src/components/settings/mcp-servers/McpServerAgentsGroup.tsx:171):
```
>
{allOn
? t('settings.mcpServers.agents.allOff', 'Turn all off')
: t('settings.mcpServers.agents.allOn', 'Turn all on')}
</Button>
) : undefined
```

### components.native-chat.composer.attachFailed
EN: "Couldn't attach {{files}}."
VI: "Không thể đính kèm {{files}}."
mã (src/renderer/src/components/native-chat/attachments/intake/native-chat-attachment-notices.ts:37):
```
"Couldn't attach {{files}}. {{reason}}",
{ files, reason }
)
: translate('components.native-chat.composer.attachFailed', "Couldn't attach {{files}}.", {
files
})
```

### auto.components.settings.ExperimentalPane.appRail.copy
EN: "Adds an icon bar to the left of the workspace list. Workspaces, Settings, and Help move onto it, and it stays visible when the list is collapsed."
VI: "Thêm thanh biểu tượng bên trái danh sách workspace. Workspace, Cài đặt và Trợ giúp được chuyển lên đó, và thanh vẫn hiển thị khi danh sách được thu gọn."
mã (src/renderer/src/components/app-rail/AppRailExperimentalSetting.tsx:34):
```
<Label>{title}</Label>
<p className="text-xs text-muted-foreground">
{t(
'auto.components.settings.ExperimentalPane.appRail.copy',
'Adds an icon bar to the left of the workspace list. Workspaces, Settings, and Help move onto it, and it stays visible when the list is collapsed.'
)}
```

### auto.lib.fix.checks.agent.launch.03c1d61f83
EN: "Unable to open the workspace attached to these checks."
VI: "Không thể mở workspace gắn với các check này."
mã (src/renderer/src/lib/source-control/checks/fix-checks-agent-launch.ts:238):
```
revealed,
agent,
translate(
'auto.lib.fix.checks.agent.launch.03c1d61f83',
'Unable to open the workspace attached to these checks.'
)
```

### components.onboarding.agentStep.agentsOpenIn
EN: "Agents open in"
VI: "Agent mở trong"
mã (src/renderer/src/components/onboarding/AgentStepSurfaceSections.tsx:55):
```
onChange?: (surface: AgentSurface) => void
}) {
const t = useTranslate()
const label = t('components.onboarding.agentStep.agentsOpenIn', 'Agents open in')
if (!onChange) {
return (
```

### auto.components.settings.Settings.8afa676615
EN: "Agents"
VI: "Agent"
mã (src/renderer/src/components/settings/page/settings-capability-section-renderers.tsx:27):
```
return (
<SettingsSection
id="agents"
title={t('auto.components.settings.Settings.8afa676615', 'Agents')}
description={t(
'auto.components.settings.Settings.ec1ba547f7',
```

### settings.general.search.keywords.claude
EN: "Claude"
VI: "Claude"
mã (src/renderer/src/components/settings/general/general-search.ts:50):
```
...translateSearchKeyword('settings.general.search.keywords.root', 'root'),
...translateSearchKeyword('settings.general.search.keywords.custom', 'custom'),
...translateSearchKeyword('settings.general.search.keywords.location', 'location'),
...translateSearchKeyword('settings.general.search.keywords.claude', 'Claude'),
...translateSearchKeyword('settings.general.search.keywords.gsd', 'GSD'),
...translateSearchKeyword(
```

### auto.components.settings.AgentsPane.03e1a5081a
EN: "on {{value0}}"
VI: "trên {{value0}}"
mã (src/renderer/src/components/settings/agents/launch/AgentDetectionCatalog.tsx:112):
```
</SettingsBadge>
{activeServerName ? (
<SettingsBadge tone="muted">
{t('auto.components.settings.AgentsPane.03e1a5081a', 'on {{value0}}', {
value0: activeServerName
})}
```

### automations.webhooksOffScheduled
EN: "Runs on its schedule only: Orca Cloud doesn’t support webhooks yet"
VI: "Chỉ chạy theo lịch: Orca Cloud chưa hỗ trợ webhook"
mã (src/renderer/src/components/automations/details/automation-wont-fire.ts:71):
```
if (names.length === 0) {
const label = scheduled
? translate(
'automations.webhooksOffScheduled',
'Runs on its schedule only: Orca Cloud doesn’t support webhooks yet'
)
```

### components.native-chat.composer.optionValueShort.medium
EN: "Med"
VI: "TB"
mã (src/renderer/src/components/native-chat/session/options/controls/native-chat-session-option-labels-text.ts:29):
```
persistent: () =>
translate('components.native-chat.composer.optionValue.persistent', 'Persistent'),
minimalShort: () => translate('components.native-chat.composer.optionValueShort.minimal', 'Min'),
mediumShort: () => translate('components.native-chat.composer.optionValueShort.medium', 'Med'),
xhighShort: () => translate('components.native-chat.composer.optionValueShort.xhigh', 'XHigh'),
fast: () => translate('components.native-chat.composer.optionValue.fast', 'Fast'),
```

### bots.templates.noMatch
EN: "No templates match “{{query}}”"
VI: "Không có mẫu nào khớp “{{query}}”"
mã (src/renderer/src/components/bots/templates/BotTemplatesEmpty.tsx:19):
```
return (
<div className="flex flex-col items-center gap-3 px-6 pt-[12vh] text-center">
<p className="text-sm font-medium text-foreground">
{t('bots.templates.noMatch', 'No templates match “{{query}}”', { query: trimmed })}
</p>
<p className="text-xs text-muted-foreground">
```

### auto.hooks.useSettingsNavigationMetadata.dev
EN: "Dev Tools"
VI: "Công cụ dev"
mã (src/renderer/src/components/settings/navigation/settings-navigation-remote-sections.ts:128):
```
? [
{
id: 'dev',
title: t('auto.hooks.useSettingsNavigationMetadata.dev', 'Dev Tools'),
description: t(
'auto.hooks.useSettingsNavigationMetadata.devDescription',
```

### sparsePreset.openFolder
EN: "Open {{name}}"
VI: "Mở {{name}}"
mã (src/renderer/src/components/sparse/SparseDirectoryPicker.tsx:232):
```
type="button"
variant="ghost"
size="icon-xs"
aria-label={t('sparsePreset.openFolder', 'Open {{name}}', {
name: entry.name
})}
```

### auto.components.taskPageJiraLoadState.jqlFailed
EN: "Jira couldn't run this JQL query. Check the syntax and try again."
VI: "Jira không thể chạy truy vấn JQL này. Kiểm tra cú pháp rồi thử lại."
mã (src/renderer/src/components/task-page/jira/listing/task-page-jira-load-state.ts:69):
```
}
if (/\bjql\b|\bsyntax\b/i.test(message)) {
return translate(
'auto.components.taskPageJiraLoadState.jqlFailed',
"Jira couldn't run this JQL query. Check the syntax and try again."
)
```

### components.native-chat.automationRun.deadlineReached
EN: "Deadline reached"
VI: "Đã đến hạn chót"
mã (src/renderer/src/components/native-chat/automation-run/automation-run-wording.ts:32):
```
startError: 'components.native-chat.automationRun.startError',
couldNotStart: 'components.native-chat.automationRun.couldNotStart',
queued: 'components.native-chat.automationRun.queued',
deadlineReached: 'components.native-chat.automationRun.deadlineReached',
due: 'components.native-chat.automationRun.due',
dueRan: 'components.native-chat.automationRun.dueRan',
```

### bots.tools.signInFailure.desktopOnly
EN: "Sign in from Orca on {{host}}."
VI: "Đăng nhập từ Orca trên {{host}}."
mã (src/shared/bot-tool-sign-in.ts:91):
```
case 'no-tool':
return t('bots.tools.signInFailure.noTool', 'This bot no longer has that tool.')
case 'desktop-only':
return t('bots.tools.signInFailure.desktopOnly', 'Sign in from Orca on {{host}}.', { host })
case 'denied':
return t('bots.tools.signInFailure.denied', 'Access wasn’t allowed.')
```

### bots.firstScreen.tryAgain
EN: "Try again"
VI: "Thử lại"
mã (src/renderer/src/components/bots/BotFirstScreen.tsx:106):
```
}}
>
<RotateCcw />
{t('bots.firstScreen.tryAgain', 'Try again')}
</Button>
</div>
```

### auto.components.right.sidebar.SearchHeader.693cbeadd0
EN: "Search"
VI: "Tìm kiếm"
mã (src/renderer/src/components/right-sidebar/file-explorer/content-search/SearchQueryRow.tsx:104):
```
aria-activedescendant={activeDescendantId}
className={EXPLORER_QUERY_INPUT_CLASS}
aria-label={t('auto.components.right.sidebar.SearchQueryRow.queryLabel', 'Search files')}
placeholder={t('auto.components.right.sidebar.SearchHeader.693cbeadd0', 'Search')}
value={query}
onChange={onQueryChange}
```

### bots.items.chat.youCanceledMany
EN: "You canceled {{count}} items: {{items}}"
VI: "Bạn đã hủy {{count}} mục: {{items}}"
mã (src/shared/bots/bot-item-note-lines.ts:239):
```
)
: to === 'canceled'
? around(
t('bots.items.chat.youCanceledMany', 'You canceled {{count}} items: {{items}}', {
items: ITEMS,
count
```

### auto.components.editor.check.run.details.fix.with.ai.4f2d9a8c17
EN: "Select a repository before launching an AI action."
VI: "Chọn một repo trước khi chạy thao tác AI."
mã (src/renderer/src/components/editor/check-details/actions/check-run-details-fix-context.ts:142):
```
const repo = store.repos.find((candidate) => candidate.id === worktree.repoId) ?? null
if (!repo) {
return t(
'auto.components.editor.check.run.details.fix.with.ai.4f2d9a8c17',
'Select a repository before launching an AI action.'
)
```

### components.native-chat.goal.limited
EN: "Goal limited"
VI: "Mục tiêu bị giới hạn"
mã (src/renderer/src/components/native-chat/session/goals/native-chat-thread-goal-presentation.ts:21):
```
case 'blocked':
return t('components.native-chat.goal.blocked', 'Goal blocked')
case 'limited':
return t('components.native-chat.goal.limited', 'Goal limited')
case null:
return null
```

### auto.components.github.GitHubMarkdownComposer.ec6310b731
EN: "Use an http:// or https:// image URL."
VI: "Dùng URL ảnh http:// hoặc https://."
mã (src/renderer/src/components/github/use-image-input.ts:49):
```
if (imageUrlState.status === 'invalid') {
toast.error(
translate(
'auto.components.github.GitHubMarkdownComposer.ec6310b731',
'Use an http:// or https:// image URL.'
)
```

### auto.components.new.workspace.SetProjectLocationDialog.browseFolderHelp
EN: "Use an existing checkout or folder on this host."
VI: "Dùng bản checkout hoặc thư mục có sẵn trên máy chủ này."
mã (src/renderer/src/components/new-workspace/project-location/SetProjectLocationDialog.tsx:238):
```
'Browse folder'
)}
description={t(
'auto.components.new.workspace.SetProjectLocationDialog.browseFolderHelp',
'Use an existing checkout or folder on this host.'
)}
```

### auto.components.settings.privacy.search.83a6cd79b3
EN: "do not track"
VI: "không theo dõi"
mã (src/renderer/src/components/settings/privacy/privacy-search.ts:77):
```
),
keywords: [
...translateSearchKeyword(
'auto.components.settings.privacy.search.83a6cd79b3',
'do not track'
),
```

### bots.google.state.adminBlocked
EN: "Your company’s Google admin blocked it"
VI: "Quản trị viên Google của công ty bạn đã chặn"
mã (src/renderer/src/components/bots/google/google-copy.ts:78):
```
case 'blocked-by-admin':
return {
label: translate(
'bots.google.state.adminBlocked',
'Your company’s Google admin blocked it'
),
```

### auto.components.settings.SettingsSidebar.e0900f83e7
EN: "SSH"
VI: "SSH"
mã (src/renderer/src/components/settings/navigation/SettingsProjectNavRow.tsx:157):
```
parseExecutionHostId(getSettingsCheckoutHostId(project.setups[0]))?.kind === 'ssh' ? (
<span className="ms-auto inline-flex shrink-0 items-center gap-1 text-3xs text-muted-foreground">
<Server className="size-3" />
{t('auto.components.settings.SettingsSidebar.e0900f83e7', 'SSH')}
</span>
) : null}
```

### settings.artifacts.teamDisabled
EN: "Artifact sharing is turned off by your team."
VI: "Nhóm của bạn đã tắt chia sẻ artifact."
mã (src/renderer/src/components/artifacts/ArtifactPublishButton.tsx:294):
```
<p className="text-xs font-medium">
{teamBlocked
? t(
'settings.artifacts.teamDisabled',
'Artifact sharing is turned off by your team.'
)
```

### auto.components.NativeChatResumeFailureGuidance.conversationGoneShort
EN: "Its saved conversation is gone."
VI: "Cuộc trò chuyện đã lưu không còn nữa."
mã (src/renderer/src/components/native-chat-recovery/failures/native-chat-resume-failure-guidance.ts:104):
```
if (detail !== undefined && CONVERSATION_GONE.has(detail)) {
return {
text: t(
'auto.components.NativeChatResumeFailureGuidance.conversationGoneShort',
'Its saved conversation is gone.'
),
```

### settings.sharedLinks.keywordShare
EN: "share"
VI: "chia sẻ"
mã (src/renderer/src/components/settings/navigation/settings-navigation-workflow-sections.ts:88):
```
keywords: [
t('settings.sharedLinks.keywordBots', 'bots'),
t('settings.sharedLinks.keywordSkills', 'skills'),
t('settings.sharedLinks.keywordShare', 'share')
]
}
```

### keybindings.title.editorNavigateBack
EN: "Navigate back"
VI: "Quay lại"
mã (src/renderer/src/components/settings/shortcuts/keybinding-title-copy.ts:118):
```
'editor.copyContext': () => translate('keybindings.title.258e7f75ec', 'Copy context'),
'editor.previousChange': () => translate('keybindings.title.324e886c0f', 'Go to previous change'),
'editor.nextChange': () => translate('keybindings.title.7055c70bdb', 'Go to next change'),
'editor.navigateBack': () => translate('keybindings.title.editorNavigateBack', 'Navigate back'),
'editor.navigateForward': () =>
translate('keybindings.title.editorNavigateForward', 'Navigate forward'),
```

### components.native-chat.composerErrors.goalObjectiveMissing
EN: "Describe the goal after /goal."
VI: "Mô tả mục tiêu sau /goal."
mã (src/renderer/src/components/native-chat/composer/submit/structured-composer-command-error-text.ts:11):
```
const COPY: Record<StructuredComposerFailureCode, (name: string, value: string) => string> = {
goalObjectiveMissing: () =>
translate(
'components.native-chat.composerErrors.goalObjectiveMissing',
EN.goalObjectiveMissing
),
```

### auto.components.stats.usage.overview.sections.52d9221dc0
EN: "Recent token activity heatmap"
VI: "Biểu đồ nhiệt hoạt động token gần đây"
mã (src/renderer/src/components/stats/usage-overview-sections.tsx:206):
```
<div
className="grid grid-cols-[repeat(14,minmax(0,1fr))] gap-1 sm:grid-cols-[repeat(21,minmax(0,1fr))]"
aria-label={t(
'auto.components.stats.usage.overview.sections.52d9221dc0',
'Recent token activity heatmap'
)}
```

### auto.components.settings.DeveloperPermissionsPane.4a73f5217a
EN: "Apple Events for scripts that control other local apps."
VI: "Apple Events cho các script điều khiển ứng dụng cục bộ khác."
mã (src/renderer/src/components/settings/developer-permissions/DeveloperPermissionsPane.tsx:149):
```
},
get description() {
return translate(
'auto.components.settings.DeveloperPermissionsPane.4a73f5217a',
'Apple Events for scripts that control other local apps.'
)
```

### automations.runFailures.wslDistroStopped
EN: "The WSL distro {{distro}} is stopped, so this scheduled run did not start it. Start the distro or use Run now; later runs go ahead while it runs."
VI: "Bản phân phối WSL {{distro}} đang dừng, nên lần chạy theo lịch này không khởi động nó. Khởi động bản phân phối hoặc dùng Chạy ngay; các lần chạy sau sẽ tiếp tục khi nó đang chạy."
mã (src/renderer/src/components/automations/runs/automation-run-error-copy.ts:181):
```
wslDistroStopped: (params) => {
const distro = params?.distro
return typeof distro === 'string'
? translate('automations.runFailures.wslDistroStopped', EN.wslDistroStopped, { distro })
: null
},
```

### auto.components.feature.wall.agent.capability.setup.status.aa8e143a2f
EN: "Could not check install"
VI: "Không thể kiểm tra cài đặt"
mã (src/renderer/src/components/feature-wall/setup/agent-capabilities/agent-capability-setup-status.ts:181):
```
if (skill.error) {
return {
label: t(
'auto.components.feature.wall.agent.capability.setup.status.aa8e143a2f',
'Could not check install'
),
```

### auto.components.settings.recoverServer.written
EN: "Written"
VI: "Thời điểm ghi"
mã (src/renderer/src/components/settings/ssh/server-actions/SshHostRecoverServerAction.tsx:257):
```
<dd className="font-mono break-all text-foreground">{evidence.bootId}</dd>
<dt>{t('auto.components.settings.recoverServer.currentBoot', 'Current boot')}</dt>
<dd className="font-mono break-all text-foreground">{evidence.currentBootId}</dd>
<dt>{t('auto.components.settings.recoverServer.written', 'Written')}</dt>
<dd className="text-foreground">
{formatUiRelativeTime(-evidence.ageMinutes * 60_000, intlLocale)}
```

### workspaceSpace.delete.unmanaged
EN: "This workspace is no longer managed by Orca."
VI: "Workspace này không còn do Orca quản lý."
mã (src/renderer/src/components/status-bar/workspace-storage/table/workspace-space-worktree-actions.tsx:59):
```
? t('workspaceSpace.delete.main', 'The main worktree is protected.')
: !canOpenWorkspace
? t(
'workspaceSpace.delete.unmanaged',
'This workspace is no longer managed by Orca.'
)
```

### auto.components.github.pr.merge.state.f03028e055
EN: "This pull request is still a draft"
VI: "Pull request này vẫn là bản nháp"
mã (src/renderer/src/components/github/github-pr-merge-state.ts:100):
```
return {
label: t('auto.components.github.pr.merge.state.ec8e2cebaa', 'Draft'),
tooltip: t(
'auto.components.github.pr.merge.state.f03028e055',
'This pull request is still a draft'
)
```

### components.native-chat.usageLimitActions.autoContinueSettings
EN: "Auto-continue settings"
VI: "Cài đặt tự động tiếp tục"
mã (src/renderer/src/components/native-chat/usage/NativeChatUsageLimitRowControls.tsx:414):
```
"Won't continue automatically"
)
: t(
'components.native-chat.usageLimitActions.autoContinueSettings',
'Auto-continue settings'
)
```

### auto.components.repo.ProjectPeek.openUpstream
EN: "Open {{value0}} in browser"
VI: "Mở {{value0}} trong trình duyệt"
mã (src/renderer/src/components/repo/project-peek/ProjectPeek.tsx:117):
```
<ExternalLinkLine
url={buildGitHubRepoUrl(upstream)}
icon={GitFork}
label={t('auto.components.repo.ProjectPeek.openUpstream', 'Open {{value0}} in browser', {
value0: upstreamSlug
})}
```

### auto.components.settings.PluginMarketplaceBrowser.empty
EN: "The configured catalogs do not list any plugins."
VI: "Các danh mục đã cấu hình không có plugin nào."
mã (src/shared/plugins/languages/plugin-translatable-chrome.ts:44):
```
'auto.components.settings.PluginMarketplaceBrowser.loading',
'auto.components.settings.PluginMarketplaceBrowser.tryAgain',
'auto.components.settings.PluginMarketplaceBrowser.clearSearch',
'auto.components.settings.PluginMarketplaceBrowser.empty',
'auto.components.settings.PluginMarketplaceBrowser.emptyTitle',
'auto.components.settings.PluginMarketplaceBrowser.noInstalled',
```

### auto.store.slices.repos.2dcd706774
EN: "Project also exists in another profile"
VI: "Dự án cũng có trong một hồ sơ khác"
mã (src/renderer/src/store/projects/project-profile-presence.ts:41):
```
return
}
toast.warning(
translate('auto.store.slices.repos.2dcd706774', 'Project also exists in another profile'),
{ description }
)
```

### bots.items.readFailedClosedPage
EN: "Couldn't read more closed items."
VI: "Không thể đọc thêm các mục đã đóng."
mã (src/renderer/src/components/bots/items/BotItemsReadFailed.tsx:21):
```
<div role="alert" className="flex items-center gap-2 px-2 py-1.5 text-xs text-muted-foreground">
<span className="min-w-0 flex-1">
{closedPage
? t('bots.items.readFailedClosedPage', "Couldn't read more closed items.")
: stale
? t('bots.items.readFailedStale', "Couldn't refresh items. Showing the last read.")
```

### auto.components.right.sidebar.checks.panel.content.6cc6eace26
EN: "Delete"
VI: "Xóa"
mã (src/renderer/src/components/right-sidebar/checks-panel/comments/comment-controls.tsx:276):
```
{hasDelete ? (
<DropdownMenuItem variant="destructive" onSelect={() => void onDelete?.()}>
<Trash />
{t('auto.components.right.sidebar.checks.panel.content.6cc6eace26', 'Delete')}
</DropdownMenuItem>
) : null}
```

### components.native-chat.providerFrame.byteCount_one
EN: "{{count}} byte"
VI: "{{count}} byte"
mã (src/renderer/src/components/native-chat/messages/diagnostics/NativeChatProviderDetails.tsx:46):
```
frame?.payload.truncated ? (
<span>
·{' '}
{t('components.native-chat.providerFrame.byteCount', '{{count}} bytes', {
count: frame.payload.byteLength,
defaultValue_one: '{{count}} byte'
```

### auto.components.sidebar.SidebarFeedbackImageAttachments.removeImage
EN: "Remove {{fileName}}"
VI: "Gỡ {{fileName}}"
mã (src/renderer/src/components/sidebar/sidebar-feedback/SidebarFeedbackImageAttachments.tsx:119):
```
variant="outline"
size="icon-xs"
aria-label={t(
'auto.components.sidebar.SidebarFeedbackImageAttachments.removeImage',
'Remove {{fileName}}',
{ fileName: image.name }
```

### components.onboarding.agentStep.terminalAgents
EN: "Available as terminal agents"
VI: "Dùng được dưới dạng agent terminal"
mã (src/renderer/src/components/onboarding/AgentStep.tsx:256):
```
<div className="space-y-3">
<AgentSectionHeader
label={t(
'components.onboarding.agentStep.terminalAgents',
'Available as terminal agents'
)}
```

### auto.components.sidebar.WorktreeCardMeta.openAutomation
EN: "Open automation"
VI: "Mở tự động hóa"
mã (src/renderer/src/components/sidebar/workspace-card/details/WorktreeCardAutomationDetailSection.tsx:92):
```
{onOpenAutomation && canOpenAutomation && (
<MetadataActionIcon
label={t(
'auto.components.sidebar.WorktreeCardMeta.openAutomation',
'Open automation'
)}
```

### sourceControl.branchPicker.dirty_one
EN: "Commit or discard {{count}} changed file before switching branches."
VI: "Commit hoặc hủy bỏ {{count}} tệp đã thay đổi trước khi chuyển nhánh."
mã (src/renderer/src/components/right-sidebar/source-control/branches/WorkspaceBranchPicker.tsx:151):
```
)
: entries.length
? t(
'sourceControl.branchPicker.dirty',
'Commit or discard {{count}} changed files before switching branches.',
{
```

### auto.components.sidebar.WorktreeVisibilitySourceList.other
EN: "Other locations"
VI: "Vị trí khác"
mã (src/renderer/src/components/sidebar/workspace-visibility/sources/worktree-visibility-source-rows.ts:50):
```
: t('auto.components.sidebar.WorktreeVisibilitySourceList.gsd', 'GSD')
}
if (source.kind === 'other') {
return t('auto.components.sidebar.WorktreeVisibilitySourceList.other', 'Other locations')
}
return (
```

### auto.components.stats.CodexUsagePane.95d2d89285
EN: "Top model:"
VI: "Model dùng nhiều nhất:"
mã (src/renderer/src/components/stats/CodexUsageDetails.tsx:35):
```
<div className="grid gap-4 xl:grid-cols-2">
<UsageBreakdownSection
title={t('auto.components.stats.CodexUsagePane.5a0d1d69cd', 'By model')}
topLabel={t('auto.components.stats.CodexUsagePane.95d2d89285', 'Top model:')}
topValue={summary?.topModel}
rows={modelBreakdown.map((row) => ({
```

### auto.components.settings.computer.use.search.9210db582b
EN: "Allow agents to inspect screenshots and operate local apps when you ask."
VI: "Cho phép agent xem ảnh chụp màn hình và thao tác ứng dụng cục bộ khi bạn yêu cầu."
mã (src/renderer/src/components/settings/computer-use/computer-use-search.ts:13):
```
targetSectionId: COMPUTER_USE_SETTINGS_TARGET_ID,
title: translate('auto.components.settings.computer.use.search.c3c3d70b5e', 'Computer use'),
description: translate(
'auto.components.settings.computer.use.search.9210db582b',
'Allow agents to inspect screenshots and operate local apps when you ask.'
),
```

### settings.project.worktrees.defaultsDesc
EN: "Default branch, directory, and visibility for new worktrees."
VI: "Nhánh, thư mục và chế độ hiển thị mặc định cho worktree mới."
mã (src/renderer/src/components/settings/repository/project/ProjectSettingsSubpageView.tsx:182):
```
<SettingsGroup
title={t('settings.project.worktrees.defaultsTitle', 'Worktree defaults')}
description={t(
'settings.project.worktrees.defaultsDesc',
'Default branch, directory, and visibility for new worktrees.'
)}
```

### auto.components.right.sidebar.AiVaultPanel.noAgentsSelected
EN: "No agents selected"
VI: "Chưa chọn agent nào"
mã (src/renderer/src/components/right-sidebar/ai-vault/search/AiVaultPanelSearch.tsx:109):
```
'Search matches session details and message previews. To search full conversations, enable full-text search (indexes local transcripts, unredacted). Paired devices can se
)
} else if (noAgents) {
message = t('auto.components.right.sidebar.AiVaultPanel.noAgentsSelected', 'No agents selected')
} else if (search.titleOnly) {
message = t(
```

### auto.components.browser.pane.BrowserPane.759f32af29
EN: "Downloading"
VI: "Đang tải xuống"
mã (src/renderer/src/components/browser-pane/navigate/browser-page-download-list.tsx:35):
```
? download.progressState === 'interrupted'
? t('auto.components.browser.pane.BrowserPane.39c04fed61', 'Downloading paused')
: (progressLabel ??
t('auto.components.browser.pane.BrowserPane.759f32af29', 'Downloading'))
: download.status === 'completed'
? download.claimLabel
```

### auto.components.browser.pane.BrowserPane.4328a0a062
EN: "Grab failed: {{value0}}"
VI: "Lấy phần tử thất bại: {{value0}}"
mã (src/renderer/src/components/browser-pane/annotate/browser-guest-grab-banner.tsx:46):
```
}
const bannerMessage =
grab.state === 'error'
? t('auto.components.browser.pane.BrowserPane.4328a0a062', 'Grab failed: {{value0}}', {
value0: grab.error ?? 'Unknown error'
})
```

### auto.components.GitHubItemDialog.ce360fc318
EN: "Failed to disable auto-merge"
VI: "Không thể tắt auto-merge"
mã (src/renderer/src/components/github-item-dialog/land-pull-request/pr-actions-panel.tsx:283):
```
codeHostErrorText(result) ||
(enabled
? t('auto.components.GitHubItemDialog.825a8fb8cd', 'Failed to enable auto-merge')
: t('auto.components.GitHubItemDialog.ce360fc318', 'Failed to disable auto-merge'))
)
return
```

### accounts.antigravity.gcpProject
EN: "Google Cloud project"
VI: "Dự án Google Cloud"
mã (src/renderer/src/components/provider-accounts/AntigravityChatGcpFields.tsx:33):
```
<div className="grid gap-3 sm:grid-cols-2">
<div className="min-w-0 space-y-1.5">
<Label htmlFor={`${id}-project`}>
{t('accounts.antigravity.gcpProject', 'Google Cloud project')}
</Label>
<Input
```

### auto.components.editor.RichMarkdownEditor.citationFallbackLabel
EN: "Citation"
VI: "Trích dẫn"
mã (src/renderer/src/components/editor/rich-markdown/links/rich-markdown-selected-link-actions.ts:86):
```
t: Translate = translate
): string {
const label =
status.label || t('auto.components.editor.RichMarkdownEditor.citationFallbackLabel', 'Citation')
if (status.openEnabled) {
return t(
```

### wslMove.result.reloadFailed
EN: "The window did not reload. Try again."
VI: "Cửa sổ chưa tải lại. Thử lại."
mã (src/renderer/src/components/wsl-move/WslMoveResultBody.tsx:51):
```
)
case 'never-landed':
case 'request-failed':
return t('wslMove.result.reloadFailed', 'The window did not reload. Try again.')
}
}
```

### automations.openConnectors
EN: "Open connectors"
VI: "Mở connector"
mã (src/renderer/src/components/automations/details/AutomationWontFireNote.tsx:75):
```
<span className="min-w-0 truncate">{wontFire.label}</span>
{wontFire.needsConnector ? (
<Button variant="link" size="xs" onClick={() => manageConnectors(wontFire.bot)}>
{t('automations.openConnectors', 'Open connectors')}
</Button>
) : null}
```

### settings.project.connectors.awsTitle
EN: "AWS Secrets Manager"
VI: "AWS Secrets Manager"
mã (src/renderer/src/components/settings/repository/project/ProjectAwsProviderDialog.tsx:91):
```
<span className="inline-flex items-center gap-2">
<AwsBrandIcon className="h-4 w-6 text-foreground/85" />
{initialConfig?.enabled
? t('settings.project.connectors.awsTitle', 'AWS Secrets Manager')
: t('settings.project.connectors.connectAwsTitle', 'Connect AWS Secrets Manager')}
</span>
```

### auto.components.linear.project.view.surfaces.7616c986c6
EN: "Open {{value0}} issues"
VI: "Mở các issue của {{value0}}"
mã (src/renderer/src/components/task-page/linear/projects/linear-project-table-content.tsx:217):
```
onUseProjectIssues(project)
}}
aria-label={t(
'auto.components.linear.project.view.surfaces.7616c986c6',
'Open {{value0}} issues',
{ value0: project.name }
```

### workspace.links.duplicate
EN: "This link is already attached."
VI: "Liên kết này đã được đính kèm."
mã (src/renderer/src/components/sidebar/workspace-card/metadata/WorktreeLinkedItemsField.tsx:93):
```
return false
}
if (isWorkspaceAttachmentLinked(items, item)) {
setError(t('workspace.links.duplicate', 'This link is already attached.'))
return false
}
```

### auto.components.settings.token.source.control.integration.cards.7bbc9c64f0
EN: "Set"
VI: "Đặt"
mã (src/renderer/src/components/integrations/source-control/token-source-control-integration-cards.tsx:79):
```
) : status === 'not-configured' ? (
<>
{t(
'auto.components.settings.token.source.control.integration.cards.7bbc9c64f0',
'Set'
)}{' '}
```

### auto.components.settings.PrivacyDiagnosticsSection.a2b3505c77
EN: "Review file created"
VI: "Đã tạo tệp để xem xét"
mã (src/renderer/src/components/settings/privacy/PrivacyDiagnosticsSection.tsx:73):
```
setTicketId(null)
toast.success(
translate(
'auto.components.settings.PrivacyDiagnosticsSection.a2b3505c77',
'Review file created'
)
```

### profileState.repairChoice.restUnchanged
EN: "Everything else stays as it is now."
VI: "Mọi thứ khác giữ nguyên như hiện tại."
mã (src/main/persistence/profile-state/startup/profile-state-startup-recovery-dialog.ts:227):
```
...new Set(lines),
'',
deps.translate(
'profileState.repairChoice.restUnchanged',
'Everything else stays as it is now.'
),
```

### settings.windowMaterial.off
EN: "Opaque"
VI: "Đục"
mã (src/renderer/src/components/settings/appearance/WindowMaterialSetting.tsx:35):
```
t: Translate = translate
): string {
if (material === 'off') {
return t('settings.windowMaterial.off', 'Opaque')
}
if (material === 'translucent') {
```

### auto.components.settings.GitPane.1ffaadf0a0
EN: "Prefix added to branch names when creating worktrees."
VI: "Tiền tố thêm vào tên nhánh khi tạo worktree."
mã (src/renderer/src/components/settings/source-control/BranchPrefixSetting.tsx:66):
```
<SearchableSetting
title={t('auto.components.settings.GitPane.7826f35f63', 'Branch prefix')}
description={t(
'auto.components.settings.GitPane.1ffaadf0a0',
'Prefix added to branch names when creating worktrees.'
)}
```

### auto.store.slices.worktrees.localBaseRefShallowHistoryTitle
EN: "Local {{value0}} not updated: shallow clone"
VI: "Chưa cập nhật {{value0}} cục bộ: bản clone nông"
mã (src/renderer/src/store/slices/worktrees/create/local-base-ref-refresh-toast.tsx:95):
```
function refreshFailureTitle(result: LocalBaseRefRefreshResult): string {
if (result.shallowHistory) {
return translate(
'auto.store.slices.worktrees.localBaseRefShallowHistoryTitle',
'Local {{value0}} not updated: shallow clone',
{ value0: result.localBranch }
```

### auto.components.contextual.tours.contextual.tour.step.copy.tasks.filter.body
EN: "Use presets and search to narrow issues, reviews, merge requests, or tasks."
VI: "Dùng bộ lọc có sẵn và tìm kiếm để thu hẹp issue, review, merge request hoặc việc."
mã (src/renderer/src/components/contextual-tours/contextual-tour-step-copy.ts:177):
```
'Filter to the work you need'
),
body: translate(
'auto.components.contextual.tours.contextual.tour.step.copy.tasks.filter.body',
'Use presets and search to narrow issues, reviews, merge requests, or tasks.'
)
```

### orcaProfiles.managedPolicy.errors.invalidOfflineGraceHours
EN: "offlineGraceHours must be an integer between 1 and {{max}}."
VI: "offlineGraceHours phải là số nguyên từ 1 đến {{max}}."
mã (src/renderer/src/components/orca-profiles/managed-policy-error-copy.ts:36):
```
)
case 'invalid-offline-grace-hours':
return t(
'orcaProfiles.managedPolicy.errors.invalidOfflineGraceHours',
'offlineGraceHours must be an integer between 1 and {{max}}.',
{ max: MAX_MANAGED_OFFLINE_GRACE_HOURS }
```

### auto.components.settings.accounts.search.421c6be25e
EN: "id"
VI: "id"
mã (src/renderer/src/components/settings/accounts/accounts-minimax-search.ts:22):
```
groupId: [
...translateSearchKeyword('auto.components.settings.accounts.search.d16378a88f', 'minimax'),
...translateSearchKeyword('settings.accounts.search.group', 'group'),
...translateSearchKeyword('auto.components.settings.accounts.search.421c6be25e', 'id'),
...translateSearchKeyword('auto.components.settings.accounts.search.e949b08ffb', 'rate limit')
],
```

### auto.components.feature.wall.feature.wall.setup.checklist.localized.copy.62bac8f43c
EN: "Work in 2 different worktrees at once. Each one is isolated (even in the same project). Perfect for working on 2 features at once."
VI: "Làm việc trong 2 worktree khác nhau cùng lúc. Mỗi worktree được tách biệt (kể cả trong cùng một dự án). Rất hợp để làm 2 tính năng cùng lúc."
mã (src/renderer/src/components/feature-wall/setup/feature-wall-setup-checklist-localized-copy.ts:18):
```
'Work on two tasks at once'
),
description: translate(
'auto.components.feature.wall.feature.wall.setup.checklist.localized.copy.62bac8f43c',
'Work in 2 different worktrees at once. Each one is isolated (even in the same project). Perfect for working on 2 features at once.'
)
```

### settings.browser.userAgent.optionCleanTooltip
EN: "Removes Orca and Electron tokens to match imported Chrome sessions."
VI: "Gỡ các token Orca và Electron để khớp với phiên Chrome đã nhập."
mã (src/renderer/src/components/settings/browser/BrowserUserAgentSetting.tsx:124):
```
disabled: saving,
label: t('settings.browser.userAgent.optionClean', 'Cleaned'),
tooltip: t(
'settings.browser.userAgent.optionCleanTooltip',
'Removes Orca and Electron tokens to match imported Chrome sessions.'
)
```

### bots.google.setup.unwatchableDownloads
EN: "Orca can't watch your Downloads folder. Add the file instead."
VI: "Orca không thể theo dõi thư mục Downloads. Hãy thêm tệp theo cách thủ công."
mã (src/main/google/google-key-download-watch.ts:25):
```
function unwatchableDownloadsMessage(): string {
const translate = getRuntimeDesktopSurface().translateNotification ?? englishTranslate
return translate(
'bots.google.setup.unwatchableDownloads',
"Orca can't watch your Downloads folder. Add the file instead."
)
```

### auto.components.right.sidebar.SearchHeader.6234a5ef85
EN: "Use Regular Expression"
VI: "Dùng biểu thức chính quy"
mã (src/renderer/src/components/right-sidebar/file-explorer/content-search/SearchQueryRow.tsx:175):
```
active={useRegex}
onClick={onToggleRegex}
title={t(
'auto.components.right.sidebar.SearchHeader.6234a5ef85',
'Use Regular Expression'
)}
```

### auto.components.TaskPage.7d08e8be0f
EN: "Start"
VI: "Bắt đầu"
mã (src/renderer/src/components/task-page/github/listing/Rows.tsx:310):
```
>
{attachedWorkspace
? t('auto.components.TaskPage.7753652524', 'Resume')
: t('auto.components.TaskPage.7d08e8be0f', 'Start')}
<ArrowRight className="size-3" />
</Button>
```

### settings.repositoryFormatter.includeHelp
EN: "Match paths relative to the workspace root. No matching glob means no formatting. * and ** skip dot-prefixed names; list them explicitly, e.g. .github/**/*.yml. Enable Format on Save in General > Editor to use this command."
VI: "Khớp đường dẫn tương đối so với thư mục gốc của workspace. Không có glob nào khớp thì không định dạng. * và ** bỏ qua các tên bắt đầu bằng dấu chấm; hãy liệt kê chúng rõ ràng, ví dụ .github/**/*.yml. Bật Định dạng khi lưu trong Chung > Trình soạn thảo để dùng lệnh này."
mã (src/renderer/src/components/settings/repository/RepositoryFormatterSection.tsx:132):
```
/>
<p className="text-xs text-muted-foreground">
{t(
'settings.repositoryFormatter.includeHelp',
'Match paths relative to the workspace root. No matching glob means no formatting. * and ** skip dot-prefixed names; list them explicitly, e.g. .github/**/*.yml. Enable F
)}
```

### bots.batchMenu.andMore
EN: "{{names}} and {{count}} more"
VI: "{{names}} và {{count}} bot khác"
mã (src/renderer/src/components/bots/BotBatchContextMenu.tsx:56):
```
if (extra <= 0) {
return names.join(', ')
}
return t('bots.batchMenu.andMore', '{{names}} and {{count}} more', {
names: names.join(', '),
count: extra
```

### auto.components.right.sidebar.FileExplorerRow.b3e288bf41
EN: "Failed to download '{{value0}}'."
VI: "Không thể tải xuống '{{value0}}'."
mã (src/renderer/src/components/right-sidebar/file-explorer/panel/file-explorer-row-file-transfer.ts:31):
```
extractIpcErrorMessage(
error,
translate(
'auto.components.right.sidebar.FileExplorerRow.b3e288bf41',
"Failed to download '{{value0}}'.",
{ value0: node.name }
```

### components.workspace.cleanup.browse.undeletable
EN: "{{count}} can't be deleted"
VI: "{{count}} không thể xóa"
mã (src/renderer/src/components/workspace-cleanup/dialog/workspace-cleanup-pick-step.tsx:244):
```
</ScrollArea>
{lockedCount > 0 ? (
<p className="px-4 pt-2 text-xs text-muted-foreground">
{t('components.workspace.cleanup.browse.undeletable', "{{count}} can't be deleted", {
count: lockedCount
})}
```

### terminal.stalledDaemonBanner.review
EN: "Review restart options"
VI: "Xem các tùy chọn khởi động lại"
mã (src/renderer/src/components/maintenance/terminal-daemon/StalledTerminalDaemonBanner.tsx:70):
```
)}
</p>
<Button type="button" variant="outline" size="xs" onClick={openTerminalManageSessions}>
{t('terminal.stalledDaemonBanner.review', 'Review restart options')}
</Button>
</div>
```

### auto.components.linear-issue-attribute-filter-dropdowns.removeFilter
EN: "Remove {{value0}} filter"
VI: "Gỡ bộ lọc {{value0}}"
mã (src/renderer/src/components/task-page/linear/filters/linear-issue-attribute-filter-dropdowns.tsx:98):
```
<button
type="button"
aria-label={t(
'auto.components.linear-issue-attribute-filter-dropdowns.removeFilter',
'Remove {{value0}} filter',
{ value0: label }
```

### auto.components.settings.integrations.search.7166b9090c
EN: "GitHub authentication via the gh CLI."
VI: "Xác thực GitHub qua gh CLI."
mã (src/renderer/src/components/settings/integrations/integrations-search.ts:28):
```
'GitHub integration'
),
description: translate(
'auto.components.settings.integrations.search.7166b9090c',
'GitHub authentication via the gh CLI.'
),
```

### auto.components.settings.RuntimeEnvironmentsPane.05e0fc3ebf
EN: "Switch to"
VI: "Chuyển sang"
mã (src/renderer/src/components/settings/runtime-environments/catalog/runtime-environment-dialogs.tsx:55):
```
{pendingSwitchValue ? (
<div className="rounded-md border border-border/70 bg-muted/35 px-3 py-2 text-xs">
<div className="text-muted-foreground">
{t('auto.components.settings.RuntimeEnvironmentsPane.05e0fc3ebf', 'Switch to')}
</div>
<div className="mt-0.5 truncate font-medium">
```

### auto.components.status.bar.StatusBar.claudeConfirmHostResetCount
EN: "This uses one of {{count}} {{kind}} for {{account}} on {{host}} and {{effect}}."
VI: "Thao tác này dùng một trong {{count}} {{kind}} cho {{account}} trên {{host}} và {{effect}}."
mã (src/renderer/src/components/status-bar/accounts/claude-reset-copy.ts:126):
```
return accountLabel && hostLabel
? useCount
? t(
'auto.components.status.bar.StatusBar.claudeConfirmHostResetCount',
'This uses one of {{count}} {{kind}} for {{account}} on {{host}} and {{effect}}.',
vars
```

### auto.components.right.sidebar.github.refresh.error.copy.de088015e8
EN: "Couldn't refresh. GitHub is rate-limiting requests. Showing the last known status."
VI: "Không thể làm mới. GitHub đang giới hạn số yêu cầu. Đang hiển thị trạng thái gần nhất."
mã (src/renderer/src/components/right-sidebar/hosted-review/provider-actions/github-refresh-error-copy.ts:75):
```
}
if (errorType === 'rate_limited') {
return t(
'auto.components.right.sidebar.github.refresh.error.copy.de088015e8',
"Couldn't refresh. GitHub is rate-limiting requests. Showing the last known status."
)
```

### auto.components.settings.Settings.21f09426ea
EN: "Optional. Orca works with your existing provider logins; add accounts only if you want Orca to help switch between them."
VI: "Không bắt buộc. Orca dùng được với các tài khoản nhà cung cấp đã đăng nhập sẵn; chỉ thêm tài khoản nếu muốn Orca hỗ trợ chuyển đổi giữa chúng."
mã (src/renderer/src/components/settings/page/settings-capability-section-renderers.tsx:115):
```
hideHeader={model.settingsHostScope.available}
title={t('auto.components.settings.Settings.4198aae333', 'AI provider accounts')}
description={t(
'auto.components.settings.Settings.21f09426ea',
'Optional. Orca works with your existing provider logins; add accounts only if you want Orca to help switch between them.'
)}
```

### auto.components.settings.MachineNameField.label
EN: "Machine name"
VI: "Tên máy"
mã (src/renderer/src/components/machine-identity/MachineNameField.tsx:36):
```
return (
<div className={cn('space-y-2', className)}>
<label htmlFor={id} className="text-xs font-medium text-foreground">
{t('auto.components.settings.MachineNameField.label', 'Machine name')}
</label>
<DebouncedSettingsTextInput
```

### auto.components.skills.skillFreshnessAutoUpdate.strandedTitle
EN: "Orca couldn't back up your edits to {{value0}}"
VI: "Orca không thể sao lưu các chỉnh sửa của bạn vào {{value0}}"
mã (src/renderer/src/components/skills/freshness/skill-freshness-auto-update.ts:75):
```
if (keptPath) {
warnAboutEdits(
translate(
'auto.components.skills.skillFreshnessAutoUpdate.strandedTitle',
"Orca couldn't back up your edits to {{value0}}",
{ value0: skill.name }
```

### auto.components.settings.appearance.search.ba1f9d39a6
EN: "Antigravity usage"
VI: "Mức dùng Antigravity"
mã (src/renderer/src/components/settings/appearance/appearance-status-bar-antigravity-toggle-search.ts:14):
```
} {
return {
id: 'antigravity',
title: translate('auto.components.settings.appearance.search.ba1f9d39a6', 'Antigravity usage'),
description: translate(
'auto.components.settings.appearance.search.antigravityUsageDescription',
```

### auto.lib.launch.work.item.direct.67e103dd60
EN: "Workspace created but could not be activated."
VI: "Đã tạo workspace nhưng không thể kích hoạt."
mã (src/renderer/src/lib/workspace/creation/work-item/launch-work-item-direct-messages.ts:39):
```
export const workspaceActivationErrorMessage = (): string =>
translate(
'auto.lib.launch.work.item.direct.67e103dd60',
'Workspace created but could not be activated.'
)
```

### components.settings.agents.deleteHistoryWithWorkspace.turnOn
EN: "Turn on"
VI: "Bật"
mã (src/renderer/src/components/settings/agents/behavior/DeleteAgentHistoryWithWorkspaceSetting.tsx:294):
```
void update(true)
}}
>
{t('components.settings.agents.deleteHistoryWithWorkspace.turnOn', 'Turn on')}
</Button>
</DialogFooter>
```

### auto.components.mobile.DesktopPairingNotificationToast.tailnetBadge
EN: "Tailnet"
VI: "Tailnet"
mã (src/renderer/src/components/mobile/pairing/DesktopPairingNotificationToast.tsx:144):
```
: notification.source === 'relay'
? t('auto.components.mobile.DesktopPairingNotificationToast.relayBadge', 'Relay')
: notification.source === 'tailnet'
? t('auto.components.mobile.DesktopPairingNotificationToast.tailnetBadge', 'Tailnet')
: null
```

### settings.agents.approveForMe
EN: "approve for me"
VI: "duyệt giúp tôi"
mã (src/renderer/src/components/settings/agents/agents-search.ts:78):
```
{ key: 'auto.components.settings.agents.search.manual', fallback: 'manual' },
{ key: 'settings.agents.permissionEachOwn', fallback: "Each agent's own settings" },
{ key: 'components.native-chat.composer.permissionFullAccess', fallback: 'Full access' },
{ key: 'settings.agents.approveForMe', fallback: 'approve for me' },
{
key: 'auto.components.settings.agents.search.e2b7c0dcd7',
```

### sourceControl.createReviewFailure.baseNotOnRemote
EN: "the base branch hasn't been pushed to the remote. Choose a pushed base or push it first."
VI: "nhánh gốc chưa được push lên remote. Chọn một nhánh gốc đã push hoặc push nhánh đó trước."
mã (src/renderer/src/components/right-sidebar/hosted-review/provider-actions/hosted-review-create-failure-copy.ts:110):
```
{ base }
)
: t(
'sourceControl.createReviewFailure.baseNotOnRemote',
"the base branch hasn't been pushed to the remote. Choose a pushed base or push it first."
)
```

### codeHost.errors.github.rerunRejected
EN: "Could not rerun checks — {{detail}}"
VI: "Không thể chạy lại check — {{detail}}"
mã (src/renderer/src/lib/source-control/remote/code-host-error-copy.ts:110):
```
'github.rerunRejected': (detail) =>
detail === null
? null
: translate('codeHost.errors.github.rerunRejected', EN['github.rerunRejected'], { detail }),
'github.rerunFailed': (detail) =>
detail === null
```

### auto.components.settings.TasksPane.7c5d7fdc20
EN: "GitLab"
VI: "GitLab"
mã (src/renderer/src/components/settings/tasks/TasksPane.tsx:62):
```
},
gitlab: {
get label() {
return translate('auto.components.settings.TasksPane.7c5d7fdc20', 'GitLab')
},
get description() {
```

### auto.components.TaskPage.loadGitHubWorkFailed
EN: "Failed to load GitHub work."
VI: "Không thể tải công việc GitHub."
mã (src/renderer/src/components/task-page/github/refresh/task-page-github-landing-refresh-run.tsx:395):
```
err instanceof Error
? err.message
: translate(
'auto.components.TaskPage.loadGitHubWorkFailed',
'Failed to load GitHub work.'
)
```

### workspace.reviewStatus.checksPassing
EN: "{{review}} checks: Passing"
VI: "Kiểm tra {{review}}: Đạt"
mã (src/renderer/src/components/sidebar/workspace-card/review/worktree-review-presentation.tsx:43):
```
return t('workspace.reviewStatus.checksPending', '{{review}} checks: Pending', values)
}
if (outcome === 'success') {
return t('workspace.reviewStatus.checksPassing', '{{review}} checks: Passing', values)
}
return t('workspace.reviewStatus.open', '{{review}}: Open', values)
```

### auto.components.artifacts.ArtifactsPage.loadMoreFailed
EN: "Could not load more artifacts."
VI: "Không thể tải thêm artifact."
mã (src/renderer/src/components/artifacts/useArtifactPagination.ts:177):
```
console.error('Failed to load more artifacts:', loadError)
setError(
translate(
'auto.components.artifacts.ArtifactsPage.loadMoreFailed',
'Could not load more artifacts.'
)
```

### auto.components.repo.ProjectPeek.uploadTooLarge
EN: "Over 256 KB"
VI: "Vượt quá 256 KB"
mã (src/renderer/src/components/repo/project-peek/ProjectImageSourceList.tsx:165):
```
}
}
const tooLargeMessage = t('auto.components.repo.ProjectPeek.uploadTooLarge', 'Over 256 KB')
const fieldError =
status === 'notFound'
```

### auto.components.right.sidebar.source.control.commit.completeMergeFailed
EN: "Complete merge failed"
VI: "Không thể hoàn tất merge"
mã (src/renderer/src/components/right-sidebar/source-control/commit/use-commit-action.ts:193):
```
// The commit area and its inline error stay hidden while the merge is paused.
toast.error(
translate(
'auto.components.right.sidebar.source.control.commit.completeMergeFailed',
'Complete merge failed'
),
```

### auto.components.settings.PluginConsentDialog.capability.automationRead
EN: "Read your automations: their names, prompts, agents, projects, workspaces and schedules"
VI: "Đọc các tự động hóa của bạn: tên, prompt, agent, dự án, workspace và lịch chạy"
mã (src/renderer/src/components/plugins/presentation/plugin-capability-presentation.ts:85):
```
)
case 'automation:read':
return t(
'auto.components.settings.PluginConsentDialog.capability.automationRead',
PLUGIN_CAPABILITY_DESCRIPTIONS['automation:read']
)
```

### bots.webhooks.errors.unavailable
EN: "Webhooks aren’t available right now."
VI: "Webhook hiện không khả dụng."
mã (src/renderer/src/components/bots/webhooks/webhook-copy.ts:169):
```
// Signed out, the cloud that takes the calls can't be reached; that is the reason, not support.
return readOrcaCloudSignedOut(getRuntimeTargetHostId(target))
? translate('bots.webhooks.errors.signedOut', 'Paused while signed out of Orca.')
: translate('bots.webhooks.errors.unavailable', 'Webhooks aren’t available right now.')
case 'host_offline':
case 'host_needs_update':
```

### auto.components.ManagedSignInGate.signOut
EN: "Sign out"
VI: "Đăng xuất"
mã (src/renderer/src/components/orca-profiles/ManagedSignInGate.tsx:259):
```
disabled={signingOut}
onClick={handleSignOut}
>
{t('auto.components.ManagedSignInGate.signOut', 'Sign out')}
</Button>
</>
```

### auto.lib.rateLimits.errors.kimiUsageFailedHttp
EN: "Kimi usage request failed (HTTP {{status}})"
VI: "Yêu cầu mức dùng Kimi thất bại (HTTP {{status}})"
mã (src/shared/agent-usage/status-copy/rate-limit-user-facing-error-catalog-a.ts:122):
```
},
{
test: /^Kimi usage request failed \(HTTP (\d+)\)$/i,
key: 'auto.lib.rateLimits.errors.kimiUsageFailedHttp',
fallback: 'Kimi usage request failed (HTTP {{status}})',
vars: (m) => ({ status: m[1] ?? '' })
```

### auto.components.status.bar.WorkspaceSpaceCompactPanel.f4d2651498
EN: "Scanned"
VI: "Đã quét"
mã (src/renderer/src/components/status-bar/workspace-storage/WorkspaceSpaceCompactPanel.tsx:123):
```
{analysis ? (
<dl className="grid grid-cols-[auto_auto] gap-x-3 tabular-nums">
<dt className="opacity-70">
{t('auto.components.status.bar.WorkspaceSpaceCompactPanel.f4d2651498', 'Scanned')}
</dt>
<dd>{formatBytes(analysis.totalSizeBytes)}</dd>
```

### auto.components.settings.pluginContributions.languageCoverage
EN: "Interface language · {{value0}}% translated"
VI: "Ngôn ngữ giao diện · đã dịch {{value0}}%"
mã (src/renderer/src/components/plugins/presentation/plugin-contributions.ts:189):
```
}
return {
detail: t(
'auto.components.settings.pluginContributions.languageCoverage',
'Interface language · {{value0}}% translated',
{ value0: coverage }
```

### components.tab.bar.bulkClose.confirm
EN: "Close tabs"
VI: "Đóng tab"
mã (src/renderer/src/components/terminal/tab-lifecycle/use-bulk-tab-close-confirmation.ts:30):
```
return confirm({
title: titles[scope],
description: translate('components.tab.bar.bulkClose.description', COPY.description),
confirmLabel: translate('components.tab.bar.bulkClose.confirm', COPY.confirm),
confirmVariant: 'destructive'
})
```

### sidebar.agentSummary.allInState.interrupted_one
EN: "{{count}} agent interrupted"
VI: "{{count}} agent bị gián đoạn"
mã (src/renderer/src/components/sidebar/workspace-card/activity/worktree-card-agent-summary.ts:140):
```
defaultValue_one: '{{count}} agent blocked'
})
case 'interrupted':
return t('sidebar.agentSummary.allInState.interrupted', 'All {{count}} agents interrupted', {
count,
defaultValue_one: '{{count}} agent interrupted'
```

### auto.components.right.sidebar.AiVaultPanel.agentSessionQueued
EN: "{{value0}} session queued"
VI: "Đã xếp hàng phiên {{value0}}"
mã (src/renderer/src/components/right-sidebar/ai-vault/session-actions/ai-vault-session-launch-feedback.ts:15):
```
export function notifyAiVaultSessionQueued(agent: AiVaultAgent): void {
toast.success(
translate(
'auto.components.right.sidebar.AiVaultPanel.agentSessionQueued',
'{{value0}} session queued',
{ value0: agentLabel(agent) }
```

### terminal.codexSharedServerBanner.alsoStop
EN: "Also stop the running server (closes all Codex sessions using it, including outside Orca)"
VI: "Dừng luôn server đang chạy (đóng mọi phiên Codex đang dùng server đó, kể cả bên ngoài Orca)"
mã (src/renderer/src/components/terminal-pane/provider-notices/codex-server-isolation/CodexSharedServerFixDialog.tsx:210):
```
/>
<Label htmlFor={checkboxId} variant="dialog">
{t(
'terminal.codexSharedServerBanner.alsoStop',
'Also stop the running server (closes all Codex sessions using it, including outside Orca)'
)}
```

### settings.general.diffEncodingKeywordGb18030
EN: "GB18030"
VI: "GB18030"
mã (src/renderer/src/components/settings/editor/DiffFileEncodingSettings.tsx:35):
```
...translateSearchKeyword('settings.general.diffEncodingKeywordEncoding', 'encoding'),
...translateSearchKeyword('settings.general.diffEncodingKeywordCharset', 'charset'),
...translateSearchKeyword('settings.general.diffEncodingKeywordGbk', 'GBK'),
...translateSearchKeyword('settings.general.diffEncodingKeywordGb18030', 'GB18030')
]
return {
```

### projectViews.error.projectOrViewNotFound
EN: "Project or view not found."
VI: "Không tìm thấy dự án hoặc chế độ xem."
mã (src/renderer/src/components/github-project/auth-errors/project-view-error-copy.ts:20):
```
const detail = error.detail ?? ''
switch (error.reason) {
case 'project_or_view_not_found':
return t('projectViews.error.projectOrViewNotFound', 'Project or view not found.')
case 'project_not_found':
return t('projectViews.error.projectNotFound', 'Project not found.')
```

### auto.components.sidebar.AddRepoHostSelector.addRemoteHost
EN: "Add remote host"
VI: "Thêm máy chủ từ xa"
mã (src/renderer/src/components/sidebar/project-admission/host-selection/AddRepoHostSelector.tsx:159):
```
<Plus className="size-3.5 shrink-0" />
<span className="min-w-0 flex-1 truncate">
{t(
'auto.components.sidebar.AddRepoHostSelector.addRemoteHost',
'Add remote host'
)}
```

### auto.components.sidebar.SidebarFilter.139877b384
EN: "Select all"
VI: "Chọn tất cả"
mã (src/renderer/src/components/sidebar/worktree-list/controls/SidebarFilter.tsx:268):
```
className="rounded-full px-2 py-0.5 text-[11px] text-muted-foreground hover:bg-muted hover:text-foreground focus-visible:outline-none focus-visible:ring-1 focus-visible:r
disabled={allSelected}
>
{t('auto.components.sidebar.SidebarFilter.139877b384', 'Select all')}
</button>
<button
```

### taskProviders.errors.jira.updateFailed
EN: "Failed to update issue."
VI: "Không thể cập nhật issue."
mã (src/renderer/src/lib/work-items/task-provider-error-copy.ts:57):
```
'jira.createFailed': () =>
translate('taskProviders.errors.jira.createFailed', 'Failed to create issue.'),
'jira.updateFailed': () =>
translate('taskProviders.errors.jira.updateFailed', 'Failed to update issue.'),
'jira.commentFailed': () =>
translate('taskProviders.errors.jira.commentFailed', 'Failed to add comment.'),
```

### accounts.antigravity.switchSessions.reasonNewConversation
EN: "Starts a new conversation"
VI: "Bắt đầu cuộc trò chuyện mới"
mã (src/renderer/src/lib/provider-accounts/account-switch-copy.ts:174):
```
reasonLabel: (reason) =>
reason === 'new-conversation'
? t(
'accounts.antigravity.switchSessions.reasonNewConversation',
'Starts a new conversation'
)
```

### auto.components.settings.AccountsPane.usageTracking
EN: "Configure MiniMax usage tracking for your account."
VI: "Cấu hình theo dõi mức dùng MiniMax cho tài khoản của bạn."
mã (src/renderer/src/components/settings/accounts/usage/MiniMaxAccountsSection.tsx:67):
```
</span>
}
description={t(
'auto.components.settings.AccountsPane.usageTracking',
'Configure MiniMax usage tracking for your account.'
)}
```

### auto.components.editor.EditorViewToggle.167f45888c
EN: "Uncommitted changes"
VI: "Thay đổi chưa commit"
mã (src/renderer/src/components/editor/view-mode/EditorViewToggle.tsx:59):
```
icon: GitCompareArrows,
// Disambiguate uncommitted HEAD changes from the sidebar’s branch-base diff.
get title() {
return translate('auto.components.editor.EditorViewToggle.167f45888c', 'Uncommitted changes')
}
}
```

### components.native-chat.slashCommandDescriptions.compactContext
EN: "Compact conversation context"
VI: "Thu gọn ngữ cảnh cuộc trò chuyện"
mã (src/renderer/src/components/native-chat/composer/pickers/native-chat-slash-command-descriptions.ts:36):
```
),
'Compact conversation context': () =>
translate(
'components.native-chat.slashCommandDescriptions.compactContext',
'Compact conversation context'
)
```

### auto.components.terminal.pane.pasteErrors.payloadTooLarge
EN: "Paste failed: clipboard text is too large for a safe terminal paste."
VI: "Không thể dán: văn bản trong bộ nhớ tạm quá lớn để dán an toàn vào terminal."
mã (src/renderer/src/components/terminal-pane/input/paste/terminal-paste-errors.ts:19):
```
): string {
if (reason === 'payload-too-large') {
return translate(
'auto.components.terminal.pane.pasteErrors.payloadTooLarge',
'Paste failed: clipboard text is too large for a safe terminal paste.'
)
```

### auto.components.settings.serverList.makeLocalDefault
EN: "Open new projects on this computer"
VI: "Mở dự án mới trên máy này"
mã (src/renderer/src/components/settings/runtime-environments/server-rows/runtime-server-row-menu.tsx:100):
```
<DropdownMenuItem disabled={isBusy} onSelect={onMakeLocalDefault}>
<Monitor />
{t(
'auto.components.settings.serverList.makeLocalDefault',
'Open new projects on this computer'
)}
```

### auto.components.settings.terminal.windows.search.d414022016
EN: "pwsh"
VI: "pwsh"
mã (src/renderer/src/components/settings/terminal/platform/terminal-windows-search.ts:84):
```
export const getTerminalWindowsShellSearchEntry = createLocalizedCatalog(() => {
const [shell] = getWindowsShellEntry()
const pwsh = translateSearchKeyword(
'auto.components.settings.terminal.windows.search.d414022016',
'pwsh',
{ aliases: ['powershell (pwsh)', 'powershell 7+'] }
```

### bots.tools.input.rowInvalid
EN: "Enter a valid name and value for every row, or remove the row."
VI: "Nhập tên và giá trị hợp lệ cho mọi hàng, hoặc xóa hàng đó."
mã (src/shared/bot-tools.ts:143):
```
)
) {
return t(
'bots.tools.input.rowInvalid',
'Enter a valid name and value for every row, or remove the row.'
)
```

### bots.automations.on.githubPrMerged
EN: "When a pull request merges"
VI: "Khi một pull request được merge"
mã (src/renderer/src/components/bots/bot-automation-when.ts:48):
```
case 'pr_pushed':
return translate('bots.automations.on.githubPrPushed', 'On a push to a pull request')
case 'pr_merged':
return translate('bots.automations.on.githubPrMerged', 'When a pull request merges')
case 'comment':
return translate('bots.automations.on.githubComment', 'On a GitHub comment')
```

### tabBar.createRow.turnOn
EN: "Turned off. Show it to turn it back on."
VI: "Đã tắt. Hiện mục này để bật lại."
mã (src/renderer/src/components/tab-bar/create-menu/TabBarCreateRowCustomizer.tsx:355):
```
className="flex h-5 min-w-5 items-center justify-center text-muted-foreground"
title={
item.enable
? t('tabBar.createRow.turnOn', 'Turned off. Show it to turn it back on.')
: item.locked
? t('tabBar.createRow.locked', 'Always shown')
```

### auto.components.feature.wall.agents.orchestration.UsageAccountsCard.c7b90c140b
EN: "Codex account added."
VI: "Đã thêm tài khoản Codex."
mã (src/renderer/src/components/feature-wall/agents-orchestration/UsageAccountsCard.tsx:211):
```
if (mountedRef.current) {
toast.success(
t(
'auto.components.feature.wall.agents.orchestration.UsageAccountsCard.c7b90c140b',
'Codex account added.'
)
```

### keybindings.group.aab2837fa5
EN: "Quick commands"
VI: "Lệnh nhanh"
mã (src/renderer/src/components/settings/shortcuts/keybinding-title-copy.ts:180):
```
Global: () => translate('keybindings.group.global', 'Global'),
Tabs: () => translate('keybindings.group.tabs', 'Tabs'),
'Tab Navigation': () => translate('keybindings.group.45347db2a3', 'Tab navigation'),
'Quick Commands': () => translate('keybindings.group.aab2837fa5', 'Quick commands'),
Browser: () => translate('keybindings.group.browser', 'Browser'),
Editors: () => translate('keybindings.group.editors', 'Editors'),
```

### auto.lib.composerCreateHandoff.reopen
EN: "Reopen"
VI: "Mở lại"
mã (src/renderer/src/components/new-workspace/composer/NewWorkspaceComposerModal.tsx:264):
```
}
toast.error(getWorkspaceCreateErrorToastMessage(formatWorkspaceCreateError(error)), {
action: {
label: translate('auto.lib.composerCreateHandoff.reopen', 'Reopen'),
onClick: () => {
if (!isSubmissionCancelled() && useAppStore.getState().activeModal === 'none') {
```

### auto.App.7cbfbf622f
EN: "Retry the floating workspace or close and reopen it."
VI: "Thử lại workspace nổi hoặc đóng rồi mở lại."
mã (src/renderer/src/app-shell/AppRootSurfaces.tsx:125):
```
resetKey={floatingWorkspace.open}
title={t('auto.App.1b3024bcd6', 'The floating workspace hit an error.')}
description={t(
'auto.App.7cbfbf622f',
'Retry the floating workspace or close and reopen it.'
)}
```

### auto.components.settings.usageCredentialHost.cookieNeedsDesktop
EN: "{{host}} has no Orca desktop app to send a session cookie from. Save an API key instead."
VI: "{{host}} không có ứng dụng Orca cho máy tính để gửi cookie phiên. Lưu API key thay thế."
mã (src/renderer/src/components/settings/accounts/usage/accounts-pane-minimax-credentials.tsx:236):
```
{editable && !sessionCookieSupported ? (
<p className="text-xs text-muted-foreground">
{t(
'auto.components.settings.usageCredentialHost.cookieNeedsDesktop',
'{{host}} has no Orca desktop app to send a session cookie from. Save an API key instead.',
{ host: host.label ?? '' }
```

### auto.components.github.github.rate.limit.display.5509443543
EN: "Loading GitHub API budget…"
VI: "Đang tải hạn mức API GitHub…"
mã (src/renderer/src/components/github/github-rate-limit-display.tsx:245):
```
) : (
<div className="text-xs text-muted-foreground">
{t(
'auto.components.github.github.rate.limit.display.5509443543',
'Loading GitHub API budget…'
)}
```

### components.native-chat.workerDock.queuedQuestions
EN: "Queued worker questions"
VI: "Câu hỏi của worker đang xếp hàng"
mã (src/renderer/src/components/native-chat/worker-approvals/NativeChatWorkerApprovals.tsx:273):
```
<div
role="region"
aria-label={t(
'components.native-chat.workerDock.queuedQuestions',
'Queued worker questions'
)}
```

### auto.components.settings.voice.pane.search.e360027a65
EN: "microphone"
VI: "micrô"
mã (src/renderer/src/components/settings/voice/voice-pane-search.ts:54):
```
),
...translateSearchKeyword('auto.components.settings.voice.pane.search.3d8b853963', 'speech'),
...translateSearchKeyword(
'auto.components.settings.voice.pane.search.e360027a65',
'microphone'
),
```

### browser.cookieRefresh.toast.keptChanged_other
EN: "Kept {{count}} sites that changed in Orca: {{sites}}"
VI: "Đã giữ {{count}} trang web có thay đổi trong Orca: {{sites}}"
mã (src/renderer/src/lib/browser/cookies/browser-cookie-refresh-toast.ts:75):
```
const keptNote =
keptChangedSites.length > 0
? translate(
'browser.cookieRefresh.toast.keptChanged',
'Kept {{count}} sites that changed in Orca: {{sites}}',
{
```

### auto.components.settings.BaseRefPicker.086ce7f369
EN: "Following primary branch ({{value0}})"
VI: "Theo nhánh chính ({{value0}})"
mã (src/renderer/src/components/source-control/BaseRefPicker.tsx:163):
```
? t('auto.components.settings.BaseRefPicker.2f3cda96f5', 'Pinned for this repo')
: defaultBaseRef
? t(
'auto.components.settings.BaseRefPicker.086ce7f369',
'Following primary branch ({{value0}})',
{ value0: branchRefLabel(defaultBaseRef) }
```

### auto.components.settings.HiddenExperimentalGroup.b09f24a51d
EN: "Terminal render diagnostics"
VI: "Chẩn đoán hiển thị terminal"
mã (src/renderer/src/components/settings/advanced/HiddenExperimentalGroup.tsx:38):
```
<div className="min-w-0 shrink space-y-0.5">
<Label>
{t(
'auto.components.settings.HiddenExperimentalGroup.b09f24a51d',
'Terminal render diagnostics'
)}
```

### auto.components.terminal.quick.commands.TerminalQuickCommandDialogFooter.8dff838dea
EN: "Save ({{value0}})"
VI: "Lưu ({{value0}})"
mã (src/renderer/src/components/terminal-quick-commands/TerminalQuickCommandDialogFooter.tsx:34):
```
onClick={onSave}
disabled={!canSave}
title={t(
'auto.components.terminal.quick.commands.TerminalQuickCommandDialogFooter.8dff838dea',
'Save ({{value0}})',
{ value0: submitShortcutLabel }
```

### components.settings.voice.micTest.testAgain
EN: "Test again"
VI: "Thử lại"
mã (src/renderer/src/components/settings/voice/VoiceMicrophoneTestPanel.tsx:123):
```
{t('components.settings.voice.micTest.playAgain', 'Play again')}
</Button>
<Button variant="outline" size="xs" onClick={onTestAgain}>
{t('components.settings.voice.micTest.testAgain', 'Test again')}
</Button>
</span>
```

### auto.components.settings.nodeDistMirrorDialog.refusal.invalid
EN: "Enter a valid mirror URL."
VI: "Nhập URL mirror hợp lệ."
mã (src/renderer/src/ssh/ssh-host-node-download-copy.ts:97):
```
)
case 'invalid':
return translate(
'auto.components.settings.nodeDistMirrorDialog.refusal.invalid',
'Enter a valid mirror URL.'
)
```

### components.native-chat.composer.viewAttachment
EN: "View image"
VI: "Xem ảnh"
mã (src/renderer/src/components/native-chat/attachments/chips/NativeChatImageAttachmentPreview.tsx:265):
```
number,
isPending
? pendingLabel
: `${t('components.native-chat.composer.viewAttachment', 'View image')}: ${label}`,
t
)}
```

### bots.composio.noneConnected
EN: "{{bot}} has no apps connected yet."
VI: "{{bot}} chưa kết nối ứng dụng nào."
mã (src/renderer/src/components/bots/composio/ComposioCatalog.tsx:387):
```
) : null}
{filter === 'connected' && signedIn.length === 0 ? (
<p className="py-2 text-xs text-muted-foreground">
{t('bots.composio.noneConnected', '{{bot}} has no apps connected yet.', {
bot: botName
})}
```

### bots.items.activity.madeNeedsYou
EN: "added this item as Needs you"
VI: "đã thêm mục này với trạng thái Cần bạn"
mã (src/renderer/src/components/bots/items/BotItemEventCard.tsx:206):
```
<>
{by}{' '}
{data.status === 'needs_you'
? t('bots.items.activity.madeNeedsYou', 'added this item as Needs you')
: t('bots.items.activity.made', 'added this item')}
</>
```

### auto.components.right.sidebar.SourceControl.pushRecovery.054ead86b1
EN: "Fix Push Failure With AI"
VI: "Sửa lỗi push bằng AI"
mã (src/renderer/src/components/right-sidebar/source-control/commit/recovery-notice.tsx:121):
```
'Push failure context unavailable'
),
launchDialogTitle: t(
'auto.components.right.sidebar.SourceControl.pushRecovery.054ead86b1',
'Fix Push Failure With AI'
),
```

### bots.errors.purposeTooLongForHost
EN: "Orca on {{host}} takes up to 200 characters for what it's for. Shorten it, or update Orca on {{host}}."
VI: "Orca trên {{host}} chỉ nhận tối đa 200 ký tự cho phần mô tả mục đích. Rút ngắn lại hoặc cập nhật Orca trên {{host}}."
mã (src/renderer/src/components/bots/bot-presentation.ts:101):
```
return error instanceof RuntimeRpcCallError &&
refusedForOlderHostPurposeLimit(error.code, error.message, purpose)
? translate(
'bots.errors.purposeTooLongForHost',
"Orca on {{host}} takes up to 200 characters for what it's for. Shorten it, or update Orca on {{host}}.",
{ host }
```

### sourceControl.multiRepo.excluded
EN: "Excluded"
VI: "Đã loại trừ"
mã (src/renderer/src/components/right-sidebar/source-control/panel/TaskFolderRepoCard.tsx:144):
```
{showIncludeToggle && !included ? (
<span className="shrink-0 text-2xs text-muted-foreground">
{t('sourceControl.multiRepo.excluded', 'Excluded')}
</span>
) : null}
```

### auto.components.editor.LargeDiffFallback.20857938dd
EN: "Modified lines"
VI: "Số dòng đã sửa"
mã (src/renderer/src/components/editor/diff/large-files/LargeDiffFallback.tsx:73):
```
{formatLineCount(renderLimit, 'original', t, intlLocale)}
</div>
<div>
{t('auto.components.editor.LargeDiffFallback.20857938dd', 'Modified lines')}:{' '}
{formatLineCount(renderLimit, 'modified', t, intlLocale)}
</div>
```

### auto.components.artifacts.ArtifactsPage.deleteManyDescription_one
EN: "{{count}} artifact will no longer be available at its public link."
VI: "{{count}} artifact sẽ không còn truy cập được qua liên kết công khai."
mã (src/renderer/src/components/artifacts/use-artifact-deletion.ts:139):
```
title: t('common.delete', 'Delete'),
description: bulk
? t(
'auto.components.artifacts.ArtifactsPage.deleteManyDescription',
'{{count}} artifacts will no longer be available at their public links.',
{
```

### auto.components.settings.agent-awake-copy.modeDescriptionMac
EN: "Choose On, Agent, or Off. Agent mode prevents idle sleep while agents work, so long runs finish with the lid open. Closing the lid still puts this Mac to sleep."
VI: "Chọn Bật, Agent hoặc Tắt. Chế độ Agent ngăn máy ngủ khi rảnh trong lúc agent làm việc, nên các lượt chạy dài sẽ hoàn tất khi mở nắp máy. Gập nắp vẫn khiến máy Mac này ngủ."
mã (src/renderer/src/components/settings/agents/behavior/agent-awake-copy.ts:10):
```
const AGENT_AWAKE_DESCRIPTION_WINDOWS_KEY =
'auto.components.settings.agent-awake-copy.modeDescriptionWindows'
const AGENT_AWAKE_DESCRIPTION_MAC_KEY =
'auto.components.settings.agent-awake-copy.modeDescriptionMac'
const AGENT_AWAKE_DESCRIPTION_DEFAULT_KEY =
'auto.components.settings.agent-awake-copy.modeDescriptionDefault'
```

### auto.components.skills.install.agentNotInstalled
EN: "Not installed"
VI: "Chưa cài đặt"
mã (src/renderer/src/components/skills/installation/SkillInstallAgentPicker.tsx:229):
```
disabled={busy}
note={
installed !== null && !installed.has(provider.id)
? t('auto.components.skills.install.agentNotInstalled', 'Not installed')
: null
}
```

### auto.components.settings.ephemeralVms.search.description
EN: "Learn how repo-owned recipes give each workspace its own on-demand, disposable environment."
VI: "Tìm hiểu cách recipe do repo quản lý cung cấp cho mỗi workspace một môi trường riêng, tạo theo nhu cầu và dùng xong bỏ."
mã (src/renderer/src/components/settings/virtual-machines/recipes/ephemeral-vms-search.ts:9):
```
export const getEphemeralVmsSearchEntry = createLocalizedCatalog((): SettingsSearchEntry => ({
title: translate('auto.components.settings.ephemeralVms.search.cloudVmTitle', 'Cloud VM'),
description: translate(
'auto.components.settings.ephemeralVms.search.description',
'Learn how repo-owned recipes give each workspace its own on-demand, disposable environment.'
),
```

### auto.components.mobile.MobileHero.pairThisMac
EN: "Pair this Mac."
VI: "Ghép nối máy Mac này."
mã (src/renderer/src/components/mobile/MobileHeroPairingStep.tsx:23):
```
function pairDeviceHeading(t: Translate = translate): string {
const ua = navigator.userAgent
if (ua.includes('Mac')) {
return t('auto.components.mobile.MobileHero.pairThisMac', 'Pair this Mac.')
}
if (ua.includes('Windows')) {
```

### browser.clientHosted.download.completed
EN: "Downloaded {{filename}}"
VI: "Đã tải xuống {{filename}}"
mã (src/renderer/src/components/browser-pane/navigate/browser-client-hosted-download-notices.ts:110):
```
toast.success(
event.remoteDestination
? formatBrowserRemoteDownloadMessage(event.remoteDestination)
: translate('browser.clientHosted.download.completed', 'Downloaded {{filename}}', {
filename
}),
```

### auto.App.bbb7f90669
EN: "Minimize"
VI: "Thu nhỏ"
mã (src/renderer/src/app-shell/chrome/WindowControls.tsx:25):
```
<>
<button
className="window-controls-btn"
aria-label={t('auto.App.bbb7f90669', 'Minimize')}
onClick={() => window.api.ui.minimize()}
>
```

### auto.components.browserPane.httpAuth.password
EN: "Password"
VI: "Mật khẩu"
mã (src/renderer/src/components/browser-pane/page-prompts/browser-http-auth-prompt.ts:47):
```
},
{
id: 'password',
label: translate('auto.components.browserPane.httpAuth.password', 'Password'),
type: 'password',
autoComplete: 'current-password'
```

### components.settings.voice.input.missing
EN: "{{microphone}} isn’t connected. Using the system default until it’s back."
VI: "{{microphone}} chưa được kết nối. Đang dùng mặc định của hệ thống cho đến khi kết nối lại."
mã (src/renderer/src/components/settings/voice/VoiceMicrophoneSetting.tsx:218):
```
>
{microphoneMissing
? t(
'components.settings.voice.input.missing',
'{{microphone}} isn’t connected. Using the system default until it’s back.',
{
```

### accounts.claude.switchSessions.session
EN: "Claude session"
VI: "Phiên Claude"
mã (src/renderer/src/lib/provider-accounts/account-switch-copy.ts:50):
```
{ count, next, defaultValue_one: "{{count}} Claude session wasn't moved to {{next}}." }
),
listLabel: t('accounts.claude.switchSessions.listLabel', 'Claude sessions to restart'),
session: t('accounts.claude.switchSessions.session', 'Claude session'),
reasonLabel: (reason) => {
switch (reason) {
```

### auto.components.status.bar.WorkspaceSpaceManagerPanel.09960d86bd
EN: "Scanned"
VI: "Đã quét"
mã (src/renderer/src/components/status-bar/workspace-storage/overview/workspace-space-manager-overview.tsx:68):
```
<div className="flex min-w-0 items-center rounded-lg border border-border/65 bg-background/35">
<div className="grid min-w-0 flex-1 grid-cols-4 divide-x divide-border/60">
<Metric
label={t('auto.components.status.bar.WorkspaceSpaceManagerPanel.09960d86bd', 'Scanned')}
value={analysis ? formatBytes(analysis.totalSizeBytes) : '—'}
/>
```

### startupFailure.finishFailed
EN: "Orca could not finish starting: {{detail}}"
VI: "Orca không thể hoàn tất khởi động: {{detail}}"
mã (src/main/index.ts:315):
```
message:
formatProfileStateStartupFailure(error, translateMain) ??
translateMain(
'startupFailure.finishFailed',
'Orca could not finish starting: {{detail}}',
{ detail }
```

### auto.lib.updateCheckClickOptions.releaseHint
EN: "{{rcKey}}+click checks the latest RC; {{perfKey}}+click checks the latest perf build."
VI: "{{rcKey}}+nhấp để kiểm tra bản RC mới nhất; {{perfKey}}+nhấp để kiểm tra bản perf mới nhất."
mã (src/renderer/src/app-shell/updates/update-check-click-options.ts:13):
```
export function getUpdateCheckHint(isMac = isMacShortcutPlatform()): string {
const releaseHints = translate(
'auto.lib.updateCheckClickOptions.releaseHint',
'{{rcKey}}+click checks the latest RC; {{perfKey}}+click checks the latest perf build.',
{ rcKey: '⇧', perfKey: isMac ? '⌘' : 'Ctrl' }
```

### settings.chat.permissionsAgentList
EN: "Permissions for new chats, by agent"
VI: "Quyền cho cuộc trò chuyện mới, theo agent"
mã (src/renderer/src/components/settings/chat/ChatPermissionSetting.tsx:73):
```
// Why: one row per agent; past five they scroll under the header row.
<SettingsGroupScrollRows
rowCount={agents.length}
label={t('settings.chat.permissionsAgentList', 'Permissions for new chats, by agent')}
>
{agents.map((agent) => {
```

### settings.sourceControl.actionLabel.resolveComments
EN: "Review comment resolution"
VI: "Xử lý bình luận review"
mã (src/renderer/src/components/settings/source-control/source-control-action-recipe-options.ts:42):
```
case 'resolveConflicts':
return t('settings.sourceControl.actionLabel.resolveConflicts', 'Conflict resolution')
case 'resolveComments':
return t('settings.sourceControl.actionLabel.resolveComments', 'Review comment resolution')
}
}
```

### auto.components.settings.NotificationsPane.05f5c5ab50
EN: "Agent needs input"
VI: "Agent cần phản hồi"
mã (src/renderer/src/components/settings/notifications/NotificationsPane.tsx:158):
```
<NotificationSettingToggle
icon={<MessageCircleQuestion className="size-4" />}
label={t('auto.components.settings.NotificationsPane.05f5c5ab50', 'Agent needs input')}
description={t(
'auto.components.settings.NotificationsPane.e1b1724793',
```

### activityInbox.markUnread
EN: "Mark as unread"
VI: "Đánh dấu chưa đọc"
mã (src/renderer/src/components/activity/inbox/ActivityInboxRowControls.tsx:60):
```
label={
unread
? t('activityInbox.markRead', 'Mark as read')
: t('activityInbox.markUnread', 'Mark as unread')
}
onClick={() => handlers.toggleRead(entry)}
```

### auto.components.floating.terminal.FloatingTerminalIconContextMenu.763f5fa2c1
EN: "Move to Floating Button"
VI: "Chuyển sang nút nổi"
mã (src/renderer/src/components/floating-terminal/trigger/FloatingTerminalIconContextMenu.tsx:60):
```
return {
icon: <PanelTop className="size-3.5" />,
label: t(
'auto.components.floating.terminal.FloatingTerminalIconContextMenu.763f5fa2c1',
'Move to Floating Button'
),
```

### bots.import.replyPlaceholder
EN: "Paste its reply, if it wrote one"
VI: "Dán câu trả lời của bot, nếu có"
mã (src/renderer/src/components/bots/ImportBotExportFields.tsx:208):
```
value={value.reply}
onChange={(event) => onChange({ ...value, reply: event.target.value })}
aria-label={t('bots.import.replyLabel', 'Its reply')}
placeholder={t('bots.import.replyPlaceholder', 'Paste its reply, if it wrote one')}
/>
) : null}
```

### auto.components.editor.rich.markdown.slash.commands.fae45ef4d3
EN: "Insert a horizontal rule."
VI: "Chèn đường kẻ ngang."
mã (src/renderer/src/components/editor/rich-markdown/commands/rich-markdown-slash-command-catalog.tsx:187):
```
group: 'Basic blocks',
get description() {
return translate(
'auto.components.editor.rich.markdown.slash.commands.fae45ef4d3',
'Insert a horizontal rule.'
)
```

### auto.components.TaskPage.cfb56a7868
EN: "Search projects..."
VI: "Tìm kiếm dự án..."
mã (src/renderer/src/components/task-page/jira/creation/IssueDialog.tsx:163):
```
>
<CommandInput
ref={newJiraIssueProjectSearchInputRef}
placeholder={t('auto.components.TaskPage.cfb56a7868', 'Search projects...')}
value={newJiraIssueProjectQuery}
onValueChange={setNewJiraIssueProjectQuery}
```

### auto.components.settings.PluginDetailPage.pluginId
EN: "Plugin ID"
VI: "ID plugin"
mã (src/renderer/src/components/plugins/page/PluginDetailInfo.tsx:157):
```
/>
) : null}
<InfoRow
label={t('auto.components.settings.PluginDetailPage.pluginId', 'Plugin ID')}
value={entry.pluginKey}
mono
```

### agentLaunch.opencode.unsupportedLaunch
EN: "OpenCode cannot apply this model choice to this launch. Start a fresh local terminal with supported launch arguments, or omit the model choice."
VI: "OpenCode không thể áp dụng model đã chọn cho lần khởi chạy này. Mở một terminal cục bộ mới với tham số khởi chạy được hỗ trợ, hoặc bỏ chọn model."
mã (src/renderer/src/runtime/errors/ipc-error.ts:42):
```
case OPENCODE_MODEL_CONFIG_REFUSAL:
return t('agentLaunch.opencode.invalidConfig', OPENCODE_MODEL_CONFIG_REFUSAL)
case OPENCODE_MODEL_TRANSPORT_REFUSAL:
return t('agentLaunch.opencode.unsupportedLaunch', OPENCODE_MODEL_TRANSPORT_REFUSAL)
default: {
// Main's offline-bridge refusal is English text (the IPC contract); show the locale's copy.
```

### auto.components.new.workspace.smart.workspace.empty.hint.80e7791c93
EN: "No matching branches."
VI: "Không có nhánh nào khớp."
mã (src/renderer/src/components/new-workspace/source-search/smart-workspace-empty-hint.ts:23):
```
)
case 'branches':
return translate(
'auto.components.new.workspace.smart.workspace.empty.hint.80e7791c93',
'No matching branches.'
)
```

### worktree.delete.loss.unsavedFiles_other
EN: "{{count}} unsaved files"
VI: "{{count}} tệp chưa lưu"
mã (src/renderer/src/components/sidebar/workspace-actions/deletion/DeleteWorktreeChangesFileList.tsx:31):
```
t('worktree.delete.loss.uncountedChanges', 'Uncommitted changes')
const files =
unsavedFileCount > 0
? t('worktree.delete.loss.unsavedFiles', '{{count}} unsaved files', {
count: unsavedFileCount,
defaultValue_one: '{{count}} unsaved file'
```

### auto.components.settings.terminal.history.search.bash
EN: "bash"
VI: "bash"
mã (src/renderer/src/components/settings/terminal/terminal-shell-history-search.ts:59):
```
'HISTFILE'
),
...translateSearchKeyword('auto.components.settings.terminal.history.search.zsh', 'zsh'),
...translateSearchKeyword('auto.components.settings.terminal.history.search.bash', 'bash'),
...translateSearchKeyword('auto.components.settings.terminal.history.search.fish', 'fish')
]
```

### auto.components.browser.webauthn.account.description
EN: "Choose the account to use with this security key."
VI: "Chọn tài khoản dùng với khóa bảo mật này."
mã (src/renderer/src/components/browser-pane/page-prompts/browser-webauthn-account-dialog-surface.tsx:75):
```
</DialogTitle>
<DialogDescription>
{t(
'auto.components.browser.webauthn.account.description',
'Choose the account to use with this security key.'
)}
```

### agentCliUpdate.updateFailedFallback
EN: "Update failed."
VI: "Cập nhật thất bại."
mã (src/renderer/src/components/status-bar/updates/AgentCliUpdateList.tsx:257):
```
{expanded && run?.phase === 'failed' ? (
<div id={drawerId} className="ps-8 pe-2 pb-2">
<pre className="m-0 max-h-40 overflow-y-auto rounded-md bg-destructive/10 px-2 py-1.5 font-mono text-2xs leading-[1.4] whitespace-pre-wrap break-words text-destructive sc
{run.output.trim() || t('agentCliUpdate.updateFailedFallback', 'Update failed.')}
</pre>
</div>
```

### settings.automaticUpdates.teamRequired
EN: "Required by your team"
VI: "Bắt buộc theo yêu cầu của nhóm"
mã (src/renderer/src/components/settings/updates/AutomaticUpdatesSetting.tsx:90):
```
</span>
) : teamForced ? (
<span className="text-settings-detail font-medium text-muted-foreground">
{t('settings.automaticUpdates.teamRequired', 'Required by your team')}
</span>
) : (
```

### bots.settingsView.openFileFailed
EN: "Couldn’t open {{name}}’s folder."
VI: "Không thể mở thư mục của {{name}}."
mã (src/renderer/src/components/settings/bots/bot-home-file-open.ts:16):
```
export function openBotHomeFileTab(bot: Bot, home: BotHome, relativePath: string): void {
if (!openBotHome(bot)) {
toast.error(
translate('bots.settingsView.openFileFailed', 'Couldn’t open {{name}}’s folder.', {
name: bot.name
})
```

### auto.components.settings.DeveloperPermissionsPane.a162df27d5
EN: "Test connection"
VI: "Kiểm tra kết nối"
mã (src/renderer/src/components/settings/developer-permissions/LocalNetworkConnectionTest.tsx:201):
```
'Testing...'
)
: t(
'auto.components.settings.DeveloperPermissionsPane.a162df27d5',
'Test connection'
)}
```

### auto.components.sidebar.WorktreeOpenInMenu.localOnly
EN: "Local only"
VI: "Chỉ cục bộ"
mã (src/renderer/src/components/sidebar/workspace-actions/open/WorktreeOpenInMenu.tsx:80):
```
return disabled
? {
disabled: true,
metadata: t('auto.components.sidebar.WorktreeOpenInMenu.localOnly', 'Local only')
}
: { disabled: false }
```

### auto.components.rightSidebar.parentPrChecks.rowSummary.merged
EN: "Merged"
VI: "Đã merge"
mã (src/renderer/src/components/right-sidebar/hosted-review/folder-checks/parent-pr-checks-row-status.ts:168):
```
'Checks passing'
)
case 'merged':
return translate('auto.components.rightSidebar.parentPrChecks.rowSummary.merged', 'Merged')
case 'closed':
return translate(
```

### auto.components.settings.privacy.search.6776226be7
EN: "Share anonymous usage data"
VI: "Chia sẻ dữ liệu sử dụng ẩn danh"
mã (src/renderer/src/components/settings/privacy/privacy-search.ts:33):
```
},
{
title: translate(
'auto.components.settings.privacy.search.6776226be7',
'Share anonymous usage data'
),
```

### settings.project.connectors.awsLocalHelp
EN: "Uses the aws CLI signed in on this machine."
VI: "Dùng aws CLI đã đăng nhập trên máy này."
mã (src/renderer/src/components/settings/repository/project/ProjectAwsProviderDialog.tsx:97):
```
</DialogTitle>
<DialogDescription>
{t(
'settings.project.connectors.awsLocalHelp',
'Uses the aws CLI signed in on this machine.'
)}
```

### auto.runtime.webRuntimeSession.terminalCreateUnconfirmed
EN: "Orca couldn’t confirm that the new terminal opened on the host."
VI: "Orca không thể xác nhận terminal mới đã mở trên máy chủ."
mã (src/renderer/src/runtime/hosted-terminals/creation/web-runtime-terminal-create-failure-notice.ts:11):
```
): void {
toast.error(
translate(
'auto.runtime.webRuntimeSession.terminalCreateUnconfirmed',
'Orca couldn’t confirm that the new terminal opened on the host.'
),
```

### terminal.newerDaemonBanner.reopenTerminal_other
EN: "Reopen {{count}} terminals"
VI: "Mở lại {{count}} terminal"
mã (src/renderer/src/components/terminal-pane/session-restore/newer-daemon/NewerDaemonHoldBanner.tsx:59):
```
? t('terminal.newerDaemonBanner.reopening', 'Reopening…')
: failed
? t('terminal.newerDaemonBanner.tryAgain', 'Try again')
: t('terminal.newerDaemonBanner.reopenTerminal', 'Reopen {{count}} terminals', {
count: hold.heldCount,
defaultValue_one: 'Reopen terminal'
```
