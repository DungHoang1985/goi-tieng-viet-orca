# Chuỗi ngắn dễ mơ hồ: mỗi bản dịch khác nhau của cùng chữ Anh, kèm một khóa ví dụ và đoạn mã

## EN "Active"
- VI "Hoạt động" — 1 khóa, vd `settings.bots.active`
  mã (BotSettingsRoot.tsx): `/> ⏎ <SettingsInsetRow ⏎ icon={<Activity />} ⏎ title={t('settings.bots.active', 'Active')}`
- VI "Đang dùng" — 4 khóa, vd `auto.components.status.bar.StatusBar.ff0fbe9311`
  mã (AccountSwitchRowItem.tsx): `<> ⏎ <Check className="size-3.5" /> ⏎ <span className="sr-only"> ⏎ {t('auto.components.status.bar.StatusBar.ff0fbe9311', 'Active')}`
- VI "Đang hoạt động" — 7 khóa, vd `auto.components.status.bar.CaffeinateStatusSegment.active`
  mã (CaffeinateStatusSegment.tsx): `function activityLabel(active: boolean, t: Translate = translate): string { ⏎ return active ⏎ ? t('auto.components.status.bar.CaffeinateStatusSegment.active', 'Active') ⏎ : t('auto.components.status.bar.CaffeinateStatusSegment.inactive', 'Inactive')`
## EN "active"
- VI "đang dùng" — 1 khóa, vd `auto.components.settings.accounts.search.8b06729e0f`
  mã (accounts-claude-search.ts): `...translateSearchKeyword('auto.components.settings.accounts.search.e14049e1a8', 'claude'), ⏎ ...translateSearchKeyword('auto.components.settings.accounts.search.06662af91e', 'account'), ⏎ ...translateSearchKeyword('auto.components.settings.accounts.search.5b3f18ef4a', 'switch'), ⏎ ...translateSearc`
- VI "đang hoạt động" — 2 khóa, vd `auto.components.settings.terminal.search.f036794286`
  mã (terminal-pane-appearance-search.ts): `// Keep product names searchable without translation. ⏎ 'Ghostty', ⏎ 'ghostty', ⏎ ...translateSearchKeyword('auto.components.settings.terminal.search.f036794286', 'active')`
## EN "All"
- VI "Tất cả" — 19 khóa, vd `settings.shortcuts.filters.all`
  mã (shortcut-action-copy.ts): `export function translateShortcutFilterLabel(filter: ShortcutFilter): string { ⏎ switch (filter) { ⏎ case 'all': ⏎ return translate('settings.shortcuts.filters.all', 'All')`
## EN "all"
- VI "tất cả" — 1 khóa, vd `auto.components.settings.appearance.search.showPinnedWorktreesInGroups.all`
  mã (appearance-sidebar-search.ts): `), ⏎ ...translateSearchKeyword('auto.components.settings.appearance.search.5bff6a2ef0', 'sidebar'), ⏎ ...translateSearchKeyword( ⏎ 'auto.components.settings.appearance.search.showPinnedWorktreesInGroups.all',`
## EN "Apply"
- VI "Áp dụng" — 1 khóa, vd `components.settings.workspaceCleanup.change.apply`
  mã (workspace-cleanup-rule-change-dialog.tsx): `) ⏎ : enabling ⏎ ? t('components.settings.workspaceCleanup.enable.turnOn', 'Turn on') ⏎ : t('components.settings.workspaceCleanup.change.apply', 'Apply')}`
## EN "archive"
- VI "lưu trữ" — 1 khóa, vd `auto.components.settings.repository.search.4c17787d7b`
  mã (repository-git-hooks-search-entries.ts): `repo.displayName, ⏎ ...translateSearchKeyword('auto.components.settings.repository.search.8655e3387b', 'hooks'), ⏎ ...translateSearchKeyword( ⏎ 'auto.components.settings.repository.search.4c17787d7b',`
## EN "Archive"
- VI "Lưu trữ" — 1 khóa, vd `components.settings.workspaceCleanup.rules.archive`
  mã (workspace-cleanup-rule-rows.tsx): `{ ⏎ value: 'archive', ⏎ disabled, ⏎ label: t('components.settings.workspaceCleanup.rules.archive', 'Archive')`
## EN "Auto"
- VI "Tự động" — 10 khóa, vd `settings.agents.defaultAgentAuto`
  mã (default-agent-search.ts): `keywords: [ ⏎ ...translateSearchKeyword('auto.components.settings.agents.search.d8f3a8b8a0', 'default'), ⏎ ...translateSearchKeyword('auto.components.settings.agents.search.96ba2373b6', 'agent'), ⏎ ...translateSearchKeyword('settings.agents.defaultAgentAuto', 'Auto'),`
## EN "auto"
- VI "tự động" — 2 khóa, vd `auto.components.settings.agents.search.52115d0d7c`
  mã (agent-generated-tab-title-copy.ts): `{ key: 'auto.components.settings.agents.search.32836788b0', fallback: 'generated title' }, ⏎ { key: 'auto.components.settings.agents.search.966890236d', fallback: 'name' }, ⏎ { key: 'auto.components.settings.agents.search.848dcae8d3', fallback: 'generated' }, ⏎ { key: 'auto.components.settings.agent`
- VI "auto" — 1 khóa, vd `auto.components.settings.terminal.clipboard.search.664789b73a`
  mã (terminal-clipboard-search.ts): `), ⏎ ...translateSearchKeyword('components.settings.terminal.clipboard.search.chat', 'chat'), ⏎ ...translateSearchKeyword( ⏎ 'auto.components.settings.terminal.clipboard.search.664789b73a',`
## EN "Back"
- VI "Quay lại" — 28 khóa, vd `browser.navigation.back`
  mã (browser-chrome-toolbar.tsx): `{backFolded ? ( ⏎ <DropdownMenuItem disabled={!controls.canGoBack} onSelect={controls.goBack}> ⏎ <ArrowLeft className="size-3.5" /> ⏎ {t('browser.navigation.back', 'Back')}`
## EN "Base"
- VI "Cơ bản" — 1 khóa, vd `auto.components.settings.TerminalWindowSection.cf37ff69f6`
  mã (terminal-window-color-groups.tsx): `}[] = [ ⏎ { ⏎ get label() { ⏎ return translate('auto.components.settings.TerminalWindowSection.cf37ff69f6', 'Base')`
## EN "base"
- VI "nhánh gốc" — 1 khóa, vd `auto.components.right.sidebar.source.control.content.status.8deb86bbec`
  mã (content-status.tsx): `value0: branchBaseRef ⏎ ? shortRefLabel(branchBaseRef) ⏎ : t( ⏎ 'auto.components.right.sidebar.source.control.content.status.8deb86bbec',`
## EN "Branch"
- VI "Nhánh" — 6 khóa, vd `sidebar.worktreeCardsIntroNotice.elements.branch`
  mã (WorktreeCardDisplayTiles.tsx): `? t('sidebar.worktreeCardsIntroNotice.elements.folderPath', 'Folder path') ⏎ : identityScope === 'both' ⏎ ? t('sidebar.worktreeCardsIntroNotice.elements.branchOrPath', 'Branch / path') ⏎ : t('sidebar.worktreeCardsIntroNotice.elements.branch', 'Branch')`
## EN "branch"
- VI "nhánh" — 4 khóa, vd `auto.components.settings.auto.rename.branch.search.9319bd9827`
  mã (auto-rename-branch-search.ts): `), ⏎ keywords: [ ⏎ ...translateSearchKeyword( ⏎ 'auto.components.settings.auto.rename.branch.search.9319bd9827',`
## EN "Busy"
- VI "Đang bận" — 1 khóa, vd `statusBar.attention.busy`
  mã (StatusBarAttentionPopover.tsx): `actions: AttentionPopoverActions ⏎ }): React.JSX.Element { ⏎ const t = useTranslate() ⏎ const busyLabel = t('statusBar.attention.busy', 'Busy')`
## EN "Checks"
- VI "Kiểm tra" — 6 khóa, vd `auto.components.GitHubItemDialog.4bd1f5b055`
  mã (checks-tab-header.tsx): `)} ⏎ <div className="min-w-0 flex-1"> ⏎ <div className="text-[13px] font-medium leading-5 text-foreground"> ⏎ {t('auto.components.GitHubItemDialog.4bd1f5b055', 'Checks')}`
## EN "checks"
- VI "kiểm tra" — 4 khóa, vd `auto.components.settings.SourceControlAiActionRecipeDefaults.06a9dab64d`
  mã (SourceControlAiActionRecipeDefaults.tsx): `), ⏎ translate('auto.components.settings.SourceControlAiActionRecipeDefaults.cb67b938c5', 'fix'), ⏎ translate( ⏎ 'auto.components.settings.SourceControlAiActionRecipeDefaults.06a9dab64d',`
## EN "Clear"
- VI "Xóa" — 14 khóa, vd `browser.googleCookieClear.clear`
  mã (browser-google-cookie-clear.ts): `'browser.googleCookieClear.confirmDescription', ⏎ "You'll be signed out of Google in Orca's browser for this profile. Other sites stay signed in." ⏎ ), ⏎ confirmLabel: translate('browser.googleCookieClear.clear', 'Clear'),`
- VI "Bỏ chọn" — 10 khóa, vd `auto.components.github.PRFilterPickers.472c12ae03`
  mã (PRFilterPickers.tsx): `onSelect={() => onSelect(null)} ⏎ className="gap-2 px-3 py-1.5 text-xs text-muted-foreground" ⏎ > ⏎ {t('auto.components.github.PRFilterPickers.472c12ae03', 'Clear')}`
## EN "clear"
- VI "xóa" — 1 khóa, vd `auto.components.settings.terminal.search.456da64d4d`
  mã (manage-sessions-search.ts): `...translateSearchKeyword('auto.components.settings.terminal.search.a8d2784214', 'manage'), ⏎ ...translateSearchKeyword('auto.components.settings.terminal.search.a3e5297c10', 'kill'), ⏎ ...translateSearchKeyword('auto.components.settings.terminal.search.920573d65b', 'kill all'), ⏎ ...translateSearch`
## EN "Close"
- VI "Đóng" — 61 khóa, vd `browser.history.close`
  mã (BrowserHistoryDialog.tsx): `<FooterKey>{formatKeybinding('Shift+Delete', getShortcutPlatform()).join(' ')}</FooterKey> ⏎ <span>{t('browser.history.removeShort', 'Remove')}</span> ⏎ <FooterKey>{t('browser.history.escKey', 'Esc')}</FooterKey> ⏎ <span>{t('browser.history.close', 'Close')}</span>`
## EN "close"
- VI "đóng" — 6 khóa, vd `auto.components.settings.OrchestrationPane.workerAutoReleaseKeywordClose`
  mã (worker-auto-release-copy.ts): `return searchKeywords([ ⏎ { key: 'auto.components.settings.orchestration.search.741dfc03fa', fallback: 'worker' }, ⏎ { ⏎ key: 'auto.components.settings.OrchestrationPane.workerAutoReleaseKeywordClose',`
## EN "Current"
- VI "Hiện tại" — 4 khóa, vd `auto.components.WorktreeJumpPalette.556e7232ca`
  mã (worktree-jump-palette-worktree-row.tsx): `) : null} ⏎ {isCurrentWorktree && ( ⏎ <span className="shrink-0 self-center rounded-[6px] border border-border/60 bg-background/45 px-1.5 py-px text-[9px] font-medium leading-normal text-muted-foreground/88"> ⏎ {t('auto.components.WorktreeJumpPalette.556e7232ca', 'Current')}`
- VI "Đang dùng" — 1 khóa, vd `languages.current`
  mã (LanguagePackRow.tsx): `return ( ⏎ <span className="flex shrink-0 items-center text-foreground"> ⏎ <Check className="size-4" aria-hidden="true" /> ⏎ <span className="sr-only">{t('languages.current', 'Current')}</span>`
## EN "Default"
- VI "Mặc định" — 11 khóa, vd `settings.sourceControl.actionModel.effortDefault`
  mã (agent-launch-setup-option-rows.ts): `t: Translate = translate ⏎ ): SessionOptionSelectChoice { ⏎ const effort = kind.choices.find((choice) => choice.value === kind.defaultValue)?.label ⏎ const short = t('settings.sourceControl.actionModel.effortDefault', 'Default')`
## EN "default"
- VI "default" — 1 khóa, vd `settings.project.connectors.awsProfilePlaceholder`
  mã (ProjectAwsProviderDialog.tsx): `value={localProfile} ⏎ disabled={saving} ⏎ onChange={(e) => setLocalProfile(e.target.value)} ⏎ placeholder={t('settings.project.connectors.awsProfilePlaceholder', 'default')}`
- VI "mặc định" — 4 khóa, vd `auto.components.settings.TerminalPane.ddc72a4860`
  mã (terminal-default-shell-search.ts): `...translateSearchKeyword('auto.components.settings.TerminalPane.c9bc93d343', 'zsh'), ⏎ ...translateSearchKeyword('auto.components.settings.TerminalPane.17ad899ba4', 'bash'), ⏎ ...translateSearchKeyword('auto.components.settings.TerminalPane.d469840b75', 'nushell'), ⏎ ...translateSearchKeyword('auto`
## EN "Discard"
- VI "Hủy bỏ" — 3 khóa, vd `auto.components.settings.AutoRenameBranchFromWorkSetting.0de9fda203`
  mã (AutoRenameBranchFromWorkSetting.tsx): `disabled={isSavingPrompt} ⏎ > ⏎ {t( ⏎ 'auto.components.settings.AutoRenameBranchFromWorkSetting.0de9fda203',`
- VI "Hủy thay đổi" — 3 khóa, vd `auto.components.settings.Settings.65358016ea`
  mã (manage-settings-navigation.ts): `'Discard unsaved changes?' ⏎ ), ⏎ description, ⏎ confirmLabel: translate('auto.components.settings.Settings.65358016ea', 'Discard'),`
- VI "Bỏ" — 3 khóa, vd `components.native-chat.notes.discard`
  mã (NativeChatMediaNotesPanel.tsx): `aria-disabled={editor.locked || undefined} ⏎ onClick={status.discard} ⏎ > ⏎ {t('components.native-chat.notes.discard', 'Discard')}`
## EN "Dismiss"
- VI "Bỏ qua" — 36 khóa, vd `auto.lib.activateAiVaultStructuredSession.chatOpenDismiss`
  mã (chat-open-failure-toast.tsx): `) : null} ⏎ <div className="mt-3 flex justify-end gap-2"> ⏎ <Button type="button" variant="ghost" size="sm" onClick={onDismiss}> ⏎ {t('auto.lib.activateAiVaultStructuredSession.chatOpenDismiss', 'Dismiss')}`
- VI "Đóng" — 4 khóa, vd `auto.components.skills.SkillDelete.dismissResults`
  mã (SkillDeleteResultBand.tsx): `variant="ghost" ⏎ size="icon-sm" ⏎ onClick={onDismiss} ⏎ aria-label={t('auto.components.skills.SkillDelete.dismissResults', 'Dismiss')}`
## EN "done"
- VI "đã xong" — 1 khóa, vd `sidebar.agentSummary.state.done`
  mã (worktree-card-agent-summary.ts): `case 'monitoring': ⏎ return t('sidebar.agentSummary.state.monitoring', 'monitoring') ⏎ case 'done': ⏎ return t('sidebar.agentSummary.state.done', 'done')`
- VI "xong" — 2 khóa, vd `auto.components.settings.agents.search.8599603496`
  mã (agent-status-hooks-copy.ts): `{ key: 'auto.components.settings.agents.search.6984d4291a', fallback: 'status' }, ⏎ { key: 'auto.components.settings.agents.search.affbf130f6', fallback: 'working' }, ⏎ { key: 'auto.components.settings.agents.search.13b20636a6', fallback: 'waiting' }, ⏎ { key: 'auto.components.settings.agents.search`
## EN "Done"
- VI "Xong" — 49 khóa, vd `browser.annotatePalette.done`
  mã (palette-controls.tsx): `aria-label={ ⏎ discardsDrawing ⏎ ? t('browser.annotatePalette.discardDrawing', 'Discard drawing') ⏎ : t('browser.annotatePalette.done', 'Done')`
- VI "Đã xong" — 2 khóa, vd `auto.components.TaskPage.18451e99df`
  mã (task-page-localized-options.tsx): `{ id: 'assigned', label: translate('auto.components.TaskPage.1301d376f1', 'Assigned') }, ⏎ { id: 'reported', label: translate('auto.components.TaskPage.bd9965df51', 'Reported') }, ⏎ { id: 'all', label: translate('auto.components.TaskPage.4b6e40e42c', 'All Open') }, ⏎ { id: 'done', label: translate('`
- VI "Hoàn tất" — 3 khóa, vd `auto.components.automations.automationPageParts.runStatusCompleted`
  mã (automation-page-parts.tsx): `case 'dispatched': ⏎ return t('auto.components.automations.automationPageParts.runStatusDispatched', 'Launched') ⏎ case 'completed': ⏎ return t('auto.components.automations.automationPageParts.runStatusCompleted', 'Done')`
## EN "Draft"
- VI "Bản nháp" — 6 khóa, vd `browser.newTab.state.draft`
  mã (browser-new-tab-workspace-card.tsx): `function reviewStateLabel(state: HostedReviewState, t: Translate = translate): string { ⏎ if (state === 'draft') { ⏎ return t('browser.newTab.state.draft', 'Draft') ⏎ }`
- VI "Nháp" — 1 khóa, vd `dashboardPopout.filters.review.draft`
  mã (agent-dashboard-filter-options.ts): `case 'open': ⏎ return t('dashboardPopout.filters.review.open', 'Open') ⏎ case 'draft': ⏎ return t('dashboardPopout.filters.review.draft', 'Draft')`
## EN "draft"
- VI "bản nháp" — 2 khóa, vd `auto.components.settings.commit.message.ai.search.7e264b926b`
  mã (commit-message-ai-search.ts): `'pr' ⏎ ), ⏎ ...translateSearchKeyword( ⏎ 'auto.components.settings.commit.message.ai.search.7e264b926b',`
## EN "failed"
- VI "thất bại" — 4 khóa, vd `sidebar.agentSummary.state.failed`
  mã (worktree-card-agent-summary.ts): `case 'interrupted': ⏎ return t('sidebar.agentSummary.state.interrupted', 'interrupted') ⏎ case 'failed': ⏎ return t('sidebar.agentSummary.state.failed', 'failed')`
## EN "Failed"
- VI "Thất bại" — 27 khóa, vd `sidebar.cardSlot.failed`
  mã (WorktreeCardSlot.tsx): `<CircleX className="size-2.5 shrink-0" aria-hidden="true" /> ⏎ ) : null} ⏎ {signal.kind === 'failed' ⏎ ? t('sidebar.cardSlot.failed', 'Failed')`
## EN "Fetch"
- VI "Fetch" — 1 khóa, vd `auto.components.right.sidebar.source.control.dropdown.items.226b85a3a7`
  mã (source-control-dropdown-remote-localized-copy.ts): `'Rebase current branch with latest commits from {{baseRef}}', ⏎ { baseRef } ⏎ ), ⏎ fetch: t('auto.components.right.sidebar.source.control.dropdown.items.226b85a3a7', 'Fetch'),`
- VI "Lấy" — 1 khóa, vd `auto.components.repo.ProjectPeek.fetchIcon`
  mã (ProjectImageSourceList.tsx): `className="h-[22px] shrink-0" ⏎ disabled={!website.trim() || status === 'fetching'} ⏎ > ⏎ {t('auto.components.repo.ProjectPeek.fetchIcon', 'Fetch')}`
## EN "hide"
- VI "ẩn" — 6 khóa, vd `sidebar.hiddenProjects.keywordHide`
  mã (repository-project-presence-search.ts): `), ⏎ keywords: [ ⏎ repo.displayName, ⏎ ...translateSearchKeyword('sidebar.hiddenProjects.keywordHide', 'hide'),`
## EN "Hide"
- VI "Ẩn" — 15 khóa, vd `settings.about.status.hide`
  mã (UpdateStatusRow.tsx): `</span> ⏎ <span className="hidden @max-xs/about-status:inline"> ⏎ {showDetails ⏎ ? t('settings.about.status.hide', 'Hide')`
## EN "Home"
- VI "Thư mục chính" — 1 khóa, vd `auto.components.skills.sourceKind.home`
  mã (skill-display-labels.ts): `export function sourceKindLabel(kind: SkillSourceKind, t: Translate = translate): string { ⏎ switch (kind) { ⏎ case 'home': ⏎ return t('auto.components.skills.sourceKind.home', 'Home')`
- VI "Màn hình chính" — 1 khóa, vd `auto.components.emulator.pane.emulator.pane.toolbar.e7a0d1897e`
  mã (emulator-pane-toolbar.tsx): `className="size-7" ⏎ onClick={onHome} ⏎ disabled={!isLive || loading} ⏎ aria-label={t('auto.components.emulator.pane.emulator.pane.toolbar.e7a0d1897e', 'Home')}`
- VI "Home" — 1 khóa, vd `bots.tabs.homeTitle`
  mã (TabBarItemRow.tsx): `: null ⏎ const sharedHost = useSharedBotHostOf(bot?.hostId ?? LOCAL_EXECUTION_HOST_ID) ⏎ // Only the viewer's own Home is retitled here; a teammate's comes titled from the host's records. ⏎ const conversationName = ownHome ? t('bots.tabs.homeTitle', 'Home') : chatNaming.name`
- VI "Trang chính" — 1 khóa, vd `bots.items.tab`
  mã (BotItemPane.tsx): `<div className="flex items-center gap-1 px-3.5 pb-1 text-xs text-muted-foreground"> ⏎ <Button variant="ghost" size="xs" onClick={onBack}> ⏎ <ArrowLeft /> ⏎ {t('bots.items.tab', 'Home')}`
## EN "home"
- VI "trang chủ" — 1 khóa, vd `auto.components.settings.browser.search.291f480a5e`
  mã (browser-search.ts): `), ⏎ keywords: [ ⏎ ...translateSearchKeyword('auto.components.settings.browser.search.2d2d995c58', 'browser'), ⏎ ...translateSearchKeyword('auto.components.settings.browser.search.291f480a5e', 'home'),`
## EN "Host"
- VI "Máy chủ" — 13 khóa, vd `auto.components.sidebar.AddRepoHostSelector.host`
  mã (AddRepoHostSelector.tsx): `return ( ⏎ <div className="flex items-center gap-2 text-xs"> ⏎ <span id={hostLabelId} className="font-medium text-muted-foreground"> ⏎ {t('auto.components.sidebar.AddRepoHostSelector.host', 'Host')}`
## EN "host"
- VI "máy chủ" — 4 khóa, vd `auto.components.settings.appearance.search.fe192b060e`
  mã (appearance-status-bar-search.ts): `'auto.components.settings.appearance.search.f4997e0f8a', ⏎ 'connection' ⏎ ), ⏎ ...translateSearchKeyword('auto.components.settings.appearance.search.fe192b060e', 'host')`
## EN "idle"
- VI "rảnh" — 2 khóa, vd `sidebar.agentSummary.state.idle`
  mã (worktree-card-agent-summary.ts): `case 'done': ⏎ return t('sidebar.agentSummary.state.done', 'done') ⏎ case 'idle': ⏎ return t('sidebar.agentSummary.state.idle', 'idle')`
- VI "không hoạt động" — 2 khóa, vd `settings.browser.memorySaver.searchKeywords.idle`
  mã (browser-memory-saver-search.ts): `...translateSearchKeyword('auto.components.settings.browser.search.2d2d995c58', 'browser'), ⏎ ...translateSearchKeyword('settings.browser.memorySaver.searchKeywords.memory', 'memory'), ⏎ ...translateSearchKeyword('settings.browser.memorySaver.searchKeywords.tabs', 'tabs'), ⏎ ...translateSearchKeywor`
- VI "đang rảnh" — 1 khóa, vd `components.native-chat.subagents.state.idle`
  mã (native-chat-subagent-group-words-text.ts): `stateCompleted: () => ⏎ t('components.native-chat.subagents.state.completed', COPY.stateCompleted), ⏎ stateWorking: () => t('components.native-chat.subagents.state.working', COPY.stateWorking), ⏎ stateIdle: () => t('components.native-chat.subagents.state.idle', COPY.stateIdle),`
## EN "Idle"
- VI "Rảnh" — 8 khóa, vd `auto.components.sidebar.wslHostRowStatus.idle`
  mã (wsl-host-row-status.ts): `case 'unverifiable': ⏎ return t('auto.components.sidebar.wslHostRowStatus.unverifiable', 'Can’t verify') ⏎ case 'idle': ⏎ return t('auto.components.sidebar.wslHostRowStatus.idle', 'Idle')`
- VI "Nhàn rỗi" — 1 khóa, vd `auto.components.sidebar.titleDerivedAgentRows.idle`
  mã (worktree-title-derived-agent-rows.ts): `? translate('auto.components.sidebar.titleDerivedAgentRows.needsInput', 'Needs input') ⏎ : status === 'working' ⏎ ? translate('auto.components.sidebar.titleDerivedAgentRows.running', 'Running') ⏎ : translate('auto.components.sidebar.titleDerivedAgentRows.idle', 'Idle')`
- VI "Đang rảnh" — 3 khóa, vd `components.native-chat.subagents.stateHeading.idle`
  mã (native-chat-subagent-group-words-text.ts): `case 'working': ⏎ return translate('components.native-chat.subagents.stateHeading.working', 'Working') ⏎ case 'idle': ⏎ return translate('components.native-chat.subagents.stateHeading.idle', 'Idle')`
- VI "Không hoạt động" — 1 khóa, vd `components.workspace.cleanup.row.idle`
  mã (workspace-cleanup-candidate-row.tsx): `: reason === 'merged' ⏎ ? t('components.workspace.cleanup.row.prMerged', 'PR merged') ⏎ : reason === 'idle' ⏎ ? t('components.workspace.cleanup.row.idle', 'Idle')`
## EN "Issue"
- VI "Issue" — 5 khóa, vd `worktreeJumpPalette.matchLabel.issue`
  mã (worktree-jump-palette-row-content.tsx): `case 'comment': ⏎ return t('worktreeJumpPalette.matchLabel.comment', 'Comment') ⏎ case 'issue': ⏎ return t('worktreeJumpPalette.matchLabel.issue', 'Issue')`
## EN "Latest"
- VI "Mới nhất" — 1 khóa, vd `auto.components.settings.PluginDetailPage.latest`
  mã (PluginDetailInfo.tsx): `) : null} ⏎ {entry.updateVersion ? ( ⏎ <InfoRow ⏎ label={t('auto.components.settings.PluginDetailPage.latest', 'Latest')}`
## EN "Left"
- VI "Trái" — 2 khóa, vd `browser.annotatePalette.positionLeft`
  mã (palette-controls.tsx): `const altKeyLabel = getShortcutPlatform() === 'darwin' ? '⌥' : 'Alt' ⏎ const sideLabel = ⏎ percent < 34 ⏎ ? t('browser.annotatePalette.positionLeft', 'Left')`
- VI "Còn lại" — 1 khóa, vd `auto.components.status.bar.AccountSwitchList.left`
  mã (AccountSwitchList.tsx): `<span className="min-w-9 whitespace-nowrap"> ⏎ {display === 'used' ⏎ ? t('auto.components.status.bar.AccountSwitchList.used', 'Used') ⏎ : t('auto.components.status.bar.AccountSwitchList.left', 'Left')}`
- VI "Bên trái" — 1 khóa, vd `auto.components.settings.TerminalPane.e7aec1fd60`
  mã (TerminalMacKeyboardSection.tsx): `}, ⏎ { ⏎ value: 'left', ⏎ label: t('auto.components.settings.TerminalPane.e7aec1fd60', 'Left')`
## EN "Less"
- VI "Ít" — 1 khóa, vd `auto.components.stats.usage.overview.sections.1dd166c920`
  mã (usage-overview-sections.tsx): `<div className="mt-3 flex items-center justify-between gap-3 text-xs text-muted-foreground"> ⏎ <span>{formatDayLabel(days[0]?.day ?? '', intlLocale)}</span> ⏎ <span>{t('auto.components.stats.usage.overview.sections.1dd166c920', 'Less')}</span> ⏎ <div className="flex items-center gap-1" aria-hidden>`
## EN "limit"
- VI "giới hạn" — 1 khóa, vd `settings.terminal.limit.search.limit`
  mã (terminal-advanced-platform-search.ts): `undefined, ⏎ t ⏎ ), ⏎ ...translateSearchKeyword('settings.terminal.limit.search.limit', 'limit', undefined, t),`
## EN "Local"
- VI "Cục bộ" — 5 khóa, vd `auto.components.status.bar.UsageMachineSwitcher.localBadge`
  mã (UsageMachineSwitcher.tsx): `isLocal && isWorkspace ⏎ ? t('auto.components.status.bar.UsageMachineSwitcher.localActive', 'Local · Active') ⏎ : isLocal ⏎ ? t('auto.components.status.bar.UsageMachineSwitcher.localBadge', 'Local')`
## EN "local"
- VI "cục bộ" — 2 khóa, vd `auto.components.settings.RepositoryHooksSection.2d03a514db`
  mã (RepositoryHookPolicySettings.tsx): `'shared' ⏎ ), ⏎ ...translateSearchKeyword( ⏎ 'auto.components.settings.RepositoryHooksSection.2d03a514db',`
## EN "More"
- VI "Nhiều" — 1 khóa, vd `auto.components.stats.usage.overview.sections.f6df0d7d6d`
  mã (usage-overview-sections.tsx): `/> ⏎ ))} ⏎ </div> ⏎ <span>{t('auto.components.stats.usage.overview.sections.f6df0d7d6d', 'More')}</span>`
- VI "Thêm" — 5 khóa, vd `auto.components.right.sidebar.checks.panel.content.1abb17aac9`
  mã (comment-controls.tsx): `'auto.components.right.sidebar.checks.panel.content.74c6885b8a', ⏎ 'More comment actions' ⏎ )} ⏎ title={t('auto.components.right.sidebar.checks.panel.content.1abb17aac9', 'More')}`
## EN "New"
- VI "Mới" — 9 khóa, vd `auto.components.skills.install.rowNew`
  mã (SkillBundleInstallReview.tsx): `? t('auto.components.skills.install.rowInstalled', 'Already installed') ⏎ : skill.currentState === 'clean-update' ⏎ ? t('auto.components.skills.install.rowUpdate', 'Update') ⏎ : t('auto.components.skills.install.rowNew', 'New')`
- VI "Tạo mới" — 1 khóa, vd `common.new`
  mã (Filters.tsx): `} ⏎ /> ⏎ <RailPagePrimaryButton ⏎ label={t('common.new', 'New')}`
## EN "new"
- VI "mới" — 1 khóa, vd `auto.components.settings.ssh.search.00d1fda01a`
  mã (ssh-search.ts): `keywords: [ ⏎ ...translateSearchKeyword('auto.components.settings.ssh.search.7efd17e816', 'ssh'), ⏎ ...translateSearchKeyword('auto.components.settings.ssh.search.f7b6383aec', 'add'), ⏎ ...translateSearchKeyword('auto.components.settings.ssh.search.00d1fda01a', 'new'),`
## EN "Next"
- VI "Sau" — 1 khóa, vd `auto.components.TaskPage.b73717af92`
  mã (PaginationBar.tsx): `aria-label={t('auto.components.TaskPage.0c8df28045', 'Next page')} ⏎ className={btnClass} ⏎ > ⏎ {t('auto.components.TaskPage.b73717af92', 'Next')}`
- VI "Tiếp" — 2 khóa, vd `auto.components.contextual.tours.contextual.tour.overlay.measurement.38b3155418`
  mã (contextual-tour-overlay-measurement.ts): `? ({ ⏎ kind: 'next', ⏎ label: translate( ⏎ 'auto.components.contextual.tours.contextual.tour.overlay.measurement.38b3155418',`
- VI "Lần tới" — 1 khóa, vd `bots.automations.next`
  mã (BotLookAroundRow.tsx): `facts: [ ⏎ nextAt !== null ⏎ ? { ⏎ label: t('bots.automations.next', 'Next'),`
## EN "next"
- VI "lần tới" — 1 khóa, vd `auto.components.automations.ExternalAutomationManagers.20fd7a3a15`
  mã (ExternalAutomationManagers.tsx): `</div> ⏎ <div className="mt-1 truncate text-xs text-muted-foreground"> ⏎ {t( ⏎ 'auto.components.automations.ExternalAutomationManagers.20fd7a3a15',`
## EN "None"
- VI "Không có" — 15 khóa, vd `settings.project.hub.none`
  mã (ProjectSettingsHub.tsx): `) ⏎ } ⏎ const secretsValue = ⏎ envSecretParts.length > 0 ? envSecretParts.join(' · ') : t('settings.project.hub.none', 'None')`
- VI "Không màu" — 1 khóa, vd `auto.components.tab.bar.SortableTabContextMenu.20baa43c05`
  mã (TabColorPickerRow.tsx): `const TAB_COLORS = [ ⏎ { ⏎ get label() { ⏎ return translate('auto.components.tab.bar.SortableTabContextMenu.20baa43c05', 'None')`
- VI "Không" — 3 khóa, vd `auto.components.sidebar.SidebarWorkspaceOptionsMenu.c2c7a45cda`
  mã (sidebar-workspace-option-items.ts): `export const GROUP_BY_OPTIONS = localizeChoices<ChoiceId<typeof WORKSPACE_GROUP_BY_CHOICES>>( ⏎ WORKSPACE_GROUP_BY_CHOICES, ⏎ { ⏎ none: () => translate('auto.components.sidebar.SidebarWorkspaceOptionsMenu.c2c7a45cda', 'None'),`
- VI "Trống" — 1 khóa, vd `dashboardPopout.bucket.empty`
  mã (AgentKanbanBoard.tsx): `> ⏎ {lane.indexes.length === 0 ? ( ⏎ <p className="px-1 py-2 text-[11px] text-muted-foreground"> ⏎ {t('dashboardPopout.bucket.empty', 'None')}`
- VI "Không chọn" — 1 khóa, vd `activityInbox.pickNone`
  mã (ActivityInboxToolbar.tsx): `onSelect={() => onPickPreset('all')} ⏎ /> ⏎ <PresetItem ⏎ label={t('activityInbox.pickNone', 'None')}`
## EN "none"
- VI "không có" — 2 khóa, vd `auto.components.github.project.slug.dialog.AssigneesEditor.94a4e6e4fa`
  mã (AssigneesEditor.tsx): `> ⏎ {t('auto.components.github.project.slug.dialog.AssigneesEditor.98914e6b36', 'Assignees:')} ⏎ {selected.length === 0 ⏎ ? t('auto.components.github.project.slug.dialog.AssigneesEditor.94a4e6e4fa', 'none')`
## EN "Open"
- VI "Đang mở" — 8 khóa, vd `browser.newTab.state.open`
  mã (browser-new-tab-workspace-card.tsx): `if (state === 'closed') { ⏎ return t('browser.newTab.state.closed', 'Closed') ⏎ } ⏎ return t('browser.newTab.state.open', 'Open')`
- VI "Mở" — 28 khóa, vd `browser.extensions.open`
  mã (browser-extension-toolbar.tsx): `<DropdownMenuSubContent data-browser-page-menu-id={browserPageId}> ⏎ <DropdownMenuItem disabled={!action.enabled} onSelect={onOpen}> ⏎ <ExtensionIcon action={action} /> ⏎ {t('browser.extensions.open', 'Open')}`
## EN "open"
- VI "mở" — 2 khóa, vd `auto.components.settings.commit.message.ai.search.181cdb0637`
  mã (commit-message-ai-search.ts): `'generate' ⏎ ), ⏎ ...translateSearchKeyword( ⏎ 'auto.components.settings.commit.message.ai.search.181cdb0637',`
- VI "đang mở" — 1 khóa, vd `auto.components.right.sidebar.GitHubPRStackMap.e6cb964305`
  mã (GitHubPRStackMap.tsx): `if (entry.reviewDecision === 'APPROVED') { ⏎ return t('auto.components.right.sidebar.GitHubPRStackMap.d3d97cf3f2', 'approved') ⏎ } ⏎ return t('auto.components.right.sidebar.GitHubPRStackMap.e6cb964305', 'open')`
## EN "OPEN"
- VI "MỞ" — 1 khóa, vd `auto.components.feature.wall.ReviewPRViewAnimatedVisual.dfe313e0c9`
  mã (ReviewPRViewAnimatedVisual.tsx): `<div className="ravpr-number-row"> ⏎ <span className="ravpr-number">#2351</span> ⏎ <span className="ravpr-open"> ⏎ {t('auto.components.feature.wall.ReviewPRViewAnimatedVisual.dfe313e0c9', 'OPEN')}`
## EN "Pending"
- VI "Đang chờ" — 5 khóa, vd `auto.components.sidebar.WorktreeCardHelpers.checksPending`
  mã (workspace-review-check-label.ts): `case 'failure': ⏎ return t('auto.components.sidebar.WorktreeCardHelpers.checksFailing', 'Failing') ⏎ case 'pending': ⏎ return t('auto.components.sidebar.WorktreeCardHelpers.checksPending', 'Pending')`
## EN "Pin"
- VI "Ghim" — 3 khóa, vd `auto.components.github.project.ProjectPicker.8ab5447c64`
  mã (ProjectPickerPanels.tsx): `{canPin ? ( ⏎ <button ⏎ type="button" ⏎ title={t('auto.components.github.project.ProjectPicker.8ab5447c64', 'Pin')}`
## EN "pin"
- VI "ghim" — 1 khóa, vd `auto.components.settings.general.search.5250cf0e48`
  mã (general-confirmations-search.ts): `keywords: [ ⏎ ...translateSearchKeyword('settings.general.search.keywords.confirmations', 'confirmations'), ⏎ ...translateSearchKeyword('auto.components.settings.general.search.867dddea41', 'pinned'), ⏎ ...translateSearchKeyword('auto.components.settings.general.search.5250cf0e48', 'pin'),`
## EN "Plan"
- VI "Gói" — 2 khóa, vd `auto.components.status.bar.tooltip.cursor.plan`
  mã (provider-usage-panel.tsx): `case 'monthly': ⏎ return t('auto.components.status.bar.tooltip.7f7f208060', 'Monthly') ⏎ case 'plan': ⏎ return t('auto.components.status.bar.tooltip.cursor.plan', 'Plan')`
- VI "Kế hoạch" — 1 khóa, vd `components.native-chat.notices.plan`
  mã (NativeChatNoticeRow.tsx): `<Card className="gap-3 py-3 shadow-xs"> ⏎ <CardHeader className="px-4"> ⏎ <CardTitle className="text-sm"> ⏎ {t('components.native-chat.notices.plan', NATIVE_CHAT_NOTICE_COPY.plan)}`
- VI "Lập kế hoạch" — 1 khóa, vd `components.native-chat.composer.planMode`
  mã (NativeChatComposerPlanChip.tsx): `return ( ⏎ <NativeChatComposerModeChip ⏎ icon={PencilRuler} ⏎ label={t('components.native-chat.composer.planMode', 'Plan')}`
## EN "Previous"
- VI "Trước" — 1 khóa, vd `auto.components.TaskPage.297a805b64`
  mã (PaginationBar.tsx): `className={btnClass} ⏎ > ⏎ <ChevronLeft className="size-4" /> ⏎ {t('auto.components.TaskPage.297a805b64', 'Previous')}`
- VI "Phiên bản trước" — 1 khóa, vd `auto.components.settings.PluginDetailInfo.previous`
  mã (PluginDetailInfo.tsx): `) : null} ⏎ {rollbackVersion ? ( ⏎ <InfoRow ⏎ label={t('auto.components.settings.PluginDetailInfo.previous', 'Previous')}`
## EN "Pull"
- VI "Pull" — 1 khóa, vd `auto.components.right.sidebar.source.control.primary.action.d64292a938`
  mã (source-control-dropdown-remote-localized-copy.ts): `'auto.components.right.sidebar.source.control.primary.action.390abeab93', ⏎ 'Force Push' ⏎ ), ⏎ pull: t('auto.components.right.sidebar.source.control.primary.action.d64292a938', 'Pull'),`
## EN "Push"
- VI "Push" — 2 khóa, vd `auto.components.right.sidebar.source.control.primary.action.95550cff15`
  mã (source-control-dropdown-remote-localized-copy.ts): `export function localizedRemoteCopy(t: Translate = translate): RemoteDropdownCopy { ⏎ return { ⏎ push: t('auto.components.right.sidebar.source.control.primary.action.95550cff15', 'Push'), ⏎ forcePush: t(`
## EN "Ready"
- VI "Sẵn sàng" — 9 khóa, vd `settings.project.secrets.statusReady`
  mã (ProjectSecretRow.tsx): `<> ⏎ <CheckCircle2 className="size-3.5 shrink-0 text-status-success" /> ⏎ <span className="text-muted-foreground"> ⏎ {t('settings.project.secrets.statusReady', 'Ready')}`
## EN "Recent"
- VI "Gần đây" — 6 khóa, vd `auto.components.github.project.ProjectPicker.b3044b7a25`
  mã (ProjectPickerBrowse.tsx): `) ⏎ return ( ⏎ <ProjectPickerSection ⏎ label={t('auto.components.github.project.ProjectPicker.b3044b7a25', 'Recent')}`
## EN "recent"
- VI "gần đây" — 1 khóa, vd `auto.components.settings.general.search.54ba13831a`
  mã (general-search.ts): `...translateSearchKeyword('auto.components.settings.general.search.2a254b725e', 'tab'), ⏎ ...translateSearchKeyword('auto.components.settings.general.search.fe62b3f09f', 'ctrl'), ⏎ ...translateSearchKeyword('auto.components.settings.general.search.750420dd9a', 'control'), ⏎ ...translateSearchKeyword`
## EN "remote"
- VI "từ xa" — 10 khóa, vd `settings.appearance.reduceVisualEffects.keywords.remote`
  mã (appearance-reduce-visual-effects-search.ts): `'performance' ⏎ ), ⏎ ...translateSearchKeyword( ⏎ 'settings.appearance.reduceVisualEffects.keywords.remote',`
- VI "remote" — 1 khóa, vd `sourceControl.branchPicker.remote`
  mã (BranchPicker.tsx): `</span> ⏎ ) : row.target.kind === 'remote' ? ( ⏎ <span className="text-xs text-muted-foreground"> ⏎ {t('sourceControl.branchPicker.remote', 'remote')}`
## EN "Remote"
- VI "Remote" — 1 khóa, vd `settings.project.members.defaultRemoteLabel`
  mã (ProjectMemberCard.tsx): `{member.kind === 'git' && onUpdateDefaults ? ( ⏎ <div className="flex flex-wrap items-center gap-2 pt-1.5"> ⏎ <label className="flex items-center gap-1.5 text-2xs text-muted-foreground"> ⏎ <span>{t('settings.project.members.defaultRemoteLabel', 'Remote')}</span>`
- VI "Từ xa" — 1 khóa, vd `auto.components.automations.AutomationRunsDashboard.remote`
## EN "Remove"
- VI "Xóa" — 3 khóa, vd `browser.history.removeShort`
  mã (BrowserHistoryDialog.tsx): `<FooterKey>{t('browser.history.enterKey', 'Enter')}</FooterKey> ⏎ <span>{t('browser.history.open', 'Open')}</span> ⏎ <FooterKey>{formatKeybinding('Shift+Delete', getShortcutPlatform()).join(' ')}</FooterKey> ⏎ <span>{t('browser.history.removeShort', 'Remove')}</span>`
- VI "Gỡ" — 33 khóa, vd `settings.browser.extensions.remove`
  mã (browser-extension-action-menu.tsx): `name: action.name ⏎ }), ⏎ description: browserExtensionRemovalDescription(action.source), ⏎ confirmLabel: t('settings.browser.extensions.remove', 'Remove'),`
## EN "remove"
- VI "gỡ" — 2 khóa, vd `settings.uninstall.keywords.remove`
  mã (advanced-search.ts): `), ⏎ keywords: [ ⏎ ...translateSearchKeyword('settings.uninstall.keywords.uninstall', 'uninstall'), ⏎ ...translateSearchKeyword('settings.uninstall.keywords.remove', 'remove'),`
## EN "Remove\u2026"
- VI "Gỡ…" — 6 khóa, vd `browser.extensions.remove`
  mã (browser-extension-action-menu.tsx): `{ key: 'remove-separator', separator: true }, ⏎ { ⏎ key: 'remove', ⏎ label: t('browser.extensions.remove', 'Remove…'),`
## EN "reset"
- VI "đặt lại" — 1 khóa, vd `settings.appearance.chat.resetKeyword`
  mã (chat-appearance-search.ts): `'settings.appearance.chat.resetDescription', ⏎ 'Restore the defaults above.' ⏎ ), ⏎ keywords: translateSearchKeyword('settings.appearance.chat.resetKeyword', 'reset')`
- VI "làm mới" — 1 khóa, vd `components.settings.nativeChat.usageLimitContinueSearchReset`
  mã (chat-behavior-search.ts): `'usage limit' ⏎ ), ⏎ ...translateSearchKeyword( ⏎ 'components.settings.nativeChat.usageLimitContinueSearchReset',`
## EN "Reset"
- VI "Đặt lại" — 11 khóa, vd `settings.appearance.chat.reset`
  mã (NativeChatSettingsButton.tsx): `onSelect={keepOpenAndStep('reset')} ⏎ > ⏎ <RotateCcw className="size-3.5" /> ⏎ <span>{t('settings.appearance.chat.reset', 'Reset')}</span>`
## EN "Resolve"
- VI "Giải quyết" — 3 khóa, vd `auto.components.GitLabItemDialog.4168eb2c51`
  mã (gitlab-item-dialog-parts.tsx): `{resolving ? <LoaderCircle className="size-3 animate-spin" /> : null} ⏎ {comment.isResolved ⏎ ? t('auto.components.GitLabItemDialog.65e784c1f1', 'Reopen') ⏎ : t('auto.components.GitLabItemDialog.4168eb2c51', 'Resolve')}`
## EN "Restore"
- VI "Khôi phục kích thước" — 1 khóa, vd `auto.App.66f0a552e5`
  mã (WindowControls.tsx): `<button ⏎ className="window-controls-btn" ⏎ aria-label={ ⏎ maximized ? t('auto.App.66f0a552e5', 'Restore') : t('auto.App.c9d6f98459', 'Maximize')`
- VI "Khôi phục" — 4 khóa, vd `auto.components.terminal.pane.MobileDriverOverlay.1e5c8b7d43`
  mã (MobileDriverOverlay.tsx): `'auto.components.terminal.pane.MobileDriverOverlay.9d2f6a3e58', ⏎ 'Your phone session ended. Restore to fit this window.' ⏎ )} ⏎ actionLabel={t('auto.components.terminal.pane.MobileDriverOverlay.1e5c8b7d43', 'Restore')}`
## EN "restore"
- VI "khôi phục" — 2 khóa, vd `auto.components.settings.agents.search.c1317fe641`
  mã (agent-status-hooks-copy.ts): `{ key: 'auto.components.settings.agents.search.13b20636a6', fallback: 'waiting' }, ⏎ { key: 'auto.components.settings.agents.search.8599603496', fallback: 'done' }, ⏎ { key: 'auto.components.settings.agents.search.ea71995548', fallback: 'remove' }, ⏎ { key: 'auto.components.settings.agents.search.c1`
## EN "Revert"
- VI "Revert" — 1 khóa, vd `gitGraph.revert`
  mã (git-graph-commit-action-copy.ts): `case 'cherry-pick': ⏎ return t('gitGraph.cherryPick', 'Cherry-pick') ⏎ case 'revert': ⏎ return t('gitGraph.revert', 'Revert')`
## EN "Review"
- VI "Xem xét" — 9 khóa, vd `settings.bots.tidyUp.review`
  mã (BotTidyUpSection.tsx): `className="underline underline-offset-2 hover:text-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring" ⏎ onClick={() => setReviewing(true)} ⏎ > ⏎ {t('settings.bots.tidyUp.review', 'Review')}`
- VI "Review" — 4 khóa, vd `auto.components.PullRequestPage.review`
  mã (header.tsx): `> ⏎ <MessageSquareText className="size-3.5" /> ⏎ <span className="@max-lg:hidden"> ⏎ {t('auto.components.PullRequestPage.review', 'Review')}`
## EN "review"
- VI "review" — 1 khóa, vd `auto.components.settings.general.search.4dd5684836`
  mã (general-editor-search.ts): `), ⏎ keywords: [ ⏎ ...translateSearchKeyword('auto.components.settings.general.search.d05f629d2c', 'markdown'), ⏎ ...translateSearchKeyword('auto.components.settings.general.search.4dd5684836', 'review'),`
## EN "Review\u2026"
- VI "Xem xét…" — 1 khóa, vd `bots.accessRequest.reviewButton`
  mã (BotWhoCanAskInsetList.tsx): `</span> ⏎ <span className="mt-1.5 flex flex-wrap items-center gap-1.5"> ⏎ <Button size="xs" variant="outline" onClick={() => list.review(request)}> ⏎ {t('bots.accessRequest.reviewButton', BOT_ACCESS_COPY.review)}`
## EN "Right"
- VI "Phải" — 2 khóa, vd `browser.annotatePalette.positionRight`
  mã (palette-controls.tsx): `percent < 34 ⏎ ? t('browser.annotatePalette.positionLeft', 'Left') ⏎ : percent > 66 ⏎ ? t('browser.annotatePalette.positionRight', 'Right')`
- VI "Bên phải" — 1 khóa, vd `auto.components.settings.TerminalPane.c73d510938`
  mã (TerminalMacKeyboardSection.tsx): `}, ⏎ { ⏎ value: 'right', ⏎ label: t('auto.components.settings.TerminalPane.c73d510938', 'Right')`
## EN "Run"
- VI "Chạy" — 3 khóa, vd `auto.components.tab.bar.TabBarQuickCommandsButton.7b1c9d6ae1`
  mã (TabBarQuickCommandsMenu.tsx): `{/* Why: keyed to the strip's width, not focus, so narrow split groups stay icon-only without reflowing. */} ⏎ <span className="max-w-[160px] truncate text-[12px] font-medium @max-[480px]/tab-strip:hidden"> ⏎ {mostRecent?.command.label ?? ⏎ t('auto.components.tab.bar.TabBarQuickCommandsButton.7b1c9d`
- VI "Lần chạy" — 1 khóa, vd `auto.components.automations.AutomationRunHistory.8faaa00726`
  mã (AutomationRunTableCells.tsx): `const t = useTranslate() ⏎ return ( ⏎ <> ⏎ <div>{t('auto.components.automations.AutomationRunHistory.8faaa00726', 'Run')}</div>`
## EN "run"
- VI "chạy" — 1 khóa, vd `auto.components.settings.quick.commands.search.2d8aff42be`
  mã (quick-commands-search.ts): `'auto.components.settings.quick.commands.search.1c5bdcd0f2', ⏎ 'repository' ⏎ ), ⏎ ...translateSearchKeyword('auto.components.settings.quick.commands.search.2d8aff42be', 'run'),`
## EN "Running"
- VI "Đang chạy" — 12 khóa, vd `settings.about.channel.running`
  mã (ReleaseBuildPicker.tsx): `<span className="truncate">{entry.label}</span> ⏎ {entry.running ? ( ⏎ <span className="ms-auto shrink-0 text-xs text-muted-foreground"> ⏎ {t('settings.about.channel.running', 'Running')}`
## EN "running"
- VI "đang chạy" — 4 khóa, vd `auto.components.settings.agents.search.48f84d10f1`
  mã (agent-awake-copy.ts): `{ key: 'auto.components.settings.agents.search.dbc8aca6b0', fallback: 'sleep' }, ⏎ { key: 'auto.components.settings.agents.search.845ad9128a', fallback: 'power' }, ⏎ { key: 'auto.components.settings.agents.search.96ba2373b6', fallback: 'agent' }, ⏎ { key: 'auto.components.settings.agents.search.48f8`
## EN "Running\u2026"
- VI "Đang chạy…" — 1 khóa, vd `components.settings.workspaceCleanup.automatic.runningButton`
  mã (workspace-cleanup-automatic-section.tsx): `{running ? ( ⏎ <> ⏎ <Loader2 className="size-3.5 animate-spin motion-reduce:animate-none" /> ⏎ {t('components.settings.workspaceCleanup.automatic.runningButton', 'Running…')}`
## EN "runs"
- VI "lượt chạy" — 1 khóa, vd `auto.components.settings.automations.keywordRuns`
  mã (automations-settings-search.ts): `), ⏎ ...translateSearchKeyword('auto.components.settings.automations.keywordSchedule', 'schedule'), ⏎ ...translateSearchKeyword('auto.components.settings.automations.keywordAgent', 'agent'), ⏎ ...translateSearchKeyword('auto.components.settings.automations.keywordRuns', 'runs')`
- VI "lần chạy" — 1 khóa, vd `components.settings.workspaceCleanup.search.runs`
  mã (workspace-cleanup-settings-search.ts): `'components.settings.workspaceCleanup.search.history', ⏎ 'history' ⏎ ), ⏎ ...translateSearchKeyword('components.settings.workspaceCleanup.search.runs', 'runs')`
## EN "Runs"
- VI "Lượt chạy" — 3 khóa, vd `auto.components.automations.AutomationsPage.0e110a3469`
  mã (AutomationsPageSurface.tsx): `: activePaneTab === 'runs' ⏎ ? crumbs(rootCrumb, automationCrumb(false), { ⏎ key: 'runs', ⏎ label: t('auto.components.automations.AutomationsPage.0e110a3469', 'Runs')`
## EN "Session"
- VI "Phiên" — 7 khóa, vd `auto.components.status.bar.tooltip.94038ad2fa`
  mã (provider-usage-panel.tsx): `// Why: name the window by its length ("5h") when known, matching the roster and status bar. ⏎ return section.window && section.window.windowMinutes > 0 ⏎ ? formatWindowLabel(section.window.windowMinutes) ⏎ : t('auto.components.status.bar.tooltip.94038ad2fa', 'Session')`
## EN "session"
- VI "phiên" — 5 khóa, vd `auto.components.settings.accounts.search.9c4e40cf6b`
  mã (accounts-minimax-search.ts): `cookie: [ ⏎ ...translateSearchKeyword('auto.components.settings.accounts.search.d16378a88f', 'minimax'), ⏎ ...translateSearchKeyword('auto.components.settings.accounts.search.61f7d1fcbe', 'cookie'), ⏎ ...translateSearchKeyword('auto.components.settings.accounts.search.9c4e40cf6b', 'session'),`
## EN "Show"
- VI "Hiện" — 9 khóa, vd `sidebar.hiddenProjects.show`
  mã (HiddenProjectsSectionSurface.tsx): `onClick={() => void show(repo, key)} ⏎ className="shrink-0" ⏎ > ⏎ {t('sidebar.hiddenProjects.show', 'Show')}`
- VI "Hiển thị" — 7 khóa, vd `auto.components.github.PRFilterDropdowns.show`
  mã (PRFilterValueMenu.tsx): `<DropdownMenuSub> ⏎ <DropdownMenuSubTrigger hideChevron> ⏎ <ValueRowContent ⏎ label={t('auto.components.github.PRFilterDropdowns.show', 'Show')}`
- VI "Hiện trong thư mục" — 1 khóa, vd `auto.components.browser.pane.BrowserPane.09a9489aa5`
  mã (browser-page-download-list.tsx): `}} ⏎ > ⏎ <FolderOpen className="size-3" /> ⏎ {t('auto.components.browser.pane.BrowserPane.09a9489aa5', 'Show')}`
- VI "Xem" — 1 khóa, vd `components.native-chat.workerDock.show`
  mã (NativeChatWorkerApprovals.tsx): `}) ⏎ }} ⏎ > ⏎ {t('components.native-chat.workerDock.show', 'Show')}`
## EN "show"
- VI "hiện" — 4 khóa, vd `sidebar.hiddenProjects.keywordShow`
  mã (repository-project-presence-search.ts): `...translateSearchKeyword('sidebar.hiddenProjects.keywordHidden', 'hidden'), ⏎ ...translateSearchKeyword('sidebar.hiddenProjects.keywordSidebar', 'sidebar'), ⏎ // Restoring is the same switch, so "show" and "unhide" must find it too. ⏎ ...translateSearchKeyword('sidebar.hiddenProjects.keywordShow', `
## EN "skip"
- VI "bỏ qua" — 2 khóa, vd `auto.components.settings.agents.search.skip`
  mã (agents-search.ts): `'components.native-chat.composer.permissionFullAccess', ⏎ 'Full access' ⏎ ), ⏎ ...translateSearchKeyword('auto.components.settings.agents.search.skip', 'skip'),`
## EN "Skip"
- VI "Bỏ qua" — 5 khóa, vd `components.onboarding.skipConfirmation.skip`
  mã (OnboardingSkipConfirmationDialog.tsx): `) ⏎ }, ⏎ get skipLabel() { ⏎ return translate('components.onboarding.skipConfirmation.skip', 'Skip')`
## EN "source"
- VI "nguồn" — 3 khóa, vd `settings.general.search.keywords.source`
  mã (general-search.ts): `'Choose whether worktrees created outside Orca appear by default.' ⏎ ), ⏎ keywords: [ ⏎ ...translateSearchKeyword('settings.general.search.keywords.source', 'source'),`
- VI "mã nguồn" — 1 khóa, vd `auto.components.settings.general.search.markdownSourceKw`
  mã (general-editor-search.ts): `...translateSearchKeyword('auto.components.settings.browser.search.5448f4097b', 'default'), ⏎ ...translateSearchKeyword('auto.components.settings.general.search.2b463f0bf9', 'view'), ⏎ ...translateSearchKeyword( ⏎ 'auto.components.settings.general.search.markdownSourceKw',`
## EN "Source"
- VI "Nguồn" — 4 khóa, vd `settings.project.secrets.sourceShort`
  mã (ProjectSecretBindingDialog.tsx): `<div className="space-y-1.5"> ⏎ <Label variant="dialog-field"> ⏎ {t('settings.project.secrets.sourceShort', 'Source')} ⏎ </Label>`
- VI "Mã nguồn" — 2 khóa, vd `auto.components.right.sidebar.source.control.branch.line.total.chip.c8d5b21e07`
  mã (branch-line-total-chip.tsx): `label: ⏎ hasTest && hasGenerated ⏎ ? t( ⏎ 'auto.components.right.sidebar.source.control.branch.line.total.chip.c8d5b21e07',`
## EN "spaces"
- VI "dấu cách" — 2 khóa, vd `settings.general.search.keywords.spaces`
  mã (general-editor-search.ts): `keywords: [ ⏎ ...translateSearchKeyword('settings.general.search.keywords.diff', 'diff'), ⏎ ...translateSearchKeyword('settings.general.search.keywords.whitespace', 'whitespace'), ⏎ ...translateSearchKeyword('settings.general.search.keywords.spaces', 'spaces'),`
## EN "Stage"
- VI "Stage" — 1 khóa, vd `auto.components.right.sidebar.SourceControl.8cde1a2fb0`
  mã (uncommitted-entry-row.tsx): `{canStage && ( ⏎ <ActionButton ⏎ icon={Plus} ⏎ title={t('auto.components.right.sidebar.SourceControl.8cde1a2fb0', 'Stage')}`
## EN "Status"
- VI "Trạng thái" — 11 khóa, vd `auto.components.GitHubItemDialog.00ccdf9b5a`
  mã (gh-edit-section-top-columns.tsx): `<aside className="grid grid-cols-2 gap-x-6 gap-y-5 text-[13px] sm:grid-cols-4"> ⏎ <section className="min-w-0"> ⏎ <div className="mb-2 text-[11px] font-semibold uppercase tracking-[0.05em] text-muted-foreground"> ⏎ {t('auto.components.GitHubItemDialog.00ccdf9b5a', 'Status')}`
## EN "status"
- VI "trạng thái" — 3 khóa, vd `auto.components.settings.agents.search.6984d4291a`
  mã (agent-status-hooks-copy.ts): `export function getAgentStatusHooksSearchKeywords(): string[] { ⏎ return searchKeywords([ ⏎ { key: 'auto.components.settings.agents.search.0d752916f8', fallback: 'hooks' }, ⏎ { key: 'auto.components.settings.agents.search.6984d4291a', fallback: 'status' },`
## EN "Stopped"
- VI "Đã dừng" — 7 khóa, vd `auto.components.sidebar.AddWslHostFormPanel.stopped`
  mã (wsl-host-distro-model.ts): `} ⏎ return distro.state === 'running' ⏎ ? t('auto.components.sidebar.AddWslHostFormPanel.running', 'Running') ⏎ : t('auto.components.sidebar.AddWslHostFormPanel.stopped', 'Stopped')`
## EN "stopped"
- VI "đã dừng" — 3 khóa, vd `components.native-chat.backgroundTasks.stateIdle`
  mã (background-task-words-text.ts): `count: values?.count, ⏎ defaultValue_one: COPY.stateDoneCount.one ⏎ }), ⏎ stateIdle: () => translate('components.native-chat.backgroundTasks.stateIdle', COPY.stateIdle),`
## EN "Sync"
- VI "Đồng bộ" — 2 khóa, vd `auto.store.slices.worktrees.localBaseRefSync`
  mã (local-base-ref-local-only-copy.ts): `export function syncActionLabel(pending: boolean): string { ⏎ return pending ⏎ ? translate('auto.store.slices.worktrees.localBaseRefSyncing', 'Syncing…') ⏎ : translate('auto.store.slices.worktrees.localBaseRefSync', 'Sync')`
## EN "Target"
- VI "Mục tiêu" — 2 khóa, vd `auto.components.TaskPage.7da41c9225`
  mã (ProjectFields.tsx): `<label className="flex cursor-pointer items-center gap-1.5 rounded-md border border-border bg-muted/30 px-2 py-1 text-xs text-foreground transition-colors hover:bg-muted/ ⏎ <Clock3 className="size-3.5 shrink-0 text-muted-foreground" /> ⏎ <span className="shrink-0 text-muted-foreground"> ⏎ {t('auto.c`
## EN "target"
- VI "đích" — 2 khóa, vd `auto.components.settings.ssh.search.09395490af`
  mã (ssh-search.ts): `...translateSearchKeyword('auto.components.settings.ssh.search.7efd17e816', 'ssh'), ⏎ ...translateSearchKeyword('auto.components.settings.ssh.search.f7b6383aec', 'add'), ⏎ ...translateSearchKeyword('auto.components.settings.ssh.search.00d1fda01a', 'new'), ⏎ ...translateSearchKeyword('auto.components`
## EN "Tasks"
- VI "Công việc" — 5 khóa, vd `worktreeJumpPalette.tasksHeader`
  mã (ListBands.tsx): `return ( ⏎ <> ⏎ <RailPageHeader ⏎ title={t('worktreeJumpPalette.tasksHeader', 'Tasks')}`
- VI "Việc" — 1 khóa, vd `auto.components.mobile.slides.HomeSlide.a4c3f7b7aa`
  mã (HomeSlide.tsx): `<HomeSectionRow ⏎ icon={<ListTodoIcon />} ⏎ title={t('auto.components.mobile.slides.HomeSlide.a4c3f7b7aa', 'Tasks')} ⏎ subtitle={t(`
## EN "tasks"
- VI "việc" — 1 khóa, vd `auto.components.settings.appearance.search.0d5a74b606`
  mã (appearance-sidebar-search.ts): `'Show the Tasks button at the top of the left sidebar.' ⏎ ), ⏎ keywords: [ ⏎ ...translateSearchKeyword('auto.components.settings.appearance.search.0d5a74b606', 'tasks'),`
- VI "công việc" — 1 khóa, vd `auto.components.settings.tasks.search.2ec54bee51`
  mã (tasks-search.ts): `import { createLocalizedCatalog } from '@/i18n/localized-catalog' ⏎ export const getTasksPaneSearchKeywords = createLocalizedCatalog(() => [ ⏎ ...translateSearchKeyword('auto.components.settings.tasks.search.2ec54bee51', 'tasks'), ⏎ ...translateSearchKeyword('auto.components.settings.tasks.search.cf`
## EN "Title"
- VI "Tiêu đề" — 5 khóa, vd `auto.components.GitLabItemDialog.89f3f19368`
  mã (gitlab-description-tab.tsx): `htmlFor={titleFieldId} ⏎ className="mb-1 block text-xs font-medium text-muted-foreground" ⏎ > ⏎ {t('auto.components.GitLabItemDialog.89f3f19368', 'Title')}`
## EN "title"
- VI "tiêu đề" — 2 khóa, vd `auto.components.settings.agents.search.6956646a1e`
  mã (agent-generated-tab-title-copy.ts): `return searchKeywords([ ⏎ { key: 'auto.components.settings.agents.search.96ba2373b6', fallback: 'agent' }, ⏎ { key: 'auto.components.settings.agents.search.be7ea3553b', fallback: 'tab' }, ⏎ { key: 'auto.components.settings.agents.search.6956646a1e', fallback: 'title' },`
## EN "unread"
- VI "chưa đọc" — 2 khóa, vd `settings.notifications.dockUnreadBadge.search.unread`
  mã (notifications-search.ts): `keywords: [ ⏎ ...translateSearchKeyword('settings.notifications.dockUnreadBadge.search.dock', 'dock'), ⏎ ...translateSearchKeyword('settings.notifications.dockUnreadBadge.search.badge', 'badge'), ⏎ ...translateSearchKeyword('settings.notifications.dockUnreadBadge.search.unread', 'unread')`
## EN "Unread"
- VI "Chưa đọc" — 3 khóa, vd `bots.chats.unread`
  mã (bot-preview-indicators.tsx): `defaultValue_one: '{{count}} needs you' ⏎ }) ⏎ : signal === 'unread' ⏎ ? t('bots.chats.unread', 'Unread')`
## EN "Usage"
- VI "Mức dùng" — 6 khóa, vd `auto.components.status.bar.UsageRosterPanel.title`
  mã (StatusBarUsageArea.tsx): `'inline-flex items-center rounded px-1 py-0.5', ⏎ compactBar ? 'gap-3.5' : 'gap-3' ⏎ )} ⏎ aria-label={t('auto.components.status.bar.UsageRosterPanel.title', 'Usage')}`
## EN "usage"
- VI "mức dùng" — 5 khóa, vd `auto.components.stats.stats.search.0e2a0b6431`
  mã (stats-search.ts): `), ⏎ keywords: [ ⏎ translate('auto.components.stats.stats.search.372debfac0', 'stats'), ⏎ translate('auto.components.stats.stats.search.0e2a0b6431', 'usage'),`
## EN "Used"
- VI "Đã dùng" — 3 khóa, vd `auto.components.status.bar.usageUnitLabel.used`
  mã (usage-unit-label.tsx): `const t = useTranslate() ⏎ const label = ⏎ display === 'used' ⏎ ? t('auto.components.status.bar.usageUnitLabel.used', 'Used')`
## EN "View"
- VI "Xem" — 5 khóa, vd `menu.view`
  mã (register-app-menu.ts): `} ⏎ const viewMenu: Electron.MenuItemConstructorOptions = { ⏎ label: translateMain('menu.view', 'View'), ⏎ submenu: [`
- VI "Chế độ xem" — 1 khóa, vd `auto.components.status.bar.UsageOptionsMenu.view`
  mã (UsageOptionsMenu.tsx): `const setMode = appStoreActions.setStatusBarUsageMode ⏎ return ( ⏎ <MenuSegmentedToggle ⏎ label={t('auto.components.status.bar.UsageOptionsMenu.view', 'View')}`
- VI "Hiển thị" — 2 khóa, vd `auto.components.right.sidebar.checks.panel.content.5e6e5a13fa`
  mã (comments-list.tsx): `</DropdownMenuTrigger> ⏎ <DropdownMenuContent align="end" side="bottom" sideOffset={6}> ⏎ <DropdownMenuLabel> ⏎ {t('auto.components.right.sidebar.checks.panel.content.5e6e5a13fa', 'View')}`
## EN "view"
- VI "chế độ xem" — 1 khóa, vd `auto.components.settings.general.search.2b463f0bf9`
  mã (general-editor-search.ts): `), ⏎ keywords: [ ⏎ ...translateSearchKeyword('auto.components.settings.general.search.3b5733573e', 'diff'), ⏎ ...translateSearchKeyword('auto.components.settings.general.search.2b463f0bf9', 'view'),`
